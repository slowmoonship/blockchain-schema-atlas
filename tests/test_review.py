import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from atlas.acquire import MIB, Metadata, checks_sql, source_ids
from atlas.analyze import cross_matrix
from atlas.common import read, write
from atlas.identity import identify, identity_counts
from atlas.validate import credential_paths


class PagingTests(unittest.TestCase):
    def test_console_job_region_is_not_a_dataset_candidate(self):
        page = "?ws=!1m7!1m6!12m5!1m3!1sweb3-publicgoods!2sus-central1!3sjob-id!2e2"
        self.assertEqual(source_ids(page, "ens"), [])

    def api(self, replies):
        api = Metadata.__new__(Metadata)
        api.errors = []
        api.error = lambda *entry: api.errors.append(entry)
        api.get = lambda *_: next(replies)
        return api

    def table(self):
        return {"tableReference": {"projectId": "p", "datasetId": "d", "tableId": "t"}}

    def test_empty_page_with_token_does_not_stop_listing(self):
        with tempfile.TemporaryDirectory() as temp:
            api = self.api(iter([
                {"kind": "bigquery#tableList", "nextPageToken": "next"},
                {"kind": "bigquery#tableList", "tables": [self.table()]},
            ]))
            values, complete = api.pages("list_tables", "/", "p.d", "tables", Path(temp))
            self.assertTrue(complete)
            self.assertEqual(values, [self.table()])
            self.assertEqual(len(list(Path(temp).glob("*.json"))), 2)

    def test_bad_page_and_repeated_token_mark_partial(self):
        for second in ({"kind": "wrong"},
                       {"kind": "bigquery#tableList", "nextPageToken": "again"},
                       {"kind": "bigquery#tableList", "tables": [{"tableReference": None}]}):
            with tempfile.TemporaryDirectory() as temp:
                api = self.api(iter([
                    {"kind": "bigquery#tableList", "tables": [self.table()], "nextPageToken": "again"}, second]))
                values, complete = api.pages("list_tables", "/", "p.d", "tables", Path(temp))
                self.assertEqual(values, [self.table()])
                self.assertFalse(complete)
                self.assertEqual(len(api.errors), 1)


class SqlTests(unittest.TestCase):
    def setup_ods(self, root):
        datasets = {"p.a": {"get_dataset": True, "list_complete": True, "listed_ids": []},
                    "p.b": {"get_dataset": True, "list_complete": True, "listed_ids": []}}
        write(root / "ods/collection.json", {"datasets": datasets})
        for dataset in datasets:
            write(root / "ods/datasets" / dataset / "get.json", {"location": "US"})

    @patch("atlas.acquire.bigquery.Client")
    def test_unknown_submission_blocks_followup_and_persists_journal(self, client):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.setup_ods(root)
            calls = []

            def query(text, job_config, **kwargs):
                calls.append((text, job_config.dry_run, job_config.maximum_bytes_billed, kwargs["location"]))
                if job_config.dry_run:
                    return SimpleNamespace(total_bytes_processed=MIB)
                journal = read(root / "ods/sql/usage.json")
                self.assertFalse(journal["billed_totals_complete"])
                self.assertEqual(journal["checks"][-1]["submission_state"], "pending")
                raise TimeoutError

            client.return_value.query.side_effect = query
            result = checks_sql(root, "p", 2)
            self.assertFalse(result["billed_totals_complete"])
            self.assertEqual(result["submitted"], 1)
            self.assertEqual([c[1:] for c in calls], [(True, 100 * MIB, "US"), (False, 100 * MIB, "US")])
            self.assertTrue(all(".INFORMATION_SCHEMA.TABLES" in c[0] for c in calls))

    @patch("atlas.acquire.bigquery.Client")
    def test_missing_or_over_cap_dry_run_is_never_submitted(self, client):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.setup_ods(root)
            client.return_value.query.side_effect = [SimpleNamespace(total_bytes_processed=None),
                                                      SimpleNamespace(total_bytes_processed=101 * MIB)]
            result = checks_sql(root, "p", 2)
            self.assertEqual((result["submitted"], result["dry_runs"]), (0, 2))
            with self.assertRaises(ValueError):
                checks_sql(root, "p", 11)


class IdentityTests(unittest.TestCase):
    def dataset(self, name, source=None):
        return {"project_id": "p", "dataset_id": name, "linked_source_project_id": "origin" if source else None,
                "linked_source_dataset_id": source, "location": "US", "accessibility": "ACCESSIBLE"}

    def table(self, dataset, name, kind="TABLE", query=None):
        return {"project_id": "p", "dataset_id": dataset, "table_id": name, "table_type": kind,
                "strict_fingerprint": "strict", "structural_fingerprint": "structure", "view_definition": query}

    def test_shared_source_and_proven_view_only(self):
        datasets = [self.dataset("a", "store"), self.dataset("b", "store"), self.dataset("c")]
        tables = [self.table("a", "x"), self.table("b", "x"), self.table("c", "x"),
                  self.table("c", "view", "VIEW", "SELECT * FROM `p.a.x`"),
                  self.table("c", "filtered", "VIEW", "SELECT * FROM `p.a.x` WHERE false")]
        result = identity_counts(datasets, tables, identify(datasets, tables))
        self.assertEqual((result["accessible_resources"], result["object_resources"], result["strict_schemas"]), (2, 3, 1))

    def test_chain_with_partial_access_marks_unobserved_concept_unverifiable(self):
        ds = [{"project_id": "p", "dataset_id": k, "blockchain": "chain", "blockchain_family": [],
               "accessibility": a} for k, a in [("known", "ACCESSIBLE"), ("missing", "UNAVAILABLE")]]
        matrix = list(cross_matrix(ds, {"chain": []}, {}))
        self.assertTrue(matrix)
        self.assertTrue(all(row["status"] == "UNVERIFIABLE" for row in matrix))


class ArchiveTests(unittest.TestCase):
    def test_credential_pattern_identifies_file_without_value(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write(root / "ods/proof.json", {"refresh_token": "x" * 24})
            self.assertEqual(credential_paths(root), ["ods/proof.json"])


class RelationshipTests(unittest.TestCase):
    def test_versioned_transaction_table_is_not_a_join_to_its_previous_version(self):
        from atlas.normalize import relationships
        with tempfile.TemporaryDirectory() as temp:
            base = {"project_id": "p", "dataset_id": "d"}
            names = ["history_transactions", "history_transactions_v2", "history_contract_events"]
            tables = [dict(base, table_id=n, fully_qualified_name=f"p.d.{n}") for n in names]
            cols = [dict(base, table_id=n, field_path="transaction_hash", data_type="STRING", mode="NULLABLE") for n in names]
            computed = relationships(Path(temp), tables, cols, [], {}, {"sources": {}}, "2026-11-26")
            self.assertEqual([(r["from_table_id"], r["to_table_id"]) for r in computed],
                             [("history_contract_events", "history_transactions")])
