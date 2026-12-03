"""Strict static ABI decoding for Ethereum mainnet Uniswap V2 and V3."""

import re

FACTORY = {
    "v2": "0x5c69bee701ef814a2b6a3edd4b1652cb9cc5aa6f",
    "v3": "0x1f98431c8ad98523631ae4a59f267346ea31f984",
}
SWAP_TOPIC = {
    "v2": "0xd78ad95fa46c994b6551d0da85fc275fe613ce37657fb8d5e3d130840159d822",
    "v3": "0xc42079f94a6350d7e6235f29174924f928cc2ac818eb64fed8004e115fbcca67",
}
FACTORY_TOPIC = {
    "v2": "0x0d3648bd0f6ba80134a33ba9275ac585d9d315f0ad8355cddefde31afa28d0e9",
    "v3": "0x783cca1c0412dd0d695e784568c96da2e9c22ff989357a2e8b1d9b2b4e6b7118",
}


def hex_data(value, size):
    if not isinstance(value, str) or not re.fullmatch(
        r"0x[0-9a-fA-F]{" + str(2 * size) + r"}", value
    ):
        raise ValueError(f"Expected {size} bytes of hexadecimal data")
    return value.lower()


def words(value, count):
    value = hex_data(value, 32 * count)[2:]
    return [int(value[start : start + 64], 16) for start in range(0, len(value), 64)]


def uint(value, width):
    if not 0 <= value < 2**width:
        raise ValueError(f"Non-canonical uint{width} word")
    return value


def signed(value, width):
    value = uint(value, 256)
    if value >= 2**255:
        value -= 2**256
    if not -(2 ** (width - 1)) <= value < 2 ** (width - 1):
        raise ValueError(f"Non-canonical int{width} sign extension")
    return value


def address(word):
    return f"0x{uint(word, 160):040x}"


def quantity(value):
    if isinstance(value, str) and re.fullmatch(
        r"0x(?:0|[1-9a-fA-F][0-9a-fA-F]*)", value
    ):
        return int(value, 16)
    if type(value) is int and value >= 0:
        return value
    raise ValueError("Invalid non-negative RPC quantity")


def fields(log):
    """Normalize receipt, raw RPC log and BigQuery adapter inputs to one envelope."""
    if log.get("removed") is not False:
        raise ValueError("Log requires an explicit non-removed status")
    return {
        "chain_id": 1,
        "block_number": quantity(log["blockNumber"]),
        "block_hash": hex_data(log["blockHash"], 32),
        "tx_hash": hex_data(log["transactionHash"], 32),
        "tx_index": quantity(log["transactionIndex"]),
        "log_index": quantity(log["logIndex"]),
        "emitter": hex_data(log["address"], 20),
    }


def key(log):
    return log["chain_id"], log["block_hash"], log["log_index"]


def event_payload(log, topic, topic_count, word_count):
    topics = log["topics"]
    if len(topics) != topic_count or hex_data(topics[0], 32) != topic:
        raise ValueError("Unexpected indexed event signature or topic count")
    return words(log["data"], word_count), [words(value, 1)[0] for value in topics[1:]]


def decode_registration(log):
    out = fields(log)
    factory = out["emitter"]
    version = next((name for name, value in FACTORY.items() if factory == value), None)
    if version is None:
        raise ValueError("Unrecognized Ethereum mainnet factory")
    data, indexed = event_payload(
        log, FACTORY_TOPIC[version], 3 if version == "v2" else 4, 2
    )
    token0, token1 = [address(value) for value in indexed[:2]]
    if not 0 < int(token0, 16) < int(token1, 16):
        raise ValueError("Factory token ordering violated")
    if version == "v2":
        pool, ordinal = address(data[0]), data[1]
        if not ordinal:
            raise ValueError("Factory pair index starts at one")
        extra = {"pair_ordinal": str(ordinal), "fee_tier": None, "tick_spacing": None}
    else:
        pool = address(data[1])
        fee, spacing = uint(indexed[2], 24), signed(data[0], 24)
        if not 0 <= fee < 1_000_000 or spacing <= 0:
            raise ValueError("Invalid V3 pool configuration")
        extra = {"pair_ordinal": None, "fee_tier": fee, "tick_spacing": spacing}
    if int(pool, 16) == 0:
        raise ValueError("Zero address cannot register a pool")
    return {
        **out,
        **extra,
        "version": version,
        "factory": factory,
        "pool": pool,
        "token0": token0,
        "token1": token1,
    }


