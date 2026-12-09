"""Run the BigQuery token decoder on synthetic input in the unbilled Sandbox.

The public evidence file omits project ids and job ids. The local journal keeps
them so a failed or unknown submission can still be audited.
"""

import json
import re
import sys
from hashlib import sha256
from pathlib import Path

from google.api_core.exceptions import GoogleAPICallError
from google.auth.transport.requests import AuthorizedSession
from google.cloud import bigquery

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/token_movements"))
sys.path.insert(0, str(ROOT / "scripts/cross_platform_review"))

from cases import bundle
from cloud import adc, now, status, unbound
from decode import COLUMNS, decode_bundle, movement_sort_key
from sql_runner import payload

CAP = 256 * 1024**2
TOTAL = 1024**3
REGION = "US"
INTERNAL = ROOT / "data/token_movements/internal"
PUBLIC = ROOT / "data/token_movements"
SQL = ROOT / "sql/bigquery/token_movements/decode.sql"


def redact(text):
    text = re.sub(r"projects/[A-Za-z0-9_-]+", "projects/[project]", text)
    text = re.sub(r"Job ID: \S+", "Job ID: [redacted]", text)
    text = re.sub(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "[job]", text)
    return text


def evidence(journal):
    jobs = {}
    for name, row in journal.items():
        public = {
            key: value
            for key, value in row.items()
            if key not in {"job_id", "billing_gate_before_dry_run", "billing_gate_before_submit"}
        }
        if "error" in public:
            public["error"] = redact(public["error"])
        jobs[name] = public
    return {
        "per_job_limit_bytes": CAP,
        "cumulative_limit_bytes": TOTAL,
        "actual_processed_bytes": sum(row.get("actual_processed_bytes") or 0 for row in jobs.values()),
        "actual_billed_bytes": sum(row.get("actual_billed_bytes") or 0 for row in jobs.values()),
        "reserved_or_billed_bytes": sum(row.get("budget_bytes") or 0 for row in jobs.values()),
        "invoice_checked": False,
        "jobs": jobs,
    }


