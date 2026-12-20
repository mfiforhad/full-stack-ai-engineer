import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from transfer_rules import transfer
class TransferTests(unittest.TestCase):
    def test_valid_transfer_preserves_total(self):
        before=900+100; after=sum(transfer(900,100,250)); self.assertEqual(after,before); self.assertEqual(transfer(900,100,250),(650,350))
    def test_rejects_non_positive(self):
        for amount in (0,-1):
            with self.subTest(amount=amount),self.assertRaises(ValueError): transfer(900,100,amount)
    def test_rejects_insufficient_funds(self):
        with self.assertRaises(ValueError): transfer(100,100,101)
    def test_rejects_boolean(self):
        with self.assertRaises(TypeError): transfer(100,100,True)
if __name__=="__main__": unittest.main()
