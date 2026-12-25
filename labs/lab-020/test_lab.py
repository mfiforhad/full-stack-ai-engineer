import unittest
from solution import evidence_complete,REQUIRED
class Lab020Tests(unittest.TestCase):
    def test_complete(self): self.assertTrue(evidence_complete(REQUIRED))
    def test_missing_policy(self): self.assertFalse(evidence_complete(REQUIRED-{"money-policy.md"}))
if __name__=="__main__": unittest.main()
