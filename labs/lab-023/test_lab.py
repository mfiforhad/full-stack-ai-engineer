import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import positive_total, recent, summary, without_first


class Lab023Tests(unittest.TestCase):
    def setUp(self):
        self.ledger = [("Coffee", 450), ("Rent", 95000), ("Refund", -500)]

    def test_recent(self):
        self.assertEqual(recent(self.ledger, 2), self.ledger[-2:])
        self.assertEqual(recent(self.ledger, 0), [])

    def test_positive_total(self):
        self.assertEqual(positive_total(self.ledger), 95450)

    def test_summary(self):
        self.assertEqual(summary(self.ledger), (3, 94950, 2))

    def test_without_first_does_not_mutate(self):
        self.assertEqual(without_first(self.ledger), self.ledger[1:])
        self.assertEqual(len(self.ledger), 3)

    def test_empty_ledger(self):
        self.assertEqual(summary([]), (0, 0, 0))
        self.assertEqual(without_first([]), [])


if __name__ == "__main__":
    unittest.main()
