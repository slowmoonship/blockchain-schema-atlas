"""Offline acceptance checks for V0.3."""
from copy import deepcopy
from pathlib import Path
import csv
import json
import struct
import sys
import unittest

import duckdb
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/cross_platform"))

from models import DATA, PRODUCT_KEYS, compiled, compare_exports, fixed_scale, normalized_rows
from reproduce import load, reproduce


class CrossPlatformRelease(unittest.TestCase):
    def test_three_products_and_six_edges(self):
        products, edges = reproduce()
        self.assertEqual({k: len(v) for k, v in products.items()},
                         {"dws_network_activity": 3, "dws_transaction_fees": 3, "dws_native_asset_movements": 12})
        self.assertEqual(len(edges), 6)

    def test_exact_uint256_amount_and_signed_lamport(self):
        raw = str(2**256 - 1)
        self.assertEqual(fixed_scale(raw, 18).replace(".", ""), raw)
        self.assertEqual(fixed_scale("-5001", 9), "-0.000005001")

    def test_duplicate_fractional_and_missing_btc_inputs(self):
        fixtures = load(DATA / "samples/synthetic_native.json")
        for mutation in ("duplicate", "fractional", "missing"):
            with self.subTest(mutation=mutation), duckdb.connect() as conn:
                modified = deepcopy(fixtures)
                rows = modified["btc_transaction_inputs"]
                row = next(r for r in rows if r["tx_id"] == "btc-regular")
                if mutation == "duplicate":
                    rows.append(deepcopy(row))
                else:
                    row["value_raw"] = "3999.9" if mutation == "fractional" else None
                fees = normalized_rows(conn, compiled(modified, "common_transaction_fees", "duckdb"))
                self.assertNotIn("btc-regular", {r["tx_id"] for r in fees})

    def test_comparison_detects_mismatched_or_duplicate_values(self):
        model = "dws_transaction_fees"
        baseline = load(DATA / "samples/synthetic_bigquery_results.json")[model]
        changed = deepcopy(baseline)
        changed[0]["total_raw"] = "7"
        self.assertTrue(compare_exports(model, baseline, changed))
        self.assertTrue(compare_exports(model, baseline, baseline[:-1]))
        self.assertTrue(compare_exports(model, baseline, baseline + baseline[-1:]))
        self.assertTrue(compare_exports(model, baseline + baseline[-1:], baseline))
        self.assertEqual(compare_exports(model, [], []), [])

    def test_export_formats_agree_for_synthetic_products(self):
        for name in PRODUCT_KEYS:
            path = DATA / "products" / name
            rows = load(path.with_suffix(".json"))
            table = pq.read_table(path.with_suffix(".parquet"))
            self.assertEqual(len(rows), table.num_rows)
            with path.with_suffix(".csv").open(newline="", encoding="utf-8") as fd:
                csv_rows = list(csv.DictReader(fd))
            self.assertEqual(len(csv_rows), len(rows))
            for record, fields, parquet in zip(rows, csv_rows, table.to_pylist(), strict=True):
                for key, value in record.items():
                    if isinstance(value, (dict, list)):
                        self.assertEqual(json.loads(fields[key]), value)
                        self.assertEqual(json.loads(parquet[key]), value)
                    else:
                        self.assertEqual(fields[key], r"\N" if value is None else str(value))
                        self.assertEqual(parquet[key], value)

    def test_release_figures(self):
        directory = ROOT / "assets/social/cross_platform"
        cards = sorted(directory.glob("*.png"))
        self.assertEqual(len(cards), 4)
        for card in cards:
            header = card.read_bytes()[:24]
            self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", header[16:24]), (1600, 900))
            self.assertTrue(card.with_suffix(".svg").is_file())

    def test_evidence_scope_and_budget(self):
        summary = load(DATA / "evidence/review_summary.json")
        matrix = load(DATA / "evidence/model_validation.json")
        contracts = load(ROOT / "catalog/cross_platform/contracts.json")
        self.assertEqual(set(contracts), {r["model"] for r in matrix})
        self.assertEqual(len(matrix), 21)
        self.assertEqual(sum("LIVE_SAMPLE_TESTED" in r["statuses"] for r in matrix), 18)
        self.assertEqual(sum(summary["table_mapping_classes"].values()), 27)
        self.assertEqual(summary["table_mapping_classes"]["EQUIVALENT"], 0)
        query = summary["bigquery"]
        self.assertEqual(query["completed"], 14)
        self.assertEqual(query["billed_bytes"], 555 * 1024**2)
        self.assertLess(query["billed_bytes"], query["cumulative_cap"])
        self.assertTrue(all(r["differences"] == 0 for r in summary["parity"]))


if __name__ == "__main__":
    unittest.main()
