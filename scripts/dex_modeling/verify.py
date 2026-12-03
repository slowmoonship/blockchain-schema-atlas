"""Replay stored evidence without making cloud or RPC calls."""

import argparse
import json
from collections import Counter

from abi import decode_batch, key
from model import ROOT, duckdb_results

DATA = ROOT / "data/dex_modeling"


def read(path):
    return json.loads(path.read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def profile(source, results, quality):
    pools, decoded, _ = decode_batch(source)
    facts = results["swap_event_fact"]
    require(
        len(facts) == len(decoded) == len({key(item) for item in facts}),
        "Fact count or key changed",
    )
    require(
        {item["pool"] for item in facts} <= {item["pool"] for item in pools},
        "Fact includes an unregistered pool",
    )
    return {
        "facts": len(facts),
        "fact_columns": len(facts[0]) if facts else 0,
        "transactions": len({item["tx_hash"] for item in facts}),
        "by_version": dict(Counter(item["version"] for item in facts)),
        "by_direction": dict(Counter(item["direction"] for item in facts)),
        "directed_facts_missing_display": sum(
            item["token_in"] is not None
            and (
                item["amount_in_display"] is None or item["amount_out_display"] is None
            )
            for item in facts
        ),
        "route_edges": len(results["route_edges"]),
        "route_edges_by_evidence": dict(
            Counter(item["evidence"] for item in results["route_edges"])
        ),
        "quality": quality,
    }


def abi_reference(**sources):
    from abi import FACTORY_TOPIC, SWAP_TOPIC
    from abi import quantity
    from eth_abi import decode
    from eth_utils import keccak

    topics = [
        (SWAP_TOPIC["v2"], "Swap(address,uint256,uint256,uint256,uint256,address)"),
        (SWAP_TOPIC["v3"], "Swap(address,address,int256,int256,uint160,uint128,int24)"),
        (FACTORY_TOPIC["v2"], "PairCreated(address,address,address,uint256)"),
        (FACTORY_TOPIC["v3"], "PoolCreated(address,address,uint24,int24,address)"),
    ]
    for actual, signature in topics:
        require(actual == "0x" + keccak(text=signature).hex(), "ABI topic mismatch")
    verified = {}
    for name, source in sources.items():
        pools, swaps, _ = decode_batch(source)
        raw_key = {
            (row["blockHash"], quantity(row["logIndex"])): row for row in source["logs"]
        }
        registry = {item["pool"]: item for item in pools}
        for swap in swaps:
            raw = raw_key[(swap["block_hash"], swap["log_index"])]
            payload = bytes.fromhex(raw["data"][2:])
            version = registry[swap["pool"]]["version"]
            if version == "v2":
                values = decode(["uint256"] * 4, payload)
                names = ("amount0_in", "amount1_in", "amount0_out", "amount1_out")
            else:
                values = decode(
                    ["int256", "int256", "uint160", "uint128", "int24"], payload
                )
                names = ("delta0", "delta1", "sqrt_price_x96", "liquidity", "tick")
            require(
                all(
                    int(swap[key_]) == value
                    for key_, value in zip(names, values, strict=True)
                ),
                "Independent ABI amount mismatch",
            )
            for topic, key_ in zip(
                raw["topics"][1:], ("sender", "recipient"), strict=True
            ):
                require(
                    decode(["address"], bytes.fromhex(topic[2:]))[0] == swap[key_],
                    "Independent indexed address mismatch",
                )
        for raw, pool in zip(source["registrations"], pools, strict=True):
            encoded = bytes.fromhex(raw["data"][2:])
            types = (
                ["address", "uint256"]
                if pool["version"] == "v2"
                else ["int24", "address"]
            )
            values = decode(types, encoded)
            expected = (
                (pool["pool"], int(pool["pair_ordinal"]))
                if pool["version"] == "v2"
                else (pool["tick_spacing"], pool["pool"])
            )
            require(values == expected, "Independent factory payload mismatch")
            types = ["address", "address"] + (
                ["uint24"] if pool["version"] == "v3" else []
            )
            indexed = decode(
                types, b"".join(bytes.fromhex(topic[2:]) for topic in raw["topics"][1:])
            )
            expected_index = (pool["token0"], pool["token1"])
            if pool["version"] == "v3":
                expected_index += (pool["fee_tier"],)
            require(indexed == expected_index, "Independent indexed factory mismatch")
        verified[name] = {"swaps": len(swaps), "registrations": len(pools)}
    return {"topic_signatures": len(topics), "eth_abi": verified}


def verify(reference=False):
    data = DATA
    synthetic = read(data / "synthetic_input.json")
    expected = read(data / "synthetic_bigquery_results.json")
    local, quality = duckdb_results(synthetic)
    require(local == expected, "Synthetic DuckDB results differ from archived BigQuery")
    summary = {"synthetic": profile(synthetic, local, quality)}
    if reference:
        summary["reference_decoder"] = abi_reference(synthetic=synthetic)
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify(args.reference), indent=2))
