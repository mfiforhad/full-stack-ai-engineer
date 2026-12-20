import unittest
from solution import first_numeric_difference
class Lab019Tests(unittest.TestCase):
    def test_reports_key(self): self.assertEqual(first_numeric_difference({"total":10,"mean":5},{"total":9,"mean":5}),"total")
    def test_equal(self): self.assertIsNone(first_numeric_difference({"total":10},{"total":10}))
if __name__=="__main__": unittest.main()
