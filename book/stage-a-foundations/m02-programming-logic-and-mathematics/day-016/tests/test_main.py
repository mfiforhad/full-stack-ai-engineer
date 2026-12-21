import unittest
from decimal import Decimal, ROUND_HALF_UP
from main import apply_rate, percent_of

class RateTests(unittest.TestCase):
    def test_fee_rate(self):
        self.assertEqual(apply_rate("20.00","0.075"),Decimal("21.50"))

    def test_percent_of(self):
        self.assertEqual(percent_of("1500","10"),Decimal("150.00"))

    def test_rounding_policy_is_explicit(self):
        self.assertEqual(percent_of("1","0.5",ROUND_HALF_UP),Decimal("0.01"))

    def test_float_is_rejected(self):
        with self.assertRaises(TypeError): percent_of(10.0,"5")

    def test_negative_input_is_rejected(self):
        with self.assertRaises(ValueError): apply_rate("-1","0.1")

if __name__ == "__main__": unittest.main()
