import unittest
from solution import criteria_are_specific
class Lab006Tests(unittest.TestCase):
    def test_specific_criteria(self): self.assertTrue(criteria_are_specific(["For 5 rows, return 5 results."]))
    def test_vague_criteria(self): self.assertFalse(criteria_are_specific(["Make it fast."]))
    def test_empty_list(self): self.assertFalse(criteria_are_specific([]))
if __name__ == "__main__": unittest.main()