def write_json(path, value, private=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    if private:
        temporary.chmod(0o600)
    temporary.replace(path)


def rows_from(result):
    rows = []
    for record in result:
        row = {}
        for key in COLUMNS:
            value = record[key]
            if key in {"batch_item_index", "instruction_index", "inner_instruction_index", "parent_instruction_index", "decimals"}:
                value = None if value is None else int(value)
            row[key] = value
        rows.append(row)
    rows.sort(key=movement_sort_key)
    return rows


def main():
    source = bundle()
    expected = decode_bundle(source)
    logs, instructions = payload(source)
    sql = SQL.read_text()
    params = [
        bigquery.ScalarQueryParameter("logs", "STRING", json.dumps(logs, separators=(",", ":"))),
        bigquery.ScalarQueryParameter("instructions", "STRING", json.dumps(instructions, separators=(",", ":"))),
    ]
    alias = json.loads((ROOT / "data/cross_platform_review/cloud_evidence.json").read_text())["sandbox_selected"]
    project = json.loads((ROOT / "data/cross_platform_review/internal/runtime_projects.json").read_text())[alias]
    creds = adc()
    session = AuthorizedSession(creds)
    client = bigquery.Client(project=project, credentials=creds)
    journal_path = INTERNAL / "job_journal.json"
    journal = json.loads(journal_path.read_text()) if journal_path.exists() else {}
    name = "synthetic_movements"
    sql_hash = sha256(sql.encode()).hexdigest()
    previous = journal.get(name)
    if previous and previous.get("sql_sha256") == sql_hash and previous.get("state") in {
        "COMPLETE", "RESULT_MISMATCH", "SUBMISSION_UNKNOWN", "FAILED_WITH_JOB",
    }:
        print(name, previous["state"], "already recorded")
        return
    if previous:
        journal[f"{name}_{previous.get('checked_at', 'previous')}"] = previous
    reserved = sum(row.get("budget_bytes") or 0 for row in journal.values())
    limit = min(CAP, TOTAL - reserved)
    row = journal[name] = {
        "state": "DRY_RUN_PENDING",
        "checked_at": now(),
        "location": REGION,
        "sql_sha256": sha256(sql.encode()).hexdigest(),
        "expected_rows": len(expected),
        "input": "synthetic_parameters",
        "query_jobs_against_public_tables": 0,
    }
    row["billing_gate_before_dry_run"] = status(session, project)
    if not unbound(row["billing_gate_before_dry_run"]) or limit <= 0:
        row["state"] = "BILLING_GATE_OR_CAP_BLOCKED"
        write_json(journal_path, journal, private=True)
        write_json(PUBLIC / "query_evidence.json", evidence(journal))
        print(name, row["state"])
        return
    dry_config = bigquery.QueryJobConfig(
        dry_run=True, use_query_cache=False, maximum_bytes_billed=limit, query_parameters=params,
    )
    try:
        dry = client.query(sql, location=REGION, job_config=dry_config)
    except GoogleAPICallError as exc:
        row["state"] = "DRY_RUN_FAILED"
        row["error"] = redact(str(exc))[-2000:]
        write_json(journal_path, journal, private=True)
        write_json(PUBLIC / "query_evidence.json", evidence(journal))
        print(name, row["state"])
        print(row["error"])
        return
    estimate = dry.total_bytes_processed or 0
    row["dry_run_bytes"] = estimate
    if estimate > limit:
        row["state"] = "DRY_RUN_OVER_CAP"
        write_json(journal_path, journal, private=True)
        write_json(PUBLIC / "query_evidence.json", evidence(journal))
        print(name, row["state"], estimate)
        return
    row["billing_gate_before_submit"] = status(session, project)
    if not unbound(row["billing_gate_before_submit"]):
        row["state"] = "BILLING_GATE_OR_CAP_BLOCKED"
        write_json(journal_path, journal, private=True)
        write_json(PUBLIC / "query_evidence.json", evidence(journal))
        print(name, row["state"])
        return
    row["budget_bytes"] = estimate
    row["state"] = "SUBMITTING"
    write_json(journal_path, journal, private=True)
    try:
        job = client.query(
            sql, location=REGION,
            job_config=bigquery.QueryJobConfig(
                use_query_cache=False, maximum_bytes_billed=limit, query_parameters=params,
            ),
        )
        row["job_id"] = job.job_id
        row["state"] = "SUBMITTED"
        write_json(journal_path, journal, private=True)
        result = list(job.result(timeout=180))
    except GoogleAPICallError as exc:
        row["state"] = "FAILED_WITH_JOB" if row.get("job_id") else "SUBMISSION_UNKNOWN"
        row["error"] = redact(str(exc))[-2000:]
        row["budget_bytes"] = max(estimate, row.get("budget_bytes") or 0)
        write_json(journal_path, journal, private=True)
        write_json(PUBLIC / "query_evidence.json", evidence(journal))
        print(name, row["state"])
        print(row["error"])
        return
    actual = rows_from(result)
    mismatches = []
    for index, (left, right) in enumerate(zip(expected, actual)):
        for key in COLUMNS:
            if left[key] != right[key]:
                mismatches.append({"index": index, "case_id": left["case_id"], "field": key, "python": left[key], "bigquery": right[key]})
                if len(mismatches) >= 12:
                    break
        if len(mismatches) >= 12:
            break
    if len(expected) != len(actual):
        mismatches.append({"field": "row_count", "python": len(expected), "bigquery": len(actual)})
    row.update({
        "state": "COMPLETE" if not mismatches else "RESULT_MISMATCH",
        "actual_processed_bytes": job.total_bytes_processed,
        "actual_billed_bytes": job.total_bytes_billed,
        "budget_bytes": job.total_bytes_billed or estimate,
        "actual_rows": len(actual),
        "mismatch_count": 0 if len(expected) == len(actual) else abs(len(expected) - len(actual)),
        "field_mismatch_count": sum(1 for item in mismatches if item.get("field") != "row_count"),
    })
    write_json(journal_path, journal, private=True)
    write_json(PUBLIC / "query_evidence.json", evidence(journal))
    if mismatches:
        write_json(INTERNAL / "synthetic_mismatches.json", mismatches, private=True)
    print(name, row["state"], "rows", len(actual), "billed", row["actual_billed_bytes"], "mismatches", len(mismatches))


if __name__ == "__main__":
    main()
