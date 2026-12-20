import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "solution" / "report.sh"

class ShellReportTests(unittest.TestCase):
    def test_pipeline_filters_sorts_and_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); log = root / "app.log"
            log.write_text("INFO ready\nERROR zeta\nERROR alpha\n", encoding="utf-8")
            result = subprocess.run(["bash", str(SCRIPT), str(log)], cwd=root, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((root / "errors.txt").read_text(encoding="utf-8"), "ERROR alpha\nERROR zeta\n")
            self.assertIn("2 error line(s)", result.stdout)
    def test_no_matching_lines_creates_empty_report(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder); log = root / "app.log"
            log.write_text("INFO ready\\n", encoding="utf-8")
            result = subprocess.run(["bash", str(SCRIPT), str(log)], cwd=root, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((root / "errors.txt").read_text(encoding="utf-8"), "")

    def test_missing_input_returns_nonzero(self):
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run(["bash", str(SCRIPT), str(Path(folder) / "missing")], cwd=folder, text=True, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("not found", result.stderr)
if __name__ == "__main__": unittest.main()
