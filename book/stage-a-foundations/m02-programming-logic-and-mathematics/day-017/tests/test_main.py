import unittest
from decimal import Decimal
from main import Money, make_money, add_money

class MoneyTests(unittest.TestCase):
    def test_parse_text_exactly(self):
        self.assertEqual(make_money("0.10","usd"),Money(Decimal("0.10"),"USD"))

    def test_half_even_rounding(self):
        self.assertEqual(make_money("1.005","USD").amount,Decimal("1.00"))
        self.assertEqual(make_money("1.015","USD").amount,Decimal("1.02"))

    def test_add_same_currency(self):
        self.assertEqual(add_money(make_money("1.20","USD"),make_money("2.30","USD")).amount,Decimal("3.50"))

    def test_rejects_float(self):
        with self.assertRaises(TypeError): make_money(1.25,"USD")

    def test_rejects_currency_mismatch(self):
        with self.assertRaises(ValueError): add_money(make_money("1","USD"),make_money("1","EUR"))

if __name__ == "__main__": unittest.main()
