"""Independent models and the two dialect builds over typed synthetic inputs."""
from pathlib import Path
import re
from datetime import date, datetime, timezone

import yaml

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/cross_platform"
CATALOG = ROOT / "catalog/cross_platform"

SCHEMA = yaml.safe_load((CATALOG / "native_schema.yaml").read_text())
TEMPLATES = ROOT / "sql/cross_platform"
DIALECTS = {
    "bigquery": {
        "integer": "INT64", "string": "STRING", "decimal": "BIGNUMERIC",
        "timestamp": "TIMESTAMP", "boolean": "BOOL", "array": "ARRAY<STRING>",
        "regex": "REGEXP_CONTAINS", "safe_cast": "SAFE_CAST",
    },
    "duckdb": {
        "integer": "BIGINT", "string": "VARCHAR", "decimal": "DECIMAL(38,0)",
        "timestamp": "TIMESTAMP", "boolean": "BOOLEAN", "array": "VARCHAR[]",
        "regex": "REGEXP_FULL_MATCH", "safe_cast": "TRY_CAST",
    },
}
TYPE_SYMBOLS = {"BIGINT": "integer", "STRING": "string", "TIMESTAMP": "timestamp",
                "BOOLEAN": "boolean", "STRING_ARRAY": "array"}
PRODUCT_FIELDS = {
    "dws_network_activity": [
        "blockchain", "sample_blocks", "sample_transactions", "known_success", "known_failure",
        "unknown_status", "non_execution_transactions", "coinbase_count", "unclassified_solana_vote_count",
    ],
    "dws_transaction_fees": [
        "blockchain", "tx_count", "total_raw", "p50_raw", "p90_raw", "mean_numerator_raw", "mean_denominator",
        "median_numerator_raw", "median_denominator",
    ],
    "dws_native_asset_movements": ["tx_id", "evidence_index", "movement_type", "amount_raw", "to_address", "subject_address"],
}
COMMON = {
    "common_blocks": ["blockchain", "network", "block_id"],
    "common_transactions": ["blockchain", "network", "block_id", "tx_id"],
    "common_transaction_fees": ["blockchain", "network", "block_id", "tx_id", "fee_method"],
    "common_execution_events": ["blockchain", "network", "block_id", "tx_id", "event_type", "provider_index", "event_parent_key"],
    "common_asset_movements": ["blockchain", "network", "block_id", "tx_id", "movement_type", "evidence_index"],
}
PRODUCT_KEYS = {
    "dws_network_activity": ["blockchain", "network", "utc_date"],
    "dws_transaction_fees": ["blockchain", "network", "utc_date", "fee_method"],
    "dws_native_asset_movements": COMMON["common_asset_movements"],
}
DATASET = {
    "btc": "bigquery-public-data.crypto_bitcoin",
    "eth": "bigquery-public-data.goog_blockchain_ethereum_mainnet_us",
    "sol": "bigquery-public-data.crypto_solana_mainnet_us",
}
def template(name, engine):
    sql = (TEMPLATES / f"{name}.sql").read_text().strip()
    return re.sub(r"\{\{(\w+)\}\}", lambda match: DIALECTS[engine][match[1]], sql)


def literal(value, kind, engine):
    dialect_type = DIALECTS[engine][TYPE_SYMBOLS[kind]]
    if value is None:
        body = "NULL"
    elif kind == "STRING_ARRAY":
        body = "[" + ", ".join(literal(item, "STRING", engine) for item in value) + "]"
    elif isinstance(value, str):
        # The checked-in fixture has simple tokens; reject escapes that differ by dialect.
        if re.search(r"['\\\x00-\x1f]", value):
            raise ValueError("Unexpected special character in synthetic fixture")
        body = f"'{value}'"
    elif isinstance(value, bool):
        body = "TRUE" if value else "FALSE"
    else:
        body = str(value)
    return f"CAST({body} AS {dialect_type})"


def source_ctes(fixtures, engine):
    names = []
    for name, rows in fixtures.items():
        columns = SCHEMA[name]
        selects = []
        for row in rows:
            values = [f"{literal(row[field], kind, engine)} AS {field}" for field, kind in columns.items()]
            selects.append("SELECT " + ", ".join(values))
        if not selects:
            empty = [f"{literal(None, kind, engine)} AS {field}" for field, kind in columns.items()]
            selects.append("SELECT " + ", ".join(empty) + " LIMIT 0")
        names.append(name + " AS (\n    " + "\n    UNION ALL\n    ".join(selects) + "\n)")
    names.append("eth_native_movements AS (\n" + template("eth_native_movements", engine) + "\n)")
    return names


def compiled(fixtures, model, engine):
    ctes = source_ctes(fixtures, engine)
    if model in COMMON or model in PRODUCT_KEYS:
        ctes.append(template("common", engine))
    if model == "dws_transaction_fees":
        # GoogleSQL does not accept a second unparenthesized WITH at this position.
        query = template(model, engine)
        inner, final = query.split("\nSELECT blockchain", 1)
        ctes.append(inner.split("\nWITH ", 1)[1])
        statement = "SELECT blockchain" + final
    elif model in PRODUCT_KEYS:
        statement = template(model, engine)
    else:
        statement = f"SELECT * FROM {model}"
    return "WITH\n" + ",\n".join(ctes) + "\n" + statement + "\n"


