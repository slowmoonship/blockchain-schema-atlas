"""Stable schema fingerprint and a conservative diff.

A dataset that was not fully listed cannot prove that a table or field was
deleted. An unavailable schema cannot prove that its fields were deleted.
"""

import json
import sys
from pathlib import Path

TABLE = (
    "table_type", "partition_type", "partition_field", "partition_granularity",
    "partition_range", "require_partition_filter", "clustering_fields",
)
FIELD = ("parent_field_path", "data_type", "mode")


def cell(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def lines_from(documents):
    produced = []
    complete = set()
    readable = set()
    for document in documents:
        for dataset in document["datasets"]:
            identity = (dataset["project_id"], dataset["dataset_id"])
            if dataset.get("list_complete"):
                complete.add(identity)
            produced.append(("dataset", *identity, dataset.get("accessibility"), bool(dataset.get("list_complete"))))
        for table in document["tables"]:
            identity = (table["project_id"], table["dataset_id"], table["table_id"])
            if table.get("schema_available"):
                readable.add(identity)
            produced.append(("table", *identity, cell(table.get("schema_available")), *(cell(table.get(key)) for key in TABLE)))
        for field in document["fields"]:
            produced.append((
                "field", field["project_id"], field["dataset_id"], field["table_id"], field["field_path"],
                *(cell(field.get(key)) for key in FIELD),
            ))
    return ["\t".join(str(part) for part in row) for row in sorted(produced)], complete, readable


def confirmed_changes(previous, current):
    old_lines, _, _ = lines_from(previous)
    new_lines, complete, readable = lines_from(current)
    old, new = set(old_lines), set(new_lines)
    added = sorted(new - old)
    removed = []
    for line in sorted(old - new):
        kind, project, dataset, *rest = line.split("\t")
        if (project, dataset) not in complete:
            continue
        if kind == "field":
            table = rest[0]
            if (project, dataset, table) not in readable:
                continue
        removed.append(line)
    return {
        "added": added,
        "removed": removed,
        "complete_datasets": len(complete),
        "changed": bool(added or removed),
    }


def diff_text(previous, current):
    old, new = set(previous.splitlines()), set(current.splitlines())
    complete, readable = set(), set()
    for line in new:
        kind, project, dataset, *rest = line.split("\t")
        if kind == "dataset" and rest[1] == "True":
            complete.add((project, dataset))
        if kind == "table" and rest[1] == "true":
            readable.add((project, dataset, rest[0]))
    removed = []
    for line in sorted(old - new):
        kind, project, dataset, *rest = line.split("\t")
        if (project, dataset) not in complete:
            continue
        if kind == "field" and (project, dataset, rest[0]) not in readable:
            continue
        removed.append(line)
    added = sorted(new - old)
    return {
        "added": added,
        "removed": removed,
        "complete_datasets": len(complete),
        "changed": bool(added or removed),
    }


def main():
    action = sys.argv[1]
    if action == "write":
        output, *sources = sys.argv[2:]
        documents = [json.loads(Path(source).read_text(encoding="utf-8")) for source in sources]
        text, complete, _ = lines_from(documents)
        if not complete:
            raise SystemExit(1)
        Path(output).write_text("\n".join(text) + ("\n" if text else ""), encoding="utf-8")
        return
    if action == "compare":
        previous, current, diff = sys.argv[2:]
        result = diff_text(Path(previous).read_text(encoding="utf-8"), Path(current).read_text(encoding="utf-8"))
        if not result["complete_datasets"]:
            raise SystemExit(1)
        Path(diff).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        raise SystemExit(3 if result["changed"] else 0)
    raise SystemExit("Usage: fingerprint.py write OUTPUT BATCH... | compare PREVIOUS CURRENT DIFF")


if __name__ == "__main__":
    main()
