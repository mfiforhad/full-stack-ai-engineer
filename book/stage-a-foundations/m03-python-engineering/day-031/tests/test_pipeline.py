import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from pipeline import (
    InvalidTransactionError,
    category_totals,
    parse_row,
    read_transactions,
)


class PipelineTests(unittest.TestCase):
    def test_parse_valid_row_and_unicode(self):
        self.assertEqual(parse_row(["খাবার", "125", "A1"], 1), ("খাবার", 125, "A1"))

    def test_rejects_bad_shape(self):
        with self.assertRaisesRegex(InvalidTransactionError, "line 3"):
            parse_row(["Food", "20"], 3)

    def test_rejects_non_integer_and_negative(self):
        with self.assertRaises(InvalidTransactionError):
            parse_row(["Food", "twenty", "A1"], 1)
        with self.assertRaises(InvalidTransactionError):
            parse_row(["Food", "-1", "A1"], 1)

    def test_reads_and_totals(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "transactions.csv"
            path.write_text("Food,100,A1\nFood,50,A1\nRent,500,A2\n", encoding="utf-8")
            self.assertEqual(category_totals(read_transactions(path)), {"Food": 150, "Rent": 500})

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "empty.csv"
            path.write_text("", encoding="utf-8")
            self.assertEqual(category_totals(read_transactions(path)), {})

    def test_missing_file_is_not_hidden(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "missing.csv"
            with self.assertRaises(FileNotFoundError):
                list(read_transactions(path))


if __name__ == "__main__":
    unittest.main()
