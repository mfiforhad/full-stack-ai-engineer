import unittest
from solution import discount_cents
class Lab016Tests(unittest.TestCase):
    def test_ten_percent(self): self.assertEqual(discount_cents(2000,10),200)
    def test_zero_percent(self): self.assertEqual(discount_cents(2000,0),0)
if __name__=="__main__": unittest.main()
