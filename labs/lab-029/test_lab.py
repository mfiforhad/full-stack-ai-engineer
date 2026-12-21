import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import *

class Lab029Tests(unittest.TestCase):
    def test_round_trip_utf8(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "report.txt"
            write_report(path, ["Food", "Café"])
            self.assertEqual(read_transactions(path), ["Food", "Café"])
            self.assertEqual(count_lines(path), 2)

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "empty.txt"
            path.write_text("", encoding="utf-8")
            self.assertEqual(read_transactions(path), [])
            self.assertEqual(count_lines(path), 0)

    def test_missing_file_is_not_hidden(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(FileNotFoundError):
                read_transactions(Path(folder) / "missing.txt")

if __name__ == "__main__":
    unittest.main()
