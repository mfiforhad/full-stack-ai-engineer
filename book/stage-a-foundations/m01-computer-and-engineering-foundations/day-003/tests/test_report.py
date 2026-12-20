import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "solution" / "report.sh"

class ShellReportTests(unittest.TestCase):
    def test_filters_and_sorts_paid_rows(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); csv = root / "transactions.csv"
            csv.write_text("id,amount,status\na,25,paid\nb,10,pending\nc,5,paid\n", encoding="utf-8")
            result = subprocess.run(["bash", str(SCRIPT), str(csv)], cwd=root, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((root / "report.csv").read_text(encoding="utf-8"), "id,amount,status\nc,5,paid\na,25,paid\n")
            self.assertIn("2 paid row(s)", result.stdout)

    def test_no_paid_rows_keeps_header(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); csv = root / "transactions.csv"
            csv.write_text("id,amount,status\na,25,pending\n", encoding="utf-8")
            result = subprocess.run(["bash", str(SCRIPT), str(csv)], cwd=root, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((root / "report.csv").read_text(encoding="utf-8"), "id,amount,status\n")

    def test_bad_header_and_missing_input_fail(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); csv = root / "bad.csv"
            csv.write_text("id,value,state\na,1,paid\n", encoding="utf-8")
            bad = subprocess.run(["bash", str(SCRIPT), str(csv)], cwd=root, text=True, capture_output=True)
            missing = subprocess.run(["bash", str(SCRIPT), str(root / "missing.csv")], cwd=root, text=True, capture_output=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertNotEqual(missing.returncode, 0)

if __name__ == "__main__":
    unittest.main()