def decode_swap(log, pool):
    out = fields(log)
    version = pool["version"]
    if out["emitter"] != pool["pool"]:
        raise ValueError("Emitter is not the registered pool")
    if (out["block_number"], out["log_index"]) <= (
        pool["block_number"],
        pool["log_index"],
    ):
        raise ValueError("Swap predates pool registration")
    data, indexed = event_payload(
        log, SWAP_TOPIC[version], 3, 4 if version == "v2" else 5
    )
    if version == "v2":
        i0, i1, o0, o1 = data
        a0, a1 = i0 - o0, i1 - o1
        price = liquidity = tick = None
    else:
        a0, a1 = signed(data[0], 256), signed(data[1], 256)
        i0, i1, o0, o1 = max(a0, 0), max(a1, 0), max(-a0, 0), max(-a1, 0)
        price, liquidity, tick = (
            str(uint(data[2], 160)),
            str(uint(data[3], 128)),
            signed(data[4], 24),
        )
    emitter = out.pop("emitter")
    return {
        **out,
        "pool": emitter,
        "sender": address(indexed[0]),
        "recipient": address(indexed[1]),
        "amount0_in": str(i0),
        "amount1_in": str(i1),
        "amount0_out": str(o0),
        "amount1_out": str(o1),
        "delta0": str(a0),
        "delta1": str(a1),
        "sqrt_price_x96": price,
        "liquidity": liquidity,
        "tick": tick,
    }


def decode_batch(source):
    block_hashes = {}
    heights = {}
    tx_locations = {}

    def check_inclusion(row):
        block_number, block_hash = row["block_number"], row["block_hash"]
        if (
            block_hashes.setdefault(block_number, block_hash) != block_hash
            or heights.setdefault(block_hash, block_number) != block_number
        ):
            raise ValueError("Conflicting block hashes or heights")
        inclusion = (block_hash, row["tx_index"])
        if tx_locations.setdefault(row["tx_hash"], inclusion) != inclusion:
            raise ValueError("Conflicting inclusion for the same transaction")

    pools = {}
    registry_keys = set()
    registry_identities = set()
    for raw in source["registrations"]:
        pool = decode_registration(raw)
        if pool["pool"] in pools:
            raise ValueError("Duplicate registered pool")
        check_inclusion(pool)
        identity = (pool["version"], pool["token0"], pool["token1"], pool["fee_tier"])
        if key(pool) in registry_keys or identity in registry_identities:
            raise ValueError("Conflicting factory registration")
        registry_keys.add(key(pool))
        registry_identities.add(identity)
        pools[pool["pool"]] = pool
    candidates = {}
    swaps = []
    counts = {
        "ignored_unknown_pool": 0,
        "ignored_non_swap": 0,
        "removed": 0,
        "duplicate": 0,
    }
    for raw in source["logs"]:
        if raw.get("removed") is True:
            counts["removed"] += 1
            continue
        location = fields(raw)
        pool = pools.get(location["emitter"])
        if pool is None:
            counts["ignored_unknown_pool"] += 1
            continue
        signature = raw["topics"][0].lower() if raw["topics"] else None
        if signature not in SWAP_TOPIC.values():
            counts["ignored_non_swap"] += 1
            continue
        row = decode_swap(raw, pool)
        event_key = key(row)
        check_inclusion(row)
        if event_key in registry_keys:
            raise ValueError("Swap collides with a factory registration log")
        if (
            pool["block_number"] == row["block_number"]
            and pool["tx_index"] > row["tx_index"]
        ):
            raise ValueError("Swap transaction predates pool registration")
        if event_key in candidates:
            if candidates[event_key] != row:
                raise ValueError("Conflicting content for the same block log key")
            counts["duplicate"] += 1
            continue
        candidates[event_key] = row
        swaps.append(row)
    return list(pools.values()), swaps, counts
