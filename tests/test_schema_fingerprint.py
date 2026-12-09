import json
import unittest

from scripts.schema_watch.fingerprint import confirmed_changes


def document(complete=True, tables=None, fields=None):
    return {
        "datasets": [{
            "project_id": "public",
            "dataset_id": "chain",
            "accessibility": "ACCESSIBLE" if complete else "UNAVAILABLE",
            "list_complete": complete,
        }],
        "tables": tables or [],
        "fields": fields or [],
    }


def table(name="tx", available=True):
    return {
        "project_id": "public", "dataset_id": "chain", "table_id": name,
        "schema_available": available, "table_type": "TABLE", "partition_type": None,
        "partition_field": None, "partition_granularity": None, "partition_range": None,
        "require_partition_filter": None, "clustering_fields": None,
    }


def field(path="hash", table_name="tx"):
    return {
        "project_id": "public", "dataset_id": "chain", "table_id": table_name,
        "field_path": path, "parent_field_path": None, "data_type": "STRING", "mode": "NULLABLE",
    }


class Fingerprint(unittest.TestCase):
    def test_identical_snapshots_have_no_change(self):
        snap = [document(tables=[table()], fields=[field()])]
        self.assertFalse(confirmed_changes(snap, snap)["changed"])

    def test_added_table_is_visible_and_incomplete_listing_cannot_delete(self):
        before = [document(tables=[table()], fields=[field()])]
        added = [document(tables=[table(), table("new")], fields=[field()])]
        self.assertEqual(len(confirmed_changes(before, added)["added"]), 1)
        hidden = [document(complete=False)]
        result = confirmed_changes(before, hidden)
        self.assertEqual(result["removed"], [])
        self.assertTrue(all(line.startswith("dataset\t") for line in result["added"]))

    def test_unread_schema_cannot_delete_fields(self):
        before = [document(tables=[table()], fields=[field()])]
        unread = [document(tables=[table(available=False)], fields=[])]
        result = confirmed_changes(before, unread)
        self.assertFalse(any(line.startswith("field\t") for line in result["removed"]))
        self.assertTrue(result["changed"])


if __name__ == "__main__":
    unittest.main()
