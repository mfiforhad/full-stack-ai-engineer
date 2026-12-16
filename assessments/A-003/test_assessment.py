import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import add_row, copy_rows, explain_copy, normalize, receipt, statement


class A003Tests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            ("Food", 450, "A1"),
            ("Rent", 95000, "A2"),
            ("Food", 300, "A1"),
        ]

    def test_normalize(self):
        self.assertEqual(normalize((" Food ", 450, " A1 ")), ("Food", 450, "A1"))

    def test_invalid_rows(self):
        with self.assertRaises(TypeError):
            normalize(["Food", 1, "A1"])
        with self.assertRaises(TypeError):
            normalize(("Food", True, "A1"))
        with self.assertRaises(ValueError):
            normalize(("Food", -1, "A1"))
        with self.assertRaises(ValueError):
            normalize(("", 1, "A1"))
        with self.assertRaises(ValueError):
            normalize(("Food", 1, ""))

    def test_add_does_not_mutate(self):
        updated = add_row(self.rows, ("Travel", 1200, "A3"))
        self.assertEqual(len(updated), 4)
        self.assertEqual(len(self.rows), 3)

    def test_receipt(self):
        self.assertEqual(receipt(("Café", 1250, "A1")), "USD 12.50 - Café (A1)")

    def test_statement(self):
        expected = "\n".join(
            [
                "P-001 Statement",
                "Food: USD 7.50",
                "Rent: USD 950.00",
                "Total: USD 957.50",
                "Accounts: A1, A2",
            ]
        )
        self.assertEqual(statement(self.rows), expected)

    def test_empty_and_zero(self):
        self.assertEqual(statement([]), "P-001 Statement\nTotal: USD 0.00\nAccounts: ")
        self.assertEqual(receipt(("Zero", 0, "A1")), "USD 0.00 - Zero (A1)")

    def test_copy_is_independent(self):
        copied = copy_rows(self.rows)
        copied.append(("Travel", 1200, "A3"))
        self.assertEqual(len(self.rows), 3)

    def test_explain_copy(self):
        explanation = explain_copy()
        self.assertIn("rows", explanation)
        self.assertIn("list(rows)", explanation)


if __name__ == "__main__":
    unittest.main()
