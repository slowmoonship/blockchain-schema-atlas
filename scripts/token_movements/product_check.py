"""Reconcile DuckDB and BigQuery product SQL with the Python product filters."""

import json
import sys
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/token_movements"))
sys.path.insert(0, str(ROOT / "scripts/cross_platform_review"))

from cases import bundle
from cloud import adc, now, status, unbound
from decode import decode_bundle
from google.cloud import bigquery
from google.auth.transport.requests import AuthorizedSession
from products import account_flow, fungible_transfers, mint_burn, nft_movements
from sql_runner import connection

PUBLIC = ROOT / "data/token_movements"
CAP = 256 * 1024**2


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(path)


def duckdb_products(source):
    con = connection(source)
    con.execute("CREATE TABLE raw_balances (level VARCHAR, account VARCHAR, asset_id VARCHAR, pre_raw VARCHAR, post_raw VARCHAR)")
    for row in source["balances"]:
        con.execute("INSERT INTO raw_balances VALUES (?,?,?,?,?)", [row["level"], row["account"], row["asset_id"], row["pre_raw"], row["post_raw"]])
    script = (ROOT / "sql/duckdb/token_movements/products.sql").read_text()
    for statement in [part.strip() for part in script.split(";\n") if part.strip()]:
        con.execute(statement)
    fungible = con.execute("SELECT case_id, event_reference FROM product_fungible").fetchall()
    nft = con.execute("SELECT case_id, event_reference FROM product_nft").fetchall()
    mint = con.execute("SELECT case_id, event_reference FROM product_mint").fetchall()
    names = ["level", "account", "asset_id", "amount_unit", "inflow_raw", "outflow_raw", "net_raw", "balance_delta_raw", "unexplained_raw", "balance_status"]
    flow = [
        dict(zip(names, row, strict=True))
        for row in con.execute("SELECT " + ", ".join(names) + " FROM product_flow").fetchall()
    ]
    return fungible, nft, mint, flow


def identities(rows):
    return sorted((row["case_id"], row["event_reference"]) for row in rows)


def flow_key(row):
    return tuple(row[key] or "" for key in ("level", "account", "asset_id", "amount_unit"))


def bigquery_products(rows, balances):
    alias = json.loads((ROOT / "data/cross_platform_review/cloud_evidence.json").read_text())["sandbox_selected"]
    project = json.loads((ROOT / "data/cross_platform_review/internal/runtime_projects.json").read_text())[alias]
    creds = adc()
    gate = status(AuthorizedSession(creds), project)
    if not unbound(gate):
        return {"state": "BILLING_GATE_OR_CAP_BLOCKED"}
    sql = (ROOT / "sql/bigquery/token_movements/products.sql").read_text()
    params = [
        bigquery.ScalarQueryParameter("movements", "STRING", json.dumps(rows, separators=(",", ":"))),
        bigquery.ScalarQueryParameter("balances", "STRING", json.dumps(balances, separators=(",", ":"))),
    ]
    client = bigquery.Client(project=project, credentials=creds)
    dry = client.query(sql, location="US", job_config=bigquery.QueryJobConfig(
        dry_run=True, use_query_cache=False, maximum_bytes_billed=CAP, query_parameters=params,
    ))
    if (dry.total_bytes_processed or 0) > CAP:
        return {"state": "DRY_RUN_OVER_CAP", "dry_run_bytes": dry.total_bytes_processed}
    gate = status(AuthorizedSession(creds), project)
    if not unbound(gate):
        return {"state": "BILLING_GATE_OR_CAP_BLOCKED"}
    job = client.query(sql, location="US", job_config=bigquery.QueryJobConfig(
        use_query_cache=False, maximum_bytes_billed=CAP, query_parameters=params,
    ))
    result = list(job.result(timeout=180))
    return {
        "state": "COMPLETE",
        "checked_at": now(),
        "location": "US",
        "sql_sha256": sha256(sql.encode()).hexdigest(),
        "dry_run_bytes": dry.total_bytes_processed or 0,
        "actual_processed_bytes": job.total_bytes_processed,
        "actual_billed_bytes": job.total_bytes_billed,
        "rows": [dict(row) for row in result],
        "input": "reconciled_movement_fact",
    }


def main():
    source = bundle()
    python = decode_bundle(source)
    fungible, nft, mint, flow = duckdb_products(source)
    py_flow = account_flow(python, source["balances"])
    flow.sort(key=flow_key)
    mismatches = []
    if identities(fungible_transfers(python)) != sorted(fungible):
        mismatches.append("fungible")
    if identities(nft_movements(python)) != sorted(nft):
        mismatches.append("nft")
    if identities(mint_burn(python)) != sorted(mint):
        mismatches.append("mint")
    if py_flow != flow:
        mismatches.append("flow")
    bq = bigquery_products(python, source["balances"])
    bq_public = {key: value for key, value in bq.items() if key != "rows"}
    if bq.get("rows"):
        got = {
            "fungible": sorted((row["case_id"], row["event_reference"]) for row in bq["rows"] if row["product"] == "fungible"),
            "nft": sorted((row["case_id"], row["event_reference"]) for row in bq["rows"] if row["product"] == "nft"),
            "mint": sorted((row["case_id"], row["event_reference"]) for row in bq["rows"] if row["product"] == "mint"),
        }
        if got["fungible"] != identities(fungible_transfers(python)):
            mismatches.append("bigquery_fungible")
        if got["nft"] != identities(nft_movements(python)):
            mismatches.append("bigquery_nft")
        if got["mint"] != identities(mint_burn(python)):
            mismatches.append("bigquery_mint")
        bq_flow = []
        for row in bq["rows"]:
            if row["product"] != "flow":
                continue
            bq_flow.append({
                "level": row["level"], "account": row["account"], "asset_id": row["asset_id"], "amount_unit": row["amount_unit"],
                "inflow_raw": row["inflow_raw"], "outflow_raw": row["outflow_raw"], "net_raw": row["net_raw"],
                "balance_delta_raw": row["balance_delta_raw"], "unexplained_raw": row["unexplained_raw"],
                "balance_status": row["balance_status"],
            })
        bq_flow.sort(key=flow_key)
        if bq_flow != py_flow:
            mismatches.append("bigquery_flow")
            write_json(PUBLIC / "internal" / "product_flow_mismatch.json", {"python": py_flow, "bigquery": bq_flow})
    report = {
        "duckdb_products_match_python": not any(item in mismatches for item in ("fungible", "nft", "mint", "flow")),
        "bigquery_products_match_python": not any(item.startswith("bigquery") for item in mismatches),
        "mismatches": mismatches,
        "fungible_rows": len(fungible),
        "nft_rows": len(nft),
        "mint_rows": len(mint),
        "flow_rows": len(flow),
        "bigquery": bq_public,
    }
    write_json(PUBLIC / "product_reconciliation.json", report)
    print(json.dumps({key: report[key] for key in ("duckdb_products_match_python", "bigquery_products_match_python", "mismatches", "fungible_rows", "nft_rows", "mint_rows", "flow_rows")}))


if __name__ == "__main__":
    main()
