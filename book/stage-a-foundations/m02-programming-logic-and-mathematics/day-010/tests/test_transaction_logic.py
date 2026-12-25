import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from transaction_logic import filter_transactions,running_balance
class TransactionLogicTests(unittest.TestCase):
    def test_empty_input(self): self.assertEqual(filter_transactions([],0),[]); self.assertEqual(running_balance([]),0)
    def test_single_and_boundary(self):
        rows=[{"amount_cents":100},{"amount_cents":200}]
        self.assertEqual(filter_transactions(rows,200),[rows[1]])
    def test_total_and_no_mutation(self):
        rows=[{"amount_cents":100},{"amount_cents":250}]; before=list(rows)
        self.assertEqual(running_balance(rows),350); self.assertEqual(rows,before)
if __name__=="__main__": unittest.main()
