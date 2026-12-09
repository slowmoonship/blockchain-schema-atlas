import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/token_movements"))

from amounts import UINT256_MAX, dec_add, display_amount, exact_sum, int64_sum, transfer_fee
from cases import GAP, bundle
from decode import TOKEN_2022, TOKEN_PROGRAM, decode_bundle
from products import account_flow, fungible_transfers, mint_burn, nft_movements
from sql_runner import sql_rows


class TokenMovements(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = bundle()
        cls.python = decode_bundle(cls.source)
        cls.sql = sql_rows()
        cls.by_id = {}
        for row in cls.python:
            cls.by_id.setdefault(row["case_id"], []).append(row)

    def one(self, case_id):
        rows = self.by_id[case_id]
        self.assertEqual(len(rows), 1, case_id)
        return rows[0]

    def test_sql_decoder_matches_python_decoder_on_every_field(self):
        self.assertEqual(self.sql, self.python)

    def test_erc20_values_are_hand_calculated(self):
        row = self.one("erc20-transfer")
        self.assertEqual(row["amount_raw"], "1500000")
        self.assertEqual(row["amount_display"], "1.5")
        self.assertEqual(row["movement_type"], "TRANSFER")
        self.assertEqual(row["asset_standard"], "ERC20")
        self.assertIsNone(row["token_id"])
        minted = self.one("erc20-mint")
        self.assertEqual(minted["movement_type"], "MINT_CANDIDATE")
        self.assertEqual(minted["amount_display"], "0.000000000000001")
        burned = self.one("erc20-burn")
        self.assertEqual(burned["movement_type"], "BURN_CANDIDATE")
        self.assertEqual(burned["amount_display"], "0.000000000000000005")
        self.assertEqual(self.one("erc20-zero")["movement_type"], "ZERO_AMOUNT")
        self.assertEqual(self.one("erc20-zero")["amount_raw"], "0")
        self.assertEqual(self.one("erc20-self")["movement_type"], "SELF_TRANSFER")
        self.assertIsNone(self.one("erc20-missing-decimals")["amount_display"])
        self.assertEqual(self.one("erc20-missing-decimals")["amount_raw"], "5")

    def test_exact_integers_do_not_use_engine_limits(self):
        self.assertEqual(self.one("erc20-uint256")["amount_raw"], str(UINT256_MAX))
        wide = self.one("erc20-78digit")["amount_raw"]
        self.assertEqual(len(wide), 78)
        self.assertEqual(wide, str(10**77))
        self.assertEqual(display_amount("1", 18), "0.000000000000000001")
        self.assertEqual(int64_sum([str(2**63 - 1), "1"]), (None, "EXCEEDS_INT64"))
        self.assertEqual(exact_sum([str(UINT256_MAX), "1"])[0], str(UINT256_MAX + 1))
        self.assertEqual(dec_add(str(UINT256_MAX), str(UINT256_MAX)), str(UINT256_MAX * 2))
        self.assertEqual(self.one("spl-u64-max")["amount_raw"], str(2**64 - 1))

    def test_nft_token_id_is_not_an_amount(self):
        row = self.one("erc721-transfer")
        self.assertEqual(row["token_id"], "42")
        self.assertEqual(row["amount_raw"], "1")
        self.assertNotEqual(row["token_id"], row["amount_raw"])
        self.assertEqual(row["amount_unit"], "nft_unit")
        ambiguous = self.one("ambiguous-erc20-layout")
        self.assertEqual(ambiguous["asset_standard"], "AMBIGUOUS")
        self.assertEqual(ambiguous["candidate_standard"], "ERC20")
        other = self.one("ambiguous-erc721-layout")
        self.assertEqual(other["asset_standard"], "AMBIGUOUS")
        self.assertEqual(other["token_id"], "42")
        self.assertEqual(other["amount_raw"], "1")
        self.assertEqual(self.one("erc721-layout-only")["verification_status"], "LAYOUT_ONLY")

    def test_erc1155_batch_stays_one_transaction(self):
        rows = self.by_id["erc1155-batch"]
        self.assertEqual([(row["token_id"], row["amount_raw"], row["batch_item_index"]) for row in rows],
                         [("1", "5", 0), ("2", "9", 1)])
        self.assertEqual(len({row["transaction_id"] for row in rows}), 1)
        duplicated = self.by_id["erc1155-duplicate-id"]
        self.assertEqual(len(duplicated), 2)
        self.assertTrue(all(row["diagnostic"] == "DUPLICATE_TOKEN_ID_IN_BATCH" for row in duplicated))
        self.assertEqual(self.one("erc1155-empty")["verification_status"], "EMPTY_BATCH")
        self.assertEqual(self.one("erc1155-mismatch")["verification_status"], "INVALID_ABI")
        self.assertEqual(self.one("erc1155-single")["token_id"], "7")
        self.assertEqual(self.one("erc1155-single")["amount_raw"], "3")

    def test_failures_are_retained_and_excluded_from_completed_products(self):
        self.assertEqual(len(self.by_id["erc20-duplicate"]), 2)
        self.assertTrue(all(row["verification_status"] == "DUPLICATE_EVENT" for row in self.by_id["erc20-duplicate"]))
        self.assertEqual(self.one("erc20-reverted")["verification_status"], "NOT_EXECUTED")
        self.assertEqual(self.one("erc20-removed")["execution_status"], "removed")
        self.assertEqual(self.one("erc20-truncated")["verification_status"], "INVALID_ABI")
        self.assertEqual(self.one("unknown-topic")["verification_status"], "UNKNOWN_STANDARD")
        fungible = {row["case_id"] for row in fungible_transfers(self.python)}
        self.assertIn("erc20-zero", fungible)
        self.assertIn("erc20-mint", fungible)
        self.assertNotIn("erc20-reverted", fungible)
        self.assertNotIn("erc20-duplicate", fungible)
        self.assertNotIn("ambiguous-erc20-layout", fungible)
        self.assertNotIn("spl-failed", fungible)
        self.assertNotIn("token2022-confidential", fungible)
        self.assertNotIn("token2022-unverified", fungible)
        self.assertIn("token2022-fee", fungible)
        nft = {row["case_id"] for row in nft_movements(self.python)}
        self.assertEqual(nft, {"erc721-transfer", "erc721-layout-only", "erc1155-single", "erc1155-batch", "erc1155-duplicate-id"})
        self.assertIn("erc20-burn", {row["case_id"] for row in mint_burn(self.python)})
        self.assertIn("spl-mint", {row["case_id"] for row in mint_burn(self.python)})
        self.assertNotIn("erc20-reverted", {row["case_id"] for row in mint_burn(self.python)})

    def test_solana_accounts_and_token2022_fee(self):
        row = self.one("spl-transfer")
        self.assertNotEqual(row["source_account"], row["source_owner"])
        self.assertNotEqual(row["authority"], row["source_owner"])
        self.assertIsNone(row["asset_id"])
        checked = self.one("spl-transfer-checked")
        self.assertNotEqual(checked["asset_id"], checked["source_account"])
        self.assertEqual(checked["amount_display"], "0.00000025")
        self.assertEqual(self.one("spl-inner")["inner_instruction_index"], 0)
        self.assertEqual(self.one("spl-versioned")["source_account"], row["source_account"])
        self.assertEqual(self.one("spl-failed")["verification_status"], "NOT_EXECUTED")
        self.assertEqual(self.one("spl-close")["movement_type"], "ACCOUNT_CLOSE")
        self.assertIsNone(self.one("spl-close")["amount_raw"])
        self.assertEqual(self.one("spl-unresolved")["verification_status"], "UNRESOLVED_ADDRESS")
        self.assertEqual(self.one("unknown-program")["verification_status"], "UNKNOWN_PROGRAM")
        fee = self.one("token2022-fee")
        self.assertEqual(transfer_fee(10_000, 100, 1_000_000), 100)
        self.assertEqual((fee["origin_amount_raw"], fee["fee_raw"], fee["recipient_amount_raw"]), ("10000", "100", "9900"))
        ceiling = self.one("token2022-fee-ceil")
        self.assertEqual((ceiling["fee_raw"], ceiling["recipient_amount_raw"]), ("1", "0"))
        self.assertEqual(self.one("token2022-confidential")["verification_status"], "UNSUPPORTED_CONFIDENTIAL_TRANSFER")
        self.assertIsNone(self.one("token2022-confidential")["amount_raw"])
        self.assertEqual(self.one("token2022-hook")["verification_status"], "UNSUPPORTED_TRANSFER_HOOK")
        self.assertEqual(self.one("token2022-unverified")["verification_status"], "TOKEN2022_EXTENSIONS_UNVERIFIED")
        self.assertIsNone(self.one("token2022-unverified")["recipient_amount_raw"])
        self.assertEqual(row["program_id"], TOKEN_PROGRAM)
        self.assertEqual(fee["program_id"], TOKEN_2022)

    def test_balance_gap_is_not_described_as_a_complete_holding_change(self):
        flows = account_flow(self.python, self.source["balances"])
        gap = next(row for row in flows if row["account"] == GAP)
        self.assertEqual(gap["outflow_raw"], "10")
        self.assertEqual(gap["net_raw"], "-10")
        self.assertEqual(gap["balance_delta_raw"], "-50")
        self.assertEqual(gap["unexplained_raw"], "-40")
        self.assertEqual(gap["balance_status"], "BALANCE_OBSERVED")
        untouched = next(row for row in flows if row["account"] != GAP and row["balance_status"] == "NO_BALANCE_OBSERVATION")
        self.assertIsNone(untouched["unexplained_raw"])

    def test_boundaries_are_not_decoded_as_token_movements(self):
        self.assertEqual(
            {row["disposition"] for row in self.source["boundaries"]},
            {"DEFERRED_TO_V0_3_NATIVE_MOVEMENT", "UNSUPPORTED_MECHANISM"},
        )
        self.assertFalse(any(row["case_id"] == "native-eth" for row in self.python))


if __name__ == "__main__":
    unittest.main()
