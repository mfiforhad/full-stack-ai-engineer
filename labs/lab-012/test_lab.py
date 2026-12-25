import unittest
from solution import preserves_total
class Lab012Tests(unittest.TestCase):
    def test_conserved_total(self): self.assertTrue(preserves_total(900,100,650,350))
    def test_created_money_fails(self): self.assertFalse(preserves_total(900,100,650,400))
if __name__=="__main__": unittest.main()
