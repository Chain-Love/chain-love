from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("validate_csv.py").resolve()


class GlobalListingChainTests(unittest.TestCase):
    def validate(self, all_networks_rows):
        with tempfile.TemporaryDirectory() as directory:
            listings = Path(directory) / "listings"
            shared = listings / "all-networks"
            network = listings / "specific-networks" / "example"
            shared.mkdir(parents=True)
            network.mkdir(parents=True)
            (shared / "apis.csv").write_text(all_networks_rows, encoding="utf-8")
            (network / "apis.csv").write_text("slug,chain\nlocal,mainnet\n", encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT)], cwd=directory, capture_output=True, text=True
            )

    def test_blank_templates_and_explicit_network_chains_are_valid(self):
        result = self.validate('slug,chain\nalpha,\nbeta,"  "\n')
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_nonempty_templates_are_rejected(self):
        result = self.validate("slug,chain\nalpha,mainnet\nbeta,null\n")
        output = result.stdout.replace("\\", "/")
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("listings/all-networks/apis.csv: row 2: slug 'alpha'", output)
        self.assertIn("listings/all-networks/apis.csv: row 3: slug 'beta'", output)
        self.assertIn("Use a specific-network listing to restrict the chain.", output)
