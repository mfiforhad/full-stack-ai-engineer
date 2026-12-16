import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import account_report, add, copy_rows, receipt, report, validate


class Lab025Tests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            ("Food", 450, "A1"),
            ("Rent", 95000, "A2"),
            ("Food", 300, "A1"),
        ]

    def test_validate_and_add(self):
        self.assertEqual(validate((" Food ", 450, " A1 ")), ("Food", 450, "A1"))
        updated = add(self.rows, ("Travel", 1200, "A3"))
        self.assertEqual(len(updated), 4)
        self.assertEqual(len(self.rows), 3)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            validate(("Food", -1, "A1"))
        with self.assertRaises(TypeError):
            validate(("Food", True, "A1"))

    def test_receipt(self):
        self.assertEqual(receipt(("Café", 450, "A1")), "USD 4.50 - Café (A1)")

    def test_report(self):
        expected = "\n".join(
            [
                "P-001 Finance Report",
                "Food: USD 7.50",
                "Rent: USD 950.00",
                "Total: USD 957.50",
                "Accounts: A1, A2",
            ]
        )
        self.assertEqual(report(self.rows), expected)

    def test_copy_is_independent(self):
        copied = copy_rows(self.rows)
        copied.append(("Travel", 1200, "A3"))
        self.assertEqual(len(self.rows), 3)

    def test_account_report(self):
        self.assertEqual(account_report(self.rows, "A1"), "A1: USD 7.50 (2 records)")
        self.assertEqual(account_report(self.rows, "A9"), "A9: USD 0.00 (0 records)")


if __name__ == "__main__":
    unittest.main()
