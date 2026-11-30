import csv
import hashlib
import json
import subprocess
from datetime import UTC, datetime
from importlib.metadata import version
from platform import python_version
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "config"
VERSION = "V0.1"
NULL = r"\N"


def now():
    return datetime.now(UTC).isoformat(timespec="seconds")


def timestamp(value):
    return datetime.fromtimestamp(int(value) / 1000, UTC).isoformat() if value is not None else None


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, obj):
    output(path, json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def output(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(body)
    temp.replace(path)


def rows(root, name):
    return read(root / name[:3] / f"{name}.json")


def code_info():
    paths = sorted(p for base in ("src", "scripts", "config") for p in (ROOT / base).rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts) + [ROOT / "pyproject.toml"]
    git = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    return {"git_head_at_generation": git.stdout.strip() or None,
            "runtime_versions": {"python": python_version(), **{p: version(p) for p in (
                "google-cloud-bigquery", "google-auth", "pyarrow", "requests")}},
            "source_sha256": digest({str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                     for p in paths})}


def csv_cell(value):
    if value is None:
        return NULL
    if isinstance(value, (str, int, float)) and not isinstance(value, bool):
        if isinstance(value, str) and value.startswith("\\"):
            return "\\" + value
        return value
    return canonical(value)


def arrow_schema(fields):
    types = {"str": pa.string(), "int": pa.int64(), "bool": pa.bool_(),
             "float": pa.float64(), "json": pa.string(), "strings": pa.list_(pa.string())}
    return pa.schema([(key, types[kind]) for key, kind in fields.items()])


def export(root, name, records, definition):
    directory = root / name[:3]
    fields = definition["fields"]
    schema = arrow_schema(fields)
    if any(set(row) - fields.keys() for row in records):
        raise ValueError(f"unregistered field in {name}")
    records = [{key: row.get(key) for key in fields} for row in records]
    records.sort(key=lambda row: tuple(str(row[key]) for key in definition["primary_key"]))
    write(directory / f"{name}.json", records)
    path = directory / f"{name}.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fields)
        writer.writeheader()
        writer.writerows({key: csv_cell(value) for key, value in row.items()} for row in records)
    parquet = [{k: canonical(v) if v is not None and fields[k] == "json" else v
                for k, v in row.items()} for row in records]
    pq.write_table(pa.Table.from_pylist(parquet, schema=schema), directory / f"{name}.parquet")
