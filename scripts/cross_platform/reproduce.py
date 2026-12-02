"""Run all three V0.3 products locally against the published synthetic inputs."""
import argparse
from collections import Counter
import json

import duckdb

from models import DATA, ROOT, PRODUCT_FIELDS, PRODUCT_KEYS, compiled, compare_exports, normalized_rows, validate_fixtures


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def reproduce():
    samples = DATA / "samples"
    inputs = load(samples / "synthetic_native.json")
    expected = load(samples / "synthetic_expected.json")
    archived = load(samples / "synthetic_bigquery_results.json")
    validate_fixtures(inputs)
    results = {}
    with duckdb.connect() as connection:
        for name, keys in PRODUCT_KEYS.items():
            sql_by_engine = {}
            for engine in ("bigquery", "duckdb"):
                sql_path = ROOT / "sql" / engine / "cross_platform/fixtures" / f"{name}.sql"
                sql = sql_path.read_text(encoding="utf-8")
                if sql.split("\n", 1)[1] != compiled(inputs, name, engine):
                    raise ValueError(f"The checked-in {engine} fixture SQL differs from its inputs: {name}")
                sql_by_engine[engine] = sql
            rows = normalized_rows(connection, sql_by_engine["duckdb"])
            subset = Counter(tuple(row[key] for key in PRODUCT_FIELDS[name]) for row in rows)
            if subset != Counter(map(tuple, expected[name])):
                raise ValueError(f"Unexpected result for {name}")
            if differences := compare_exports(name, rows, archived[name]):
                raise ValueError(f"{name}: archive differences at {differences}")
            results[name] = sorted(rows, key=lambda row: tuple(row[key] for key in keys))
        edge_sql = ROOT / "sql/duckdb/cross_platform/checks/review_edge_cases.sql"
        edges = normalized_rows(connection, edge_sql.read_text(encoding="utf-8"))
        expected_edges = archived["review_edge_cases"]
        if len(edges) != len(expected_edges) or {row["check_id"]: row["passed"] for row in edges} != {
            row["check_id"]: True for row in expected_edges
        } or any(not row["passed"] for row in expected_edges):
            raise ValueError("The local boundary checks differ from the archived passing BigQuery result")
    return results, edges


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print complete synthetic result rows as JSON")
    args = parser.parse_args()
    products, edges = reproduce()
    if args.json:
        print(json.dumps({"products": products, "boundary_checks": edges}, indent=2))
    else:
        for name, rows in products.items():
            print(f"{name}: {len(rows)} DuckDB rows match the archived BigQuery synthetic result")
        print(f"Boundary checks: {len(edges)} passed")


if __name__ == "__main__":
    main()
