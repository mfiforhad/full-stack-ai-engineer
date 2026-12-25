import unittest
from decimal import Decimal
from main import build_numeric_review

class NumericReviewTests(unittest.TestCase):
    def test_integrates_money_rate_and_statistics(self):
        result=build_numeric_review(["10.00","20.00","30.00"],"0.10")
        self.assertEqual(result["total"],Decimal("60.00"))
        self.assertEqual(result["fee"],Decimal("6.00"))
        self.assertEqual(result["mean"],20)
        self.assertEqual(result["median"],20)

    def test_skewed_data_has_distinct_mean_and_median(self):
        result=build_numeric_review(["10","10","100"],"0")
        self.assertAlmostEqual(result["mean"],40)
        self.assertEqual(result["median"],10)

    def test_empty_data_rejected(self):
        with self.assertRaises(ValueError): build_numeric_review([],"0.1")

    def test_negative_data_rejected(self):
        with self.assertRaises(ValueError): build_numeric_review(["-1","2"],"0.1")

if __name__ == "__main__": unittest.main()
