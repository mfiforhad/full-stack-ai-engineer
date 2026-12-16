import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import (
    account_total,
    has_duplicate_account,
    sorted_totals,
    totals_by_category,
    unique_accounts,
)


class Lab024Tests(unittest.TestCase):
    def setUp(self):
        self.records = [
            ("Food", 450, "A1"),
            ("Rent", 95000, "A2"),
            ("Food", 300, "A1"),
            ("Travel", 1200, "A3"),
        ]

    def test_totals(self):
        self.assertEqual(
            totals_by_category(self.records),
            {"Food": 750, "Rent": 95000, "Travel": 1200},
        )

    def test_unique_accounts(self):
        self.assertEqual(unique_accounts(self.records), {"A1", "A2", "A3"})

    def test_account_total(self):
        self.assertEqual(account_total(self.records, "A1"), 750)
        self.assertEqual(account_total(self.records, "A9"), 0)

    def test_duplicate_detection(self):
        self.assertTrue(has_duplicate_account(self.records))
        self.assertFalse(has_duplicate_account([("Food", 100, "A1")]))

    def test_sorted_totals(self):
        self.assertEqual(
            sorted_totals(self.records),
            [("Food", 750), ("Rent", 95000), ("Travel", 1200)],
        )


if __name__ == "__main__":
    unittest.main()
