import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from main import (
    InvalidTransactionError, load_transactions, parse_transaction_line,
    safe_load_transactions,
)


class ExceptionLessonTests(unittest.TestCase):
    def test_parses_valid_line(self):
        self.assertEqual(
            parse_transaction_line("Food,450,A1"), ("Food", 450, "A1")
        )

    def test_rejects_wrong_shape_and_invalid_values(self):
        for line in ("Food,450", ",450,A1", "Food,nope,A1", "Food,-1,A1"):
            with self.subTest(line=line):
                with self.assertRaises(InvalidTransactionError):
                    parse_transaction_line(line)

    def test_preserves_original_cause(self):
        with self.assertRaises(InvalidTransactionError) as caught:
            parse_transaction_line("Food,not-number,A1")
        self.assertIsInstance(caught.exception.__cause__, ValueError)

    def test_bulk_loader_fails_fast_by_default(self):
        with self.assertRaises(InvalidTransactionError):
            load_transactions(["Food,450,A1", "bad"])

    def test_safe_loader_reports_line_numbers(self):
        accepted, rejected = safe_load_transactions(
            ["Food,450,A1", "bad", "Rent,900,A2"]
        )
        self.assertEqual(len(accepted), 2)
        self.assertEqual(rejected, [(2, "expected category,amount_cents,account_id")])


if __name__ == "__main__":
    unittest.main()
