"""Unit tests for the zero-dependency 2026 Form 1099-K threshold & fee drag CLI."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import unittest

KIT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT_ROOT / "scripts"))

from quick_1099k_threshold_check import check_1099k_status, summarize_csv_file  # noqa: E402


class TestQuick1099KChecker(unittest.TestCase):
    def test_federal_threshold_requires_both_gross_and_tx_count(self) -> None:
        self.assertFalse(check_1099k_status(25000.0, 200, state="CA")["federal_triggered"])
        self.assertFalse(check_1099k_status(20000.0, 250, state="CA")["federal_triggered"])
        hit = check_1099k_status(20001.0, 201, state="CA")
        self.assertTrue(hit["federal_triggered"])
        self.assertTrue(hit["form_1099k_expected"])

    def test_state_lower_thresholds_matrix(self) -> None:
        for st in ("MA", "VT", "MD", "VA", "DC"):
            self.assertTrue(check_1099k_status(600.0, 1, state=st)["state_triggered"])
            self.assertFalse(check_1099k_status(599.99, 10, state=st)["state_triggered"])

        self.assertFalse(check_1099k_status(1500.0, 3, state="IL")["state_triggered"])
        self.assertTrue(check_1099k_status(1000.01, 4, state="IL")["state_triggered"])
        self.assertTrue(check_1099k_status(1000.0, 1, state="NJ")["state_triggered"])
        self.assertTrue(check_1099k_status(1200.0, 1, state="MO")["state_triggered"])
        self.assertTrue(check_1099k_status(2500.0, 1, state="AR")["state_triggered"])

    def test_sample_stripe_and_shopify_csvs_and_cli_json(self) -> None:
        stripe_csv = KIT_ROOT / "samples" / "sample_stripe_balance_transactions_2026.csv"
        s_sum = summarize_csv_file(stripe_csv)
        self.assertEqual(s_sum["duplicates_removed"], 1)
        self.assertEqual(s_sum["gross_usd"], 655.0)
        self.assertEqual(s_sum["tx_count"], 3)
        self.assertEqual(s_sum["fees_usd"], 54.90)

        shopify_csv = KIT_ROOT / "samples" / "sample_shopify_payout_transactions_2026.csv"
        sh_sum = summarize_csv_file(shopify_csv)
        self.assertEqual(sh_sum["gross_usd"], 650.0)
        self.assertEqual(sh_sum["tx_count"], 3)
        self.assertEqual(sh_sum["fees_usd"], 38.27)

        proc = subprocess.run(
            [
                sys.executable,
                str(KIT_ROOT / "scripts" / "quick_1099k_threshold_check.py"),
                "--csv",
                str(stripe_csv),
                "--state",
                "MA",
                "--json",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(proc.stdout)
        self.assertTrue(payload["state_triggered"])
        self.assertTrue(payload["form_1099k_expected"])
        self.assertFalse(payload["federal_triggered"])
        self.assertGreater(payload["excess_fee_drag_usd"], 30.0)

    def test_invalid_inputs_rejected(self) -> None:
        with self.assertRaises(ValueError):
            check_1099k_status(float("inf"), 10)
        with self.assertRaises(ValueError):
            check_1099k_status(-10.0, 10)
        with self.assertRaises(ValueError):
            check_1099k_status(1000.0, 10, state="XX")


if __name__ == "__main__":
    unittest.main()
