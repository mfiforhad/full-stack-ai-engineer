import unittest
from solution import choose_summary
class Lab018Tests(unittest.TestCase):
    def test_skewed_sample(self): self.assertEqual(choose_summary([10,10,10,100]),{"mean":32.5,"median":10})
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): choose_summary([])
if __name__=="__main__": unittest.main()
