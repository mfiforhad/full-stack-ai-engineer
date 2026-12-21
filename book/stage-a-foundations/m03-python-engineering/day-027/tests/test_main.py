import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SOLUTION = Path(__file__).resolve().parents[1] / "solution"
sys.path.insert(0, str(SOLUTION))

from ledger import add_transaction, total_for_account
from reporting import format_report


class ModuleLessonTests(unittest.TestCase):
    def test_imports_expose_public_functions(self):
        self.assertTrue(callable(add_transaction))
        self.assertTrue(callable(format_report))

    def test_add_transaction_returns_new_list(self):
        rows = [("Food", 450, "A1")]
        updated = add_transaction(rows, ("Food", 300, "A1"))
        self.assertEqual(len(updated), 2)
        self.assertEqual(len(rows), 1)

    def test_account_total(self):
        rows = [("Food", 450, "A1"), ("Rent", 900, "A2"), ("Food", 50, "A1")]
        self.assertEqual(total_for_account(rows, "A1"), 500)
        self.assertEqual(total_for_account(rows, "missing"), 0)

    def test_report_is_stable(self):
        rows = [("Rent", 900, "A2"), ("Food", 450, "A1")]
        self.assertEqual(
            format_report(rows),
            "Food: 450 cents\nRent: 900 cents\nTotal: 1350 cents",
        )


if __name__ == "__main__":
    unittest.main()
