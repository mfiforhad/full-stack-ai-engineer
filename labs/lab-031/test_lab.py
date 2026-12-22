import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import (
    InvalidTransactionError,
    category_totals,
    parse_row,
    read_transactions,
)


class Lab031Tests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_row(["Food", "20", "A1"], 1), ("Food", 20, "A1"))

    def test_invalid_rows(self):
        for row in (["Food", "x", "A1"], ["Food", "-1", "A1"], ["Food", "1"]):
            with self.subTest(row=row):
                with self.assertRaises(InvalidTransactionError):
                    parse_row(row, 4)

    def test_pipeline(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "rows.csv"
            path.write_text("Food,20,A1\nখাবার,30,A1\n", encoding="utf-8")
            self.assertEqual(
                category_totals(read_transactions(path)),
                {"Food": 20, "খাবার": 30},
            )

    def test_empty_and_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            empty = Path(folder) / "empty.csv"
            empty.write_text("", encoding="utf-8")
            self.assertEqual(category_totals(read_transactions(empty)), {})
            with self.assertRaises(FileNotFoundError):
                list(read_transactions(Path(folder) / "missing.csv"))


if __name__ == "__main__":
    unittest.main()
