import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from execution_model import diagnose_input, execution_stages


class ExecutionModelTests(unittest.TestCase):
    def test_stages_are_ordered_and_complete(self):
        stages = execution_stages()
        self.assertEqual(len(stages), 6)
        self.assertIn("source file", stages[0])
        self.assertIn("CPU", stages[4])

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(diagnose_input(Path(folder) / "missing.csv"), "missing")

    def test_empty_and_ready_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            path.write_text("", encoding="utf-8")
            self.assertEqual(diagnose_input(path), "empty")
            path.write_text("amount\n10\n", encoding="utf-8")
            self.assertEqual(diagnose_input(path), "ready")

    def test_size_limit_is_explicit(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "large.csv"
            path.write_text("12345", encoding="utf-8")
            self.assertEqual(diagnose_input(path, max_bytes=4), "too_large")


if __name__ == "__main__":
    unittest.main()
