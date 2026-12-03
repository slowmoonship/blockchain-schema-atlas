import copy
import csv
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/dex_modeling"))
from abi import decode_batch, decode_registration, key, signed
from fixtures import MAX_UINT, MIN_INT, P0, T0, T1, fixture, register, word
from model import compile_sql, duckdb_results


class DexModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = fixture()
        cls.outputs, cls.quality = duckdb_results(cls.source)
        cls.facts = {row["log_index"]: row for row in cls.outputs["swap_event_fact"]}

    def test_uint256_exact_from_v2_to_presentation(self):
        row = self.facts[5]
        self.assertEqual(row["amount0_in"], str(MAX_UINT))
        self.assertEqual(row["amount_in_display"], str(MAX_UINT))
        self.assertEqual(row["amount_out_display"], "0.000060")

    def test_v3_full_signed_domain_and_int24_extension(self):
        row = self.facts[10]
        self.assertEqual(row["delta0"], str(MIN_INT))
        self.assertEqual(row["amount0_out"], str(-MIN_INT))
        self.assertEqual(row["tick"], -8388608)
        self.assertEqual(row["direction"], "token1_to_token0")
        self.assertEqual(row["sqrt_price_x96"], str(2**160 - 1))
        self.assertEqual(row["liquidity"], str(2**128 - 1))
        with self.assertRaisesRegex(ValueError, "sign extension"):
            signed(0xFFFFFF, 24)

    def test_zero_and_complex_swaps_have_no_direction_amount(self):
        self.assertEqual(self.facts[11]["direction"], "complex")
        self.assertEqual(self.facts[11]["delta0"], "25")
        self.assertIsNone(self.facts[11]["amount_in_raw"])
        self.assertEqual(self.facts[12]["direction"], "zero")

    def test_missing_decimals_preserves_raw_amount_and_null_display(self):
        self.assertEqual(self.facts[9]["amount_out_raw"], "5")
        self.assertIsNone(self.facts[9]["amount_out_display"])

    def test_transaction_and_event_grain_and_quality(self):
        rows = self.outputs["swap_event_fact"]
        self.assertEqual(len(rows), 9)
        self.assertEqual(len({key(row) for row in rows}), 9)
        self.assertEqual(len({row["tx_hash"] for row in rows}), 4)
        self.assertEqual(
            self.quality,
            {
                "ignored_unknown_pool": 1,
                "ignored_non_swap": 0,
                "removed": 1,
                "duplicate": 1,
            },
        )

    def test_route_edges_include_repeated_tx_and_ambiguity(self):
        edges = self.outputs["route_edges"]
        self.assertEqual(
            [
                (row["from_log_index"], row["to_log_index"], row["evidence"])
                for row in edges
            ],
            [
                (5, 8, "direct_pool_link"),
                (8, 9, "direct_pool_link"),
                (20, 22, "ambiguous_direct_pool_link"),
                (20, 23, "ambiguous_direct_pool_link"),
            ],
        )

    def test_conflicting_duplicate_event_fails(self):
        source = copy.deepcopy(self.source)
        conflicting = copy.deepcopy(source["logs"][0])
        conflicting["data"] = "0x" + "".join(map(word, [1, 0, 0, 2]))
        source["logs"].append(conflicting)
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            decode_batch(source)

    def test_conflicting_canonical_forks_fail(self):
        source = copy.deepcopy(self.source)
        source["logs"][1]["blockHash"] = "0x" + word(99)
        with self.assertRaisesRegex(ValueError, "Conflicting block hashes"):
            decode_batch(source)

    def test_wrong_factory_and_topic_fail(self):
        factory = register("v2", P0, T0, T1, 0)
        factory["address"] = P0
        with self.assertRaisesRegex(ValueError, "factory"):
            decode_registration(factory)
        source = copy.deepcopy(self.source)
        source["logs"][0]["topics"].pop()
        with self.assertRaisesRegex(ValueError, "topic count"):
            decode_batch(source)

    def test_abi_address_padding_fails(self):
        source = copy.deepcopy(self.source)
        source["logs"][0]["topics"][1] = "0x" + word(2**160 + 1)
        with self.assertRaisesRegex(ValueError, "uint160"):
            decode_batch(source)

    def test_empty_swaps_and_metadata(self):
        blank = {"registrations": [], "logs": [], "tokens": [], "block_times": {}}
        results, _ = duckdb_results(blank)
        self.assertEqual(results, {"swap_event_fact": [], "route_edges": []})
        for name in results:
            sql, _ = compile_sql(blank, "bigquery", name)
            self.assertIn("SELECT * FROM " + name, sql)

    def test_same_height_registration_must_be_from_swap_fork(self):
        source = fixture()
        source["registrations"][0]["blockNumber"] = "0x2a"
        with self.assertRaisesRegex(ValueError, "Conflicting block hashes"):
            decode_batch(source)

    def test_registry_must_precede_swap(self):
        source = fixture()
        first = source["logs"][0]
        source["registrations"][0].update(
            blockNumber=first["blockNumber"],
            transactionHash="0x" + word(101),
            blockHash=first["blockHash"],
            logIndex="0x6",
        )
        with self.assertRaisesRegex(ValueError, "predates pool registration"):
            decode_batch(source)

    def test_malformed_event_payload_rejected(self):
        source = fixture()
        source["logs"][0]["data"] = "0x00"
        with self.assertRaisesRegex(ValueError, "128 bytes"):
            decode_batch(source)

    def test_route_boundary_subsets(self):
        from fixtures import P1, swap

        source = fixture()
        one, two, three = source["logs"][:3]
        cases = [
            ("single swap", [one], []),
            ("two hops", [one, two], ["direct_pool_link"]),
            ("three hops", [one, two, three], ["direct_pool_link"] * 2),
            (
                "independent swaps with different amounts",
                [one, swap("v3", P1, 8, 2, [59, -10])],
                [],
            ),
            (
                "independent swaps with identical amount outside the tx",
                [one, swap("v3", P1, 8, 3, [60, -10])],
                [],
            ),
            (
                "split amount",
                [one, swap("v3", P1, 8, 2, [30, -3]), swap("v3", P1, 9, 2, [30, -7])],
                [],
            ),
            (
                "merged amounts",
                [
                    swap("v2", P0, 5, 2, [45, 0, 0, 30], P1),
                    swap("v2", P0, 6, 2, [45, 0, 0, 30], P1),
                    two,
                ],
                [],
            ),
            (
                "ambiguous convergence",
                [one, swap("v2", P0, 6, 2, [45, 0, 0, 60], P1), two],
                ["ambiguous_direct_pool_link"] * 2,
            ),
        ]
        for name, logs, expected in cases:
            with self.subTest(name=name):
                results, _ = duckdb_results({**source, "logs": logs})
                self.assertEqual(
                    [r["evidence"] for r in results["route_edges"]], expected
                )


    def test_release_manifest_and_archived_replay(self):
        from verify import verify

        root = Path(__file__).resolve().parents[1]
        manifest = root / "catalog/dex_modeling/release_manifest.csv"
        with manifest.open() as file:
            rows = list(csv.DictReader(file))
        for row in rows:
            self.assertEqual(
                hashlib.sha256((root / row["path"]).read_bytes()).hexdigest(),
                row["sha256"],
                row["path"],
            )
        self.assertEqual(verify()["synthetic"]["facts"], 9)
