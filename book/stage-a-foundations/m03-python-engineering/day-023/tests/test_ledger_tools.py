import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from ledger_tools import (
    add_transaction,
    descriptions_longer_than,
    positive_amounts,
    recent_transactions,
    remove_transaction,
    running_total,
    sign_summary,
)


class LedgerToolsTests(unittest.TestCase):
    def setUp(self):
        self.ledger = [("Coffee", 450), ("Rent", 95000), ("Adjustment", 0)]

    def test_add_returns_new_list(self):
        updated = add_transaction(self.ledger, ("Tea", 300))
        self.assertEqual(len(updated), 4)
        self.assertEqual(len(self.ledger), 3)
        self.assertIsNot(updated, self.ledger)

    def test_add_validates_record(self):
        with self.assertRaises(TypeError):
            add_transaction(self.ledger, ["Tea", 300])
        with self.assertRaises(ValueError):
            add_transaction(self.ledger, ("", 300))
        with self.assertRaises(TypeError):
            add_transaction(self.ledger, ("Tea", True))

    def test_remove_returns_new_list(self):
        updated = remove_transaction(self.ledger, 1)
        self.assertEqual(updated, [("Coffee", 450), ("Adjustment", 0)])
        self.assertEqual(len(self.ledger), 3)

    def test_remove_rejects_bad_index(self):
        with self.assertRaises(IndexError):
            remove_transaction(self.ledger, 99)
        with self.assertRaises(TypeError):
            remove_transaction(self.ledger, "1")

    def test_recent_slice_and_zero(self):
        self.assertEqual(recent_transactions(self.ledger, 2), self.ledger[-2:])
        self.assertEqual(recent_transactions(self.ledger, 0), [])

    def test_positive_amounts(self):
        self.assertEqual(positive_amounts(self.ledger), [450, 95000])

    def test_running_total(self):
        self.assertEqual(running_total(self.ledger), [450, 95450, 95450])

    def test_description_and_sign_summary(self):
        self.assertEqual(descriptions_longer_than(self.ledger, 4), ["Coffee", "Adjustment"])
        self.assertEqual(sign_summary(self.ledger), (2, 1))
        self.assertEqual(sign_summary([]), (0, 0))


if __name__ == "__main__":
    unittest.main()
