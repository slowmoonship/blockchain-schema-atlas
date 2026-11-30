import re
import unittest

from atlas.common import read
from atlas.modeling.evidence import CONFIG_DIR, pattern_rows, sem_labels
from atlas.modeling.features import VARIANTS, blind, clusters, distance, field_name, linkage, vectors
from atlas.modeling.models import model_rows
from atlas.modeling.pipeline import baseline


class FeatureContracts(unittest.TestCase):
    def payload(self, tables):
        return {"table_names": tables, "field_names": [], "design": [], "types": {},
                "object_mix": {}, "shape": [0.0, None]}

    def test_name_standardization_does_not_equate_foreign_identifier_domains(self):
        self.assertEqual(field_name("Parent.txHash", True), "parent.transaction_hash")
        self.assertEqual(field_name("Parent.txHash", False), "Parent.txHash")
        self.assertEqual(field_name("signature", True), "signature")
        self.assertEqual(blind("tron_internal_transactions", re.compile(r"^tron(?=_)", re.I)),
                         "_CHAIN__internal_transactions")

    def test_linkage_is_deterministic_and_uses_weighted_average(self):
        a, b, c = self.payload(["blocks"]), self.payload(["blocks"]), self.payload(["tx"])
        one = {"d-b": b, "d-c": c, "d-a": a}
        two = {"d-c": c, "d-a": a, "d-b": b}
        actual, membership = linkage(one, cut=0.05)
        self.assertEqual((actual, membership), linkage(two, cut=0.05))
        self.assertEqual(actual[0], ("m-001", "d-a", "d-b", 0.0, 2))
        self.assertEqual(actual[1][-2], distance(a, c))
        self.assertEqual(membership["d-a"], membership["d-b"])
        self.assertNotEqual(membership["d-a"], membership["d-c"])


class SnapshotContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs = baseline()
        cls.sources = read(CONFIG_DIR / "sources.json")
        cls.labels = list(sem_labels(cls.inputs, cls.sources))

    def test_mempool_is_not_classified_as_confirmed_transactions(self):
        mempool = [r for r in self.labels if r["dataset_id"] == "mempool_dumpster"]
        self.assertEqual([r["label"] for r in mempool], ["MEMPOOL"])

    def test_curated_patterns_recheck_case_fields(self):
        patterns, examples = pattern_rows(self.inputs, self.sources)
        self.assertEqual(len(patterns), 12)
        self.assertTrue(all(e["evidence"] for e in examples))
        self.assertTrue(all(len(e["source_urls"]) == 0 or e["source_urls"][0].startswith("https://") for e in examples))

    def test_alias_and_derived_filters_have_distinct_effects(self):
        rows = list(vectors(self.inputs, self.labels))
        self.assertEqual(len(rows), 53 * len(VARIANTS))
        ethereum = next(r for r in rows if r["dataset_id"] == "blockchain_analytics_ethereum_mainnet_us" and r["variant"] == "CORE")
        sui = next(r for r in rows if r["dataset_id"] == "crypto_sui_mainnet_us" and r["variant"] == "CORE")
        self.assertEqual(ethereum["selection_reason"], "ALIAS")
        self.assertIn("sui_token_objects", sui["excluded_objects"])
        self.assertFalse(any(x["row_kind"] == "MEMBER" and x["variant"] == "DEDUP" and
                             x["dataset_id"] == ethereum["dataset_id"] for x in clusters(rows)))

    def test_all_eligible_chains_have_model_edges_and_declared_edges_stay_separate(self):
        models = list(model_rows(self.inputs, self.labels, self.sources))
        self.assertEqual(len(models), 30)
        self.assertTrue(all(m["nodes"] and m["edges"] for m in models))
        by_chain = {m["blockchain"]: m for m in models}
        self.assertTrue(any(e["class"] == "D" for e in by_chain["algorand"]["edges"]))
        self.assertIn("PRIVACY_TRANSACTION", by_chain["zcash"]["protocol_labels"])
        self.assertNotIn("base", by_chain)
