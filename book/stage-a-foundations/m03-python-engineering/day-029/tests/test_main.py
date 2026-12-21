import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from main import count_open_handles, read_transactions, write_report


class ContextManagerLessonTests(unittest.TestCase):
    def test_read_and_write_utf8_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "ledger.csv"
            write_report(path, ["Food,450,A1", "Café,300,A2"])
            self.assertEqual(
                read_transactions(path), ["Food,450,A1", "Café,300,A2"]
            )

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "empty.txt"
            path.write_text("", encoding="utf-8")
            self.assertEqual(read_transactions(path), [])

    def test_count_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "rows.txt"
            write_report(path, ["one", "two", "three"])
            self.assertEqual(count_open_handles(path), 3)

    def test_missing_file_propagates_error(self):
        with tempfile.TemporaryDirectory() as folder:
            missing = Path(folder) / "missing.txt"
            with self.assertRaises(FileNotFoundError):
                read_transactions(missing)


if __name__ == "__main__":
    unittest.main()
