import unittest
from solution import sum_amounts
class Lab010Tests(unittest.TestCase):
    def test_sum(self): self.assertEqual(sum_amounts([100,250,75]),425)
    def test_empty(self): self.assertEqual(sum_amounts([]),0)
if __name__=="__main__": unittest.main()
