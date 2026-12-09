"""Read-only BigQuery metadata collection for an explicit dataset scope.

Metadata methods used: datasets.get, tables.list, tables.get.
This module does not submit query jobs.
"""

import argparse
import json
import random
import time
from datetime import UTC, datetime
from pathlib import Path

import google.auth
from google.api_core.exceptions import GoogleAPIError
from google.cloud import bigquery

from atlas.normalize import build_table

PROJECT = "bigquery-public-data"
LAYOUT = (
    "partition_type", "partition_field", "partition_granularity", "partition_range",
    "require_partition_filter", "clustering_fields",
)
FIELD = ("field_path", "parent_field_path", "data_type", "mode")
TABLE_KEYS = ("project_id", "dataset_id", "table_id", "schema_available", "table_type", *LAYOUT)


def now():
    return datetime.now(UTC).isoformat(timespec="seconds")


def select(row, keys):
    return {key: row.get(key) for key in keys}


def atomic(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(path)


def call(action, attempts=4):
    delay = 1.0
    for attempt in range(attempts):
        try:
            return action(), None
        except (GoogleAPIError, TimeoutError, ConnectionError) as exc:
            code = getattr(exc, "code", None)
            if attempt == attempts - 1 or code in {401, 403, 404}:
                return None, exc
            time.sleep(delay + random.random() * 0.2)
            delay *= 2
    raise RuntimeError("retry loop ended without a result")


def reason_for(exc):
    code = getattr(exc, "code", None)
    if code == 403:
        return "currently_inaccessible"
    if code == 404:
        return "unconfirmed"
    return "collection_failure"


def collect(client, scope, batch_name):
    started = now()
    batch = next(item for item in scope["batches"] if item["name"] == batch_name)
    targets = [row for row in scope["datasets"] if row["batch"] == batch_name]
    datasets, tables, fields = [], [], []
    checks = {}
    requests = {"datasets.get": 0, "tables.list": 0, "tables.get": 0, "retries": 0}

    def once(counter, action):
        requests[counter] += 1
        value, error = call(action)
        if error is not None and requests[counter] > 0:
            pass
        return value, error

    allowed = {row["project_id"] for row in scope["datasets"]}
    for target in targets:
        if target["project_id"] not in allowed:
            raise ValueError("Dataset is outside the reviewed public scope")
        name = target["dataset_id"]
        fq = f"{target['project_id']}.{name}"
        identity = dict(project_id=target["project_id"], dataset_id=name, blockchain=target["blockchain"])
        dataset, error = call(lambda fq=fq: client.get_dataset(fq, timeout=30))
        requests["datasets.get"] += 1
        if error is not None:
            status = reason_for(error)
            checks[fq] = status
            if status == "currently_inaccessible":
                datasets.append({**identity, "accessibility": "UNAVAILABLE", "list_complete": False})
            else:
                datasets.append({**identity, "accessibility": "UNKNOWN", "list_complete": False})
            continue
        datasets.append({
            **identity,
            "accessibility": "ACCESSIBLE",
            "location": dataset.location,
            "list_complete": False,
        })
        refs, error = call(lambda fq=fq: list(client.list_tables(fq, timeout=30)))
        requests["tables.list"] += 1
        if error is not None:
            checks[fq] = reason_for(error)
            continue
        datasets[-1]["list_complete"] = True
        for ref in refs:
            if ref.project != target["project_id"] or ref.dataset_id != name:
                raise ValueError("Unexpected table reference")
            table_id = f"{fq}.{ref.table_id}"
            table, error = call(lambda ref=ref: client.get_table(ref.reference, timeout=30))
            requests["tables.get"] += 1
            if error is not None:
                tables.append({**identity, "table_id": ref.table_id, "schema_available": False})
                checks[table_id] = reason_for(error)
                continue
            raw = table.to_api_repr()
            row, columns, *_ = build_table(fq, ref.table_id, raw, {}, started, {})
            tables.append(select(row, TABLE_KEYS) | {"blockchain": target["blockchain"]})
            fields.extend(
                select(column, ("project_id", "dataset_id", "table_id", *FIELD)) | {"blockchain": target["blockchain"]}
                for column in columns
            )
            if not row["schema_available"]:
                checks[table_id] = "collection_failure"
    return {
        "observed_at": started,
        "finished_at": now(),
        "projects": sorted({row["project_id"] for row in targets}),
        "batch": batch_name,
        "source": "bigquery.datasets.get,bigquery.tables.list,bigquery.tables.get",
        "query_jobs": 0,
        "requests": requests,
        "datasets": datasets,
        "tables": tables,
        "fields": fields,
        "checks": checks,
        "scope_datasets": len(targets),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", type=Path, required=True)
    parser.add_argument("--batch", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    scope = json.loads(args.scope.read_text())
    credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/bigquery.readonly"])
    with bigquery.Client(project=PROJECT, credentials=credentials) as client:
        result = collect(client, scope, args.batch)
    atomic(args.output, result)
    print(json.dumps({
        "batch": result["batch"],
        "datasets": len(result["datasets"]),
        "tables": len(result["tables"]),
        "fields": len(result["fields"]),
        "checks": len(result["checks"]),
        "requests": result["requests"],
        "query_jobs": result["query_jobs"],
    }))


if __name__ == "__main__":
    main()
