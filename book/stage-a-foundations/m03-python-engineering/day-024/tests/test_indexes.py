import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from indexes import (
    account_ids,
    category_report,
    category_totals,
    has_account,
    index_by_category,
    require_category,
    safe_category,
    tuple_key_totals,
)


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.transactions = [
            ("Food", 450, "A1"),
            ("Rent", 95000, "A2"),
            ("Food", 300, "A1"),
            ("Travel", 1200, "A3"),
        ]

    def test_index_by_category(self):
        self.assertEqual(
            index_by_category(self.transactions),
            {"Food": [450, 300], "Rent": [95000], "Travel": [1200]},
        )

    def test_category_totals(self):
        self.assertEqual(
            category_totals(self.transactions),
            {"Food": 750, "Rent": 95000, "Travel": 1200},
        )

    def test_account_ids_are_unique(self):
        self.assertEqual(account_ids(self.transactions), {"A1", "A2", "A3"})
        self.assertTrue(has_account(self.transactions, "A2"))
        self.assertFalse(has_account(self.transactions, "A9"))

    def test_required_and_safe_lookup(self):
        totals = category_totals(self.transactions)
        self.assertEqual(require_category(totals, "Food"), 750)
        self.assertEqual(safe_category(totals, "Missing"), 0)
        with self.assertRaises(KeyError):
            require_category(totals, "Missing")

    def test_tuple_key_totals(self):
        self.assertEqual(
            tuple_key_totals(self.transactions),
            {("A1", "Food"): 750, ("A2", "Rent"): 95000, ("A3", "Travel"): 1200},
        )

    def test_report_is_sorted(self):
        totals = category_totals(self.transactions)
        self.assertEqual(
            category_report(totals),
            [("Food", 750), ("Rent", 95000), ("Travel", 1200)],
        )

    def test_empty_and_unhashable(self):
        self.assertEqual(category_totals([]), {})
        self.assertEqual(account_ids([]), set())
        with self.assertRaises(TypeError):
            {["A1", "Food"]: 1}


if __name__ == "__main__":
    unittest.main()
