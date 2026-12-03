"""Synthetic Ethereum event logs with exact edge values and routing cases."""

import json

from abi import FACTORY, FACTORY_TOPIC, SWAP_TOPIC, key
from model import ROOT, duckdb_results

BLOCK = 42
MAX_UINT = 2**256 - 1
MIN_INT = -(2**255)
T0, T1, T2, T3 = (f"0x{value:040x}" for value in (10, 11, 12, 13))
P0, P1, P2, UNKNOWN = (f"0x{value:040x}" for value in (20, 21, 22, 23))
WALLET = f"0x{30:040x}"


def word(value):
    return f"{int(value) % 2**256:064x}"


def log(address, topic, index, tx, block, data, topics, removed=False):
    return {
        "address": address,
        "blockNumber": hex(block),
        "blockHash": f"0x{block:064x}",
        "transactionHash": f"0x{tx:064x}",
        "transactionIndex": "0x0",
        "logIndex": hex(index),
        "removed": removed,
        "topics": [topic, *("0x" + word(value) for value in topics)],
        "data": "0x" + "".join(map(word, data)),
    }


def register(version, pool, token0, token1, index):
    values = [int(token0, 16), int(token1, 16)]
    if version == "v3":
        data = [10, int(pool, 16)]
        values.append(500)
    else:
        data = [int(pool, 16), index + 1]
    return log(FACTORY[version], FACTORY_TOPIC[version], index, 1, 10, data, values)


def swap(version, pool, index, tx, amounts, receiver=WALLET, removed=False):
    data = [*amounts, 2**160 - 1, 2**128 - 1, -8388608] if version == "v3" else amounts
    return log(
        pool,
        SWAP_TOPIC[version],
        index,
        tx,
        BLOCK,
        data,
        [int(WALLET, 16), int(receiver, 16)],
        removed,
    )


def fixture():
    first = swap("v2", P0, 5, 2, [MAX_UINT, 0, 0, 60], P1)
    last = swap("v3", P1, 23, 8, [19, -11])
    return {
        "registrations": [
            register("v2", P0, T0, T1, 0),
            register("v3", P1, T1, T2, 1),
            register("v2", P2, T2, T3, 2),
        ],
        "logs": [
            first,
            swap("v3", P1, 8, 2, [60, -10], P2),
            swap("v2", P2, 9, 2, [10, 0, 0, 5]),
            swap("v3", P1, 10, 3, [MIN_INT, 2**255 - 1]),
            swap("v2", P0, 11, 4, [30, 20, 5, 10]),
            swap("v3", P1, 12, 4, [0, 0]),
            swap("v2", UNKNOWN, 13, 4, [1, 0, 0, 1]),
            swap("v2", P0, 14, 4, [1, 0, 0, 1], removed=True),
            first,
            swap("v2", P0, 20, 8, [25, 0, 0, 19], P1),
            swap("v3", P1, 22, 8, [19, -10]),
            last,
        ],
        "tokens": [
            {
                "token": token,
                "block_number": BLOCK,
                "symbol": symbol,
                "decimals": decimals,
            }
            for token, symbol, decimals in [
                (T0, "FIX0", 0),
                (T1, "FIX1", 6),
                (T2, "FIX2", 18),
                (T3, "FIX3", None),
            ]
        ],
        "block_times": {str(BLOCK): "2024-01-01T00:00:00+00:00"},
    }


def main():
    data = fixture()
    target = ROOT / "data/dex_modeling"
    (target / "synthetic_input.json").write_text(json.dumps(data, indent=2) + "\n")
    outputs, quality = duckdb_results(data)
    facts = outputs["swap_event_fact"]
    if len({key(row) for row in facts}) != len(facts):
        raise ValueError("Fact key violated")
    print(
        json.dumps(
            {
                "facts": len(facts),
                "edges": len(outputs["route_edges"]),
                "quality": quality,
            }
        )
    )


if __name__ == "__main__":
    main()
