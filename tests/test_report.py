import shutil
import tempfile
import unittest
from pathlib import Path
from report import DATA, report

class ReportingTests(unittest.TestCase):
    def test_published_output_matches_current_inputs(self):
        expected = Path(__file__).resolve().parents[1] / "sample-report.md"
        self.assertEqual(report().rstrip(), expected.read_text(encoding="utf-8").rstrip())

    def test_duplicate_ticket_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "data"
            shutil.copytree(DATA, copy)
            support = copy / "support.csv"
            data = support.read_text(encoding="utf-8")
            support.write_text(data + data.splitlines()[1] + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                report(copy)

    def test_negative_inventory_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "data"
            shutil.copytree(DATA, copy)
            buying = copy / "buying.csv"
            buying.write_text("sku,units_sold_30d,on_hand\nSKU-A,12,-1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Negative"):
                report(copy)
