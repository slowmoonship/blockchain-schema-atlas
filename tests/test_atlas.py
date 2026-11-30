import tempfile
import unittest
from pathlib import Path

from atlas.acquire import source_ids
from atlas.changes import diff
from atlas.common import export, write
from atlas.definitions import DEFINITIONS
from atlas.normalize import columns, fingerprints, table_type


class MetadataTests(unittest.TestCase):
    def test_arbitrary_nested_paths_and_order(self):
        raw = [
            {"name": "input", "type": "RECORD", "mode": "REPEATED", "fields": [
                {"name": "nested", "type": "RECORD", "fields": [
                    {"name": "value", "type": "NUMERIC", "precision": "38", "scale": "9"}]}]},
            {"name": "time", "type": "TIMESTAMP"},
        ]
        a = list(columns(raw, {}, "2026-11-26T00:00:00+00:00", "time", ["time"], {}))
        b = list(columns(raw[::-1], {}, "2026-11-26T00:00:00+00:00", "time", ["time"], {}))
        self.assertEqual(a[2]["field_path"], "input.nested.value")
        self.assertEqual(a[2]["parent_field_path"], "input.nested")
        self.assertEqual(a[2]["nesting_depth"], 2)
        self.assertEqual(a[2]["scale"], 9)
        self.assertTrue(a[0]["is_repeated"])
        self.assertTrue(a[-1]["is_partitioning_column"])
        self.assertEqual(a[-1]["clustering_ordinal_position"], 1)
        self.assertNotEqual(fingerprints(a)[0], fingerprints(b)[0])
        self.assertEqual(fingerprints(a)[1], fingerprints(b)[1])

    def test_table_type_uses_clone_definition(self):
        self.assertEqual(table_type({"type": "TABLE", "cloneDefinition": {}}, {}), "CLONE")
        self.assertEqual(table_type({"type": "TABLE", "snapshotDefinition": {}}, {}), "SNAPSHOT")

    def test_discovery_extracts_exact_dataset_not_table(self):
        page = "Read bigquery-public-data.crypto_bitcoin.inputs or ?ws=%211sbase-data-pdp%212sbase_mainnet"
        self.assertEqual(source_ids(page, "supported"), ["base-data-pdp.base_mainnet", "bigquery-public-data.crypto_bitcoin"])


class DiffTests(unittest.TestCase):
    def snapshot(self, root, status, tables):
        ids = {"project_id": "project", "dataset_id": "dataset"}
        for name, rows in [("dwd_datasets", [{**ids, "accessibility": status, "blockchain": "chain"}]),
                           ("dwd_tables", [{**ids, "table_id": t, "schema_available": True} for t in tables]),
                           ("dwd_columns", [])]:
            export(root, name, rows, DEFINITIONS[name])
        write(root / "ods/collection.json", {"datasets": {"project.dataset": {
            "get_dataset": status == "ACCESSIBLE", "list_complete": status == "ACCESSIBLE", "listed_ids": tables}}})

    def test_list_failure_does_not_delete_tables(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            self.snapshot(path / "old", "ACCESSIBLE", ["t"])
            self.snapshot(path / "new", "UNAVAILABLE", [])
            changes = {x["change"] for x in diff(path / "old", path / "new")}
            self.assertEqual(changes, {"TABLE_UNOBSERVED", "DATASET_ACCESSIBILITY_CHANGED"})

    def test_list_success_confirms_table_removal_from_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            self.snapshot(path / "old", "ACCESSIBLE", ["t"])
            self.snapshot(path / "new", "ACCESSIBLE", [])
            self.assertEqual([x["change"] for x in diff(path / "old", path / "new")], ["TABLE_REMOVED_FROM_LIST"])
