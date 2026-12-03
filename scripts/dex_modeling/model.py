"""Compile the same bounded swap and route transformations for two SQL engines."""

from datetime import UTC, datetime
from pathlib import Path

from abi import decode_batch, hex_data, quantity

ROOT = Path(__file__).resolve().parents[2]
SQL = ROOT / "sql/dex_modeling"

SWAPS = (
    dict.fromkeys(["chain_id", "block_number", "tx_index", "log_index"], "int")
    | dict.fromkeys(
        [
            "block_hash",
            "block_timestamp",
            "tx_hash",
            "pool",
            "sender",
            "recipient",
            "amount0_in",
            "amount1_in",
            "amount0_out",
            "amount1_out",
            "delta0",
            "delta1",
            "sqrt_price_x96",
            "liquidity",
        ],
        "text",
    )
    | {"tick": "int"}
)
POOLS = dict.fromkeys(["chain_id", "fee_tier", "tick_spacing"], "int") | dict.fromkeys(
    ["pool", "version", "factory", "token0", "token1"], "text"
)
METADATA = {
    "chain_id": "int",
    "block_number": "int",
    "token": "text",
    "decimals": "int",
    "symbol": "text",
}
DIALECTS = {
    "bigquery": {"int": "INT64", "text": "STRING"},
    "duckdb": {"int": "BIGINT", "text": "VARCHAR"},
}


def token_rows(source):
    rows = []
    seen = set()
    for info in source:
        token = hex_data(info["token"], 20)
        block = quantity(info["block_number"])
        if (token, block) in seen:
            raise ValueError("Duplicate token metadata in one sample")
        seen.add((token, block))
        decimals = info.get("decimals")
        if decimals is not None and not 0 <= quantity(decimals) <= 255:
            raise ValueError("ERC-20 decimals must fit uint8")
        rows.append(
            {
                "chain_id": 1,
                "block_number": block,
                "token": token,
                "decimals": quantity(decimals) if decimals is not None else None,
                "symbol": info.get("symbol"),
            }
        )
    return rows


def literal(value, language):
    if value is None:
        return "NULL"
    if type(value) is int:
        return str(value)
    if type(value) is not str:
        raise TypeError("Expected string, integer or NULL")
    if language == "bigquery":
        import json

        return json.dumps(value, ensure_ascii=False)
    return "'" + value.replace("'", "''") + "'"


def cte(name, schema, rows, language):
    types = DIALECTS[language]

    def values(row):
        return ", ".join(
            f"CAST({literal(row.get(field), language)} AS {types[kind]}) AS {field}"
            for field, kind in schema.items()
        )

    if not rows:
        return f"{name} AS (SELECT {values({})} WHERE FALSE)"
    return (
        f"{name} AS (\n  "
        + "\n  UNION ALL\n  ".join("SELECT " + values(row) for row in rows)
        + "\n)"
    )


def compile_sql(source, language, product):
    pools, swaps, counts = decode_batch(source)
    tokens = token_rows(source["tokens"])
    block_times = {
        int(block): datetime.fromisoformat(value).astimezone(UTC).isoformat()
        for block, value in source["block_times"].items()
    }
    for row in swaps:
        row["block_timestamp"] = block_times[row["block_number"]]
    parts = [
        cte("decoded_swaps", SWAPS, swaps, language),
        cte("pool_registry", POOLS, pools, language),
        cte("token_metadata", METADATA, tokens, language),
        (SQL / "swap_event_fact.sql").read_text().strip(),
    ]
    if product == "route_edges":
        parts.append((SQL / "route_edges.sql").read_text().strip())
        order = "chain_id, block_hash, from_log_index, to_log_index"
    elif product == "swap_event_fact":
        order = "chain_id, block_hash, log_index"
    else:
        raise ValueError("Unknown model")
    return "WITH\n" + ",\n".join(
        parts
    ) + f"\nSELECT * FROM {product} ORDER BY {order}\n", counts


def duckdb_results(source):
    import duckdb

    out = {}
    with duckdb.connect() as db:
        for product in ("swap_event_fact", "route_edges"):
            sql, counts = compile_sql(source, "duckdb", product)
            cursor = db.execute(sql)
            keys = [row[0] for row in cursor.description]
            out[product] = [
                dict(zip(keys, row, strict=True)) for row in cursor.fetchall()
            ]
    return out, counts
