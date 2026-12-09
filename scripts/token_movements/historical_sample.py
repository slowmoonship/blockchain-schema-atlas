"""Compare one historical USDC Transfer across two RPCs and, if it fits, BigQuery.

The public evidence omits raw payloads, project ids, and job ids.
"""

import json
import sys
from hashlib import sha256
from pathlib import Path

import requests
from google.auth.transport.requests import AuthorizedSession
from google.cloud import bigquery

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/token_movements"))
sys.path.insert(0, str(ROOT / "scripts/cross_platform_review"))

from cloud import adc, now, status, unbound
from decode import decode_bundle
from live_samples import TRANSFER, USDC, first, word

ARCHIVE = ["https://eth.drpc.org", "https://rpc.mevblocker.io"]

CAP = 256 * 1024**2
BLOCK = 21_000_000
SQL = """
SELECT block_number, block_hash, transaction_hash, log_index, address, data, topics, removed
FROM `bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.logs`
WHERE block_timestamp BETWEEN TIMESTAMP_SECONDS(@start_time) AND TIMESTAMP_SECONDS(@end_time)
  AND block_number = @block_number
  AND address = @address
  AND topics[SAFE_OFFSET(0)] = @signature
  AND removed IS NOT TRUE
ORDER BY log_index
LIMIT 5
"""


def write_json(path, value, private=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    if private:
        temporary.chmod(0o600)
    temporary.replace(path)


def main():
    _, block = first([(ARCHIVE[0], "eth_getBlockByNumber", [hex(BLOCK), False])])
    stamp = int(block["timestamp"], 16)
    log_url, logs = first([(url, "eth_getLogs", [{
        "fromBlock": hex(BLOCK), "toBlock": hex(BLOCK), "address": USDC, "topics": [TRANSFER],
    }]) for url in ARCHIVE])
    log = next(item for item in logs if not item.get("removed"))
    _, receipt = first([(url, "eth_getTransactionReceipt", [log["transactionHash"]]) for url in ARCHIVE if url != log_url])
    match = next(item for item in receipt["logs"] if item["logIndex"] == log["logIndex"])
    agreed = match["data"].lower() == log["data"].lower() and [t.lower() for t in match["topics"]] == [t.lower() for t in log["topics"]]
    hand = word(log["data"])
    source = {"logs": [{
        "case_id": "historical-usdc", "block_number": BLOCK, "block_hash": log["blockHash"],
        "transaction_hash": log["transactionHash"], "log_index": int(log["logIndex"], 16),
        "removed": False, "transaction_status": "success" if receipt["status"] == "0x1" else "reverted",
        "address": log["address"], "topics": log["topics"], "data": log["data"],
        "interfaces": ["ERC20"], "decimals": 6, "decimals_scope": "historical_block",
    }], "instructions": [], "balances": [], "boundaries": []}
    decoded = decode_bundle(source)[0]
    alias = json.loads((ROOT / "data/cross_platform_review/cloud_evidence.json").read_text())["sandbox_selected"]
    project = json.loads((ROOT / "data/cross_platform_review/internal/runtime_projects.json").read_text())[alias]
    creds = adc()
    session = AuthorizedSession(creds)
    gate = status(session, project)
    evidence = {
        "case_id": "historical-usdc",
        "block_number": BLOCK,
        "block_time": stamp,
        "transaction_hash": log["transactionHash"],
        "log_index": int(log["logIndex"], 16),
        "receipt_fields_agree": agreed,
        "independent_hex_amount": hand,
        "decoded_amount_raw": decoded["amount_raw"],
        "hand_amount_agrees": hand == decoded["amount_raw"],
        "movement_type": decoded["movement_type"],
        "verification_status": decoded["verification_status"],
        "bigquery": {"state": "NOT_RUN"},
    }
    if not unbound(gate):
        evidence["bigquery"] = {"state": "BILLING_GATE_OR_CAP_BLOCKED"}
    else:
        params = [
            bigquery.ScalarQueryParameter("start_time", "INT64", stamp - 1),
            bigquery.ScalarQueryParameter("end_time", "INT64", stamp + 1),
            bigquery.ScalarQueryParameter("block_number", "INT64", BLOCK),
            bigquery.ScalarQueryParameter("address", "STRING", USDC),
            bigquery.ScalarQueryParameter("signature", "STRING", TRANSFER),
        ]
        client = bigquery.Client(project=project, credentials=creds)
        dry = client.query(SQL, location="US", job_config=bigquery.QueryJobConfig(
            dry_run=True, use_query_cache=False, maximum_bytes_billed=CAP, query_parameters=params,
        ))
        estimate = dry.total_bytes_processed or 0
        evidence["bigquery"] = {"state": "DRY_RUN", "dry_run_bytes": estimate, "checked_at": now(), "location": "US",
                                "sql_sha256": sha256(SQL.encode()).hexdigest()}
        if estimate <= CAP and unbound(status(session, project)):
            job = client.query(SQL, location="US", job_config=bigquery.QueryJobConfig(
                use_query_cache=False, maximum_bytes_billed=CAP, query_parameters=params,
            ))
            rows = list(job.result(timeout=180))
            found = next((row for row in rows if row["transaction_hash"].lower() == log["transactionHash"].lower()
                          and row["log_index"] == int(log["logIndex"], 16)), None)
            evidence["bigquery"].update({
                "state": "COMPLETE",
                "actual_processed_bytes": job.total_bytes_processed,
                "actual_billed_bytes": job.total_bytes_billed,
                "returned_rows": len(rows),
                "selected_log_present": found is not None,
                "selected_data_agrees": bool(found) and found["data"].lower() == log["data"].lower(),
            })
            write_json(ROOT / "data/token_movements/internal/historical_usdc_job.json", {
                "job_id": job.job_id, "estimate": estimate,
            }, private=True)
    write_json(ROOT / "data/token_movements/historical_sample.json", evidence)
    print(json.dumps({key: evidence[key] for key in ("block_number", "hand_amount_agrees", "movement_type", "bigquery")}))


if __name__ == "__main__":
    main()
