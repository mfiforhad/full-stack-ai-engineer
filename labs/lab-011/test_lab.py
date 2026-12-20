import unittest
from solution import pure_total
class Lab011Tests(unittest.TestCase):
    def test_same_input_same_output(self): self.assertEqual(pure_total([1,2]),pure_total([1,2]))
    def test_input_unchanged(self):
        values=[1,2]; pure_total(values); self.assertEqual(values,[1,2])
if __name__=="__main__": unittest.main()
