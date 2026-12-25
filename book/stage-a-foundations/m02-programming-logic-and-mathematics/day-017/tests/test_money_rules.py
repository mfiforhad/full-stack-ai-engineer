import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from money_rules import parse_money,round_money
from decimal import Decimal,ROUND_HALF_EVEN
class MoneyRulesTests(unittest.TestCase):
    def test_parse_money(self): self.assertEqual(parse_money("12.50","bdt"),(Decimal("12.50"),"BDT"))
    def test_round_half_even(self): self.assertEqual(round_money(Decimal("2.345"),ROUND_HALF_EVEN),Decimal("2.34")); self.assertEqual(round_money(Decimal("2.355"),ROUND_HALF_EVEN),Decimal("2.36"))
    def test_rejects_float(self):
        with self.assertRaises(TypeError): round_money(1.25,ROUND_HALF_EVEN)
    def test_rejects_invalid_currency(self):
        with self.assertRaises(ValueError): parse_money("1.00","US")
if __name__=="__main__": unittest.main()
