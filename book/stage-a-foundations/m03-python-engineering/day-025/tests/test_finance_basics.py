import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from finance_basics import (
    add_record,
    copy_ledger,
    format_record,
    render_report,
    report_for_account,
    summarize,
    validate_record,
)


class FinanceBasicsTests(unittest.TestCase):
    def setUp(self):
        self.ledger = [
            ("Food", 450, "A1"),
            ("Rent", 95000, "A2"),
            ("Food", 300, "A1"),
        ]

    def test_validate_normalizes_whitespace(self):
        self.assertEqual(validate_record((" Food ", 450, " A1 ")), ("Food", 450, "A1"))

    def test_validate_rejects_invalid_records(self):
        with self.assertRaises(TypeError):
            validate_record(("Food", True, "A1"))
        with self.assertRaises(ValueError):
            validate_record(("Food", -1, "A1"))
        with self.assertRaises(ValueError):
            validate_record(("", 1, "A1"))
        with self.assertRaises(TypeError):
            validate_record(["Food", 1, "A1"])

    def test_add_returns_new_ledger(self):
        updated = add_record(self.ledger, ("Travel", 1200, "A3"))
        self.assertEqual(len(updated), 4)
        self.assertEqual(len(self.ledger), 3)
        self.assertIsNot(updated, self.ledger)

    def test_format_record_is_readable_and_unicode_safe(self):
        self.assertEqual(format_record(("Café", 450, "A1")), "USD 4.50 - Café (A1)")

    def test_summarize(self):
        total, totals, accounts = summarize(self.ledger)
        self.assertEqual(total, 95750)
        self.assertEqual(totals, {"Food": 750, "Rent": 95000})
        self.assertEqual(accounts, {"A1", "A2"})

    def test_render_report_is_deterministic(self):
        expected = "\n".join(
            [
                "P-001 Finance Report",
                "Food: USD 7.50",
                "Rent: USD 950.00",
                "Total: USD 957.50",
                "Accounts: A1, A2",
            ]
        )
        self.assertEqual(render_report(self.ledger), expected)

    def test_copy_is_independent(self):
        copied = copy_ledger(self.ledger)
        copied.append(("Invalid", 1, "A1"))
        self.assertEqual(len(copied), 4)
        self.assertEqual(len(self.ledger), 3)

    def test_empty_ledger_and_account_report(self):
        self.assertIn("Total: USD 0.00", render_report([]))
        self.assertEqual(report_for_account(self.ledger, "A1"), "A1: USD 7.50 (2 records)")
        self.assertEqual(report_for_account(self.ledger, "A9"), "A9: USD 0.00 (0 records)")


if __name__ == "__main__":
    unittest.main()
