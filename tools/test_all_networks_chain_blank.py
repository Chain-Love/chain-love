import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from validate_csv import rule_all_networks_chain_blank


class TestAllNetworksChainBlank(unittest.TestCase):
    def test_blank_and_whitespace_chain_cells_pass(self):
        path = Path("listings/all-networks/apis.csv")
        rows = [
            {"slug": "alpha", "chain": ""},
            {"slug": "beta", "chain": "   "},
            {"slug": "gamma", "chain": "\t"},
        ]
        self.assertEqual(rule_all_networks_chain_blank(path, rows), [])

    def test_populated_chain_cells_fail_with_path_row_slug_and_value(self):
        path = Path("listings/all-networks/analytics.csv")
        rows = [
            {"slug": "ok-row", "chain": ""},
            {"slug": "sentry-aleno", "chain": "mainnet"},
            {"slug": "null-literal", "chain": "null"},
            {"slug": "padded", "chain": " testnet "},
        ]
        errors = rule_all_networks_chain_blank(path, rows)
        self.assertEqual(len(errors), 3)
        self.assertIn("listings/all-networks/analytics.csv", errors[0])
        self.assertIn("row 3", errors[0])
        self.assertIn("sentry-aleno", errors[0])
        self.assertIn("'mainnet'", errors[0])
        self.assertIn("row 4", errors[1])
        self.assertIn("'null'", errors[1])
        self.assertIn("row 5", errors[2])
        self.assertIn("'testnet'", errors[2])

    def test_all_networks_without_chain_header_passes(self):
        path = Path("listings/all-networks/wallets.csv")
        rows = [{"slug": "wallet-a", "name": "Wallet A"}]
        self.assertEqual(rule_all_networks_chain_blank(path, rows), [])

    def test_specific_networks_and_offers_are_not_checked(self):
        for rel in (
            "listings/specific-networks/ethereum/apis.csv",
            "references/offers/apis.csv",
        ):
            rows = [{"slug": "svc-a", "chain": "mainnet"}]
            self.assertEqual(rule_all_networks_chain_blank(Path(rel), rows), [])

    def test_script_rejects_populated_all_networks_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "listings" / "all-networks" / "apis.csv"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("slug,chain\nsentry-aleno,mainnet\n", encoding="utf-8")

            proc = subprocess.run(
                [sys.executable, str(TOOLS_DIR / "validate_csv.py")],
                cwd=root,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("listings/all-networks/apis.csv", proc.stdout)
            self.assertIn("row 2", proc.stdout)
            self.assertIn("sentry-aleno", proc.stdout)
            self.assertIn("mainnet", proc.stdout)


if __name__ == "__main__":
    unittest.main()
