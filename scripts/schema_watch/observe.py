"""Collect only structural BigQuery metadata for the reviewed Ethereum pilot scope."""

import argparse
import json
import re
from datetime import UTC, datetime
from pathlib import Path

import google.auth
from google.api_core.exceptions import GoogleAPIError
from google.cloud import bigquery

from atlas.normalize import build_table, timestamp

PROJECT = "bigquery-public-data"
NAMESPACE = re.compile(r"blockchain_analytics_ethereum_[a-z0-9_]+")
TABLE = re.compile(r"[A-Za-z0-9_]+")
LAYOUT = ("partition_type", "partition_field", "partition_granularity",
          "partition_range", "require_partition_filter", "clustering_fields")
FIELD = ("field_path", "parent_field_path", "data_type", "mode")


def select(row, keys):
    return {key: row.get(key) for key in keys}


def identifier(row):
    return ".".join(row[key] for key in ("project_id", "dataset_id", "table_id") if key in row)


def observe(client, baseline):
    started = datetime.now(UTC).isoformat(timespec="seconds")
    expected = {d["dataset_id"] for d in baseline["datasets"]
                if d["project_id"] == PROJECT and NAMESPACE.fullmatch(d["dataset_id"])}
    datasets, tables, fields = [], [], []
    checks = {}
    scope = f"https://bigquery.googleapis.com/bigquery/v2/projects/{PROJECT}/datasets"

    def failure(id_, exc):
        code = getattr(exc, "code", None)
        reason = {403: "currently_inaccessible", 404: "unconfirmed"}.get(code, "collection_failure")
        checks[id_] = reason
        return reason

    try:
        listed = {d.dataset_id for d in client.list_datasets(PROJECT, timeout=20)
                  if d.project == PROJECT and NAMESPACE.fullmatch(d.dataset_id)}
    except GoogleAPIError as exc:
        failure(PROJECT, exc)
        listed = set()

    for name in sorted(expected | listed):
        fq = f"{PROJECT}.{name}"
        ids = dict(project_id=PROJECT, dataset_id=name, blockchain="ethereum")
        try:
            dataset = client.get_dataset(fq, timeout=20)
        except GoogleAPIError as exc:
            reason = failure(fq, exc)
            if reason == "currently_inaccessible":
                datasets.append(dict(**ids, accessibility="UNAVAILABLE"))
            continue
        datasets.append(dict(**ids, accessibility="ACCESSIBLE", creation_time=timestamp(
            dataset.to_api_repr().get("creationTime"))))
        try:
            refs = list(client.list_tables(fq, timeout=20))
        except GoogleAPIError as exc:
            failure(fq, exc)
            continue
        for ref in refs:
            if ref.project != PROJECT or ref.dataset_id != name or not TABLE.fullmatch(ref.table_id):
                raise ValueError("Unexpected public table ID")
            try:
                table = client.get_table(ref.reference, timeout=20)
            except GoogleAPIError as exc:
                tables.append(dict(**ids, table_id=ref.table_id, schema_available=False))
                failure(f"{fq}.{ref.table_id}", exc)
                continue
            raw = table.to_api_repr()
            row, columns, *_ = build_table(fq, ref.table_id, raw, {}, started, {})
            tables.append(select(row, ("project_id", "dataset_id", "table_id",
                                       "schema_available", "table_type", *LAYOUT)))
            fields.extend(select(c, ("project_id", "dataset_id", "table_id", *FIELD)) for c in columns)
            if not row["schema_available"]:
                checks[f"{fq}.{ref.table_id}"] = "collection_failure"

    for rows in (datasets, tables):
        if len({identifier(row) for row in rows}) != len(rows):
            raise ValueError("Duplicate metadata object")
    paths = {(identifier(row), row["field_path"]) for row in fields}
    if len(paths) != len(fields):
        raise ValueError("Duplicate field path")
    if any(row["parent_field_path"] and (identifier(row), row["parent_field_path"]) not in paths
           for row in fields):
        raise ValueError("Missing parent field")
    return dict(date=started, project=PROJECT, blockchain="ethereum", pattern=NAMESPACE.pattern,
                evidence=scope, datasets=datasets, tables=tables, fields=fields, checks=checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    baseline = {"datasets": json.loads((args.baseline / "dwd/dwd_datasets.json").read_text())}
    if args.previous and args.previous.exists():
        previous = json.loads(args.previous.read_text())
        baseline["datasets"].extend(previous["datasets"])
    credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/bigquery.readonly"])
    with bigquery.Client(project=PROJECT, credentials=credentials) as client:
        result = observe(client, baseline)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key:len(result[key]) for key in ("datasets", "tables", "fields", "checks")}))


if __name__ == "__main__":
    main()
