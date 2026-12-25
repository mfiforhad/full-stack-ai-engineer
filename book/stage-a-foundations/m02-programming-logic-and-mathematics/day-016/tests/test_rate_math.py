import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from rate_math import apply_rate,percent_of
from decimal import Decimal
class RateMathTests(unittest.TestCase):
    def test_percent_of(self): self.assertEqual(percent_of("2000","10"),Decimal("200.00"))
    def test_rate(self): self.assertEqual(apply_rate("2000","0.10"),Decimal("200.00"))
    def test_repeating_fraction_rounds(self): self.assertEqual(percent_of("1","33.333"),Decimal("0.33"))
    def test_float_inputs_rejected(self):
        with self.assertRaises(TypeError): percent_of(10.0, "10")
        with self.assertRaises(TypeError): apply_rate("10", 0.1)
    def test_zero_and_full_rate(self): self.assertEqual(percent_of("100","0"),Decimal("0.00")); self.assertEqual(percent_of("100","100"),Decimal("100.00"))
if __name__=="__main__": unittest.main()
