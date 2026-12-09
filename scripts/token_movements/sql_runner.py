"""Load raw fixtures and run the DuckDB decoder. The loader does not classify rows."""

import json
from pathlib import Path

from cases import bundle
from decode import COLUMNS, movement_sort_key

ROOT = Path(__file__).resolve().parents[2]
SQL = ROOT / "sql/duckdb/token_movements/decode.sql"


def payload(source=None):
    """Flatten fixtures into the raw columns both SQL engines load. No classification."""
    source = source or bundle()
    logs = []
    instructions = []
    for log in source["logs"]:
        topics = list(log["topics"]) + [None] * (4 - len(log["topics"]))
        logs.append({
            "case_id": log["case_id"], "block_number": log["block_number"], "block_hash": log["block_hash"],
            "transaction_hash": log["transaction_hash"], "log_index": log["log_index"], "removed": log["removed"],
            "transaction_status": log["transaction_status"], "address": log["address"],
            "topic0": topics[0], "topic1": topics[1], "topic2": topics[2], "topic3": topics[3],
            "data": log["data"], "interfaces": ",".join(log["interfaces"]),
            "decimals": log["decimals"], "decimals_scope": log["decimals_scope"],
        })
    for item in source["instructions"]:
        fee = next((ext for ext in item["extensions"] if ext["kind"] == "transfer_fee"), None)
        instructions.append({
            "case_id": item["case_id"], "slot": item["slot"], "block_hash": item["block_hash"],
            "signature": item["signature"], "transaction_status": item["transaction_status"],
            "instruction_index": item["instruction_index"], "inner_instruction_index": item["inner_instruction_index"],
            "parent_instruction_index": item["parent_instruction_index"], "program_id": item["program_id"],
            "program_id_index": item["program_id_index"], "accounts": item["account_keys"],
            "loaded": item["loaded_writable"], "indexes": item["account_indexes"], "data_hex": item["data_hex"],
            "owners": item["owners"],
            "confidential": any(ext["kind"] == "confidential_transfer" for ext in item["extensions"]),
            "hook": any(ext["kind"] == "transfer_hook" for ext in item["extensions"]),
            "fee_bps": None if fee is None else fee["basis_points"],
            "fee_max": None if fee is None else fee["maximum_fee"],
            "fee_scope": None if fee is None else fee["scope"],
            "decimals": item["decimals"], "decimals_scope": item["decimals_scope"],
        })
    return logs, instructions


def connection(source=None):
    import duckdb
    source = source or bundle()
    con = duckdb.connect()
    con.execute("""
        CREATE TABLE raw_logs (
          case_id VARCHAR, block_number BIGINT, block_hash VARCHAR, transaction_hash VARCHAR,
          log_index INTEGER, removed BOOLEAN, transaction_status VARCHAR, address VARCHAR,
          topic0 VARCHAR, topic1 VARCHAR, topic2 VARCHAR, topic3 VARCHAR, data VARCHAR,
          interfaces VARCHAR, decimals INTEGER, decimals_scope VARCHAR)
    """)
    con.execute("""
        CREATE TABLE raw_instructions (
          case_id VARCHAR, slot BIGINT, block_hash VARCHAR, signature VARCHAR, transaction_status VARCHAR,
          instruction_index INTEGER, inner_instruction_index INTEGER, parent_instruction_index INTEGER,
          program_id VARCHAR, program_id_index INTEGER, accounts_json VARCHAR, loaded_json VARCHAR,
          indexes_json VARCHAR, data_hex VARCHAR, owners_json VARCHAR, confidential BOOLEAN, hook BOOLEAN,
          fee_bps INTEGER, fee_max BIGINT, fee_scope VARCHAR, decimals INTEGER, decimals_scope VARCHAR)
    """)
    logs, instructions = payload(source)
    for log in logs:
        con.execute(
            "INSERT INTO raw_logs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [log["case_id"], log["block_number"], log["block_hash"], log["transaction_hash"], log["log_index"],
             log["removed"], log["transaction_status"], log["address"], log["topic0"], log["topic1"], log["topic2"],
             log["topic3"], log["data"], log["interfaces"], log["decimals"], log["decimals_scope"]],
        )
    for item in instructions:
        con.execute(
            "INSERT INTO raw_instructions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [item["case_id"], item["slot"], item["block_hash"], item["signature"], item["transaction_status"],
             item["instruction_index"], item["inner_instruction_index"], item["parent_instruction_index"],
             item["program_id"], item["program_id_index"], json.dumps(item["accounts"]),
             json.dumps(item["loaded"]), json.dumps(item["indexes"]), item["data_hex"],
             json.dumps(item["owners"]), item["confidential"], item["hook"],
             item["fee_bps"], item["fee_max"], item["fee_scope"], item["decimals"], item["decimals_scope"]],
        )
    script = SQL.read_text()
    for statement in [part.strip() for part in script.split(";\n") if part.strip()]:
        con.execute(statement)
    return con


def sql_rows():
    con = connection()
    result = con.execute("SELECT * FROM movements").fetchall()
    names = [item[0] for item in con.description]
    rows = []
    for record in result:
        row = dict(zip(names, record, strict=True))
        for key, value in list(row.items()):
            if key in {"batch_item_index", "instruction_index", "inner_instruction_index", "parent_instruction_index", "decimals"}:
                row[key] = None if value is None else int(value)
            elif value is not None and key not in COLUMNS:
                pass
        rows.append({key: row.get(key) for key in COLUMNS})
    rows.sort(key=movement_sort_key)
    return rows
