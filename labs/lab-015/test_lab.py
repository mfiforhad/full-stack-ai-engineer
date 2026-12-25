import unittest
from solution import count_comparisons_for_max
class Lab015Tests(unittest.TestCase):
    def test_empty(self): self.assertEqual(count_comparisons_for_max([]),0)
    def test_single(self): self.assertEqual(count_comparisons_for_max([7]),0)
    def test_many(self): self.assertEqual(count_comparisons_for_max([1,3,2,4]),3)
if __name__=="__main__": unittest.main()