def normalized_rows(connection, sql):
    query = connection.execute(sql)
    cols = [column[0] for column in query.description]
    return [{key: normalize(value) for key, value in zip(cols, row, strict=True)} for row in query.fetchall()]


def normalize(value):
    if isinstance(value, datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc).isoformat(timespec="auto").replace("+00:00", "Z")
    if isinstance(value, date):
        return value.isoformat()
    return value


def fixed_scale(raw, decimals):
    value = int(raw)
    whole, fraction = divmod(abs(value), 10 ** decimals)
    return f"{'-' if value < 0 else ''}{whole}.{fraction:0{decimals}d}"


def validate_fixtures(fixtures):
    assert set(fixtures) == set(SCHEMA) - {"eth_native_movements"}
    for name, rows in fixtures.items():
        for row in rows:
            assert set(row) == set(SCHEMA[name])
            assert "2024-04-20T00:00:00Z" <= row["block_timestamp"] < "2024-04-20T00:15:00Z"
            for field, value in row.items():
                if value is None:
                    continue
                kind = SCHEMA[name][field]
                if kind == "BIGINT":
                    assert type(value) is int and 0 <= value < 2**63, (name, field)
                if kind == "BOOLEAN":
                    assert type(value) is bool
                if kind == "STRING":
                    assert type(value) is str
                if kind == "STRING_ARRAY":
                    assert type(value) is list and all(type(item) is str for item in value)
                if field.endswith("_raw"):
                    assert re.fullmatch(r"0|[1-9][0-9]*", value), (name, field)
                    bound = {"btc": 21_000_000 * 10**8, "sol": 2**64 - 1, "eth": 2**256 - 1}
                    assert int(value) <= bound[name[:3]], (name, field)
    for chain in DATASET:
        blocks = {row["block_id"]: row for row in fixtures[f"{chain}_blocks"]}
        transactions = fixtures[f"{chain}_transactions"]
        assert sum(row["reported_tx_count"] for row in blocks.values()) == len(transactions)
        tx_index = {(row["block_id"], row["tx_id"]): row for row in transactions}
        assert len(tx_index) == len(transactions)
        for name in SCHEMA:
            if not name.startswith(chain) or name not in fixtures:
                continue
            for row in fixtures[name]:
                parent = blocks[row["block_id"]]
                assert row["block_timestamp"] == parent["block_timestamp"]
                if "slot" in row:
                    assert row["slot"] == parent["slot"]
                if "tx_id" in row:
                    assert (row["block_id"], row["tx_id"]) in tx_index
    for tx in fixtures["btc_transactions"]:
        children = {}
        for suffix, index in (("inputs", "vin"), ("outputs", "vout")):
            children[suffix] = sorted(
                (row for row in fixtures[f"btc_transaction_{suffix}"] if row["tx_id"] == tx["tx_id"]),
                key=lambda row: row[index],
            )
            assert [row[index] for row in children[suffix]] == list(range(tx[f"{suffix[:-1]}_count"]))
        if tx["is_coinbase"]:
            assert all(row["spent_tx_id"] is None and row["spent_vout"] is None for row in children["inputs"])
        else:
            assert all(row["spent_tx_id"] is not None and row["spent_vout"] is not None for row in children["inputs"])
        assert sum(int(row["value_raw"]) for row in children["outputs"]) == int(tx["output_raw"])
        if tx["input_raw"] is not None:
            assert sum(int(row["value_raw"]) for row in children["inputs"]) == int(tx["input_raw"])
            assert int(tx["input_raw"]) - int(tx["output_raw"]) == int(tx["reported_fee_raw"])


def compare_exports(name, local, remote):
    """Compare the full BigQuery rows, excluding presentation/lineage added by Python."""
    keys = PRODUCT_KEYS[name]
    derived = {"lineage", "evidence_level"}
    projected = [{key: value for key, value in row.items()
                  if key not in derived and not key.endswith("_native_display")} for row in local]
    if not projected:
        return ["Only the BigQuery result has rows"] if remote else []
    expected = {tuple(row[key] for key in keys): row for row in projected}
    if len(expected) != len(projected):
        return ["Duplicate DuckDB primary key"]
    actual = {}
    for source_row in remote:
        row = source_row.copy()
        if set(row) != set(projected[0]):
            return ["BigQuery column set does not match the product"]
        for column, target_type in projected[0].items():
            value = row[column]
            if type(target_type) is int and isinstance(value, str):
                row[column] = int(value)
            elif column == "block_timestamp":
                row[column] = normalize(datetime.fromisoformat(value.replace(" UTC", "+00:00")))
        key = tuple(row[k] for k in keys)
        if key in actual:
            return [f"duplicate BigQuery row {key}"]
        actual[key] = row
    return sorted(key for key in expected.keys() | actual.keys() if expected.get(key) != actual.get(key))
