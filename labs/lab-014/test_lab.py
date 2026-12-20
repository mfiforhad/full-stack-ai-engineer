import unittest
from solution import first_mismatch
class Lab014Tests(unittest.TestCase):
    def test_finds_first_difference(self): self.assertEqual(first_mismatch([1,2,3],[1,9,3]),1)
    def test_length_difference(self): self.assertEqual(first_mismatch([1,2],[1]),1)
    def test_equal(self): self.assertIsNone(first_mismatch([1],[1]))
if __name__=="__main__": unittest.main()
