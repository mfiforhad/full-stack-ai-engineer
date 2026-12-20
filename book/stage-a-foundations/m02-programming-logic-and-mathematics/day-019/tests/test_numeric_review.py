import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from numeric_review import review_amounts
from decimal import Decimal
class NumericReviewTests(unittest.TestCase):
    def test_review_matches_hand_check(self): self.assertEqual(review_amounts([Decimal("1.00"),Decimal("2.00"),Decimal("3.00")]),{"count":3,"total":Decimal("6.00"),"mean":Decimal("2.00")})
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): review_amounts([])
    def test_float_rejected(self):
        with self.assertRaises(TypeError): review_amounts([Decimal("1.00"),1.0])
if __name__=="__main__": unittest.main()
