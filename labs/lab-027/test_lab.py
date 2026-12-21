import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import add_transaction, total_for_account, format_report

class Lab027Tests(unittest.TestCase):
    def test_add_is_non_mutating(self):
        rows = [("Food", 100, "A1")]
        result = add_transaction(rows, ("Rent", 200, "A2"))
        self.assertEqual(len(rows), 1)
        self.assertEqual(len(result), 2)

    def test_validation(self):
        with self.assertRaises(ValueError):
            add_transaction([], ("Food", -1, "A1"))

    def test_account_total(self):
        rows = [("Food", 100, "A1"), ("Rent", 500, "A2")]
        self.assertEqual(total_for_account(rows, "A1"), 100)

    def test_report_is_deterministic(self):
        rows = [("Rent", 500, "A2"), ("Food", 100, "A1")]
        self.assertEqual(format_report(rows),
                         "Food: 100 cents\nRent: 500 cents\nTotal: 600 cents")

if __name__ == "__main__":
    unittest.main()
