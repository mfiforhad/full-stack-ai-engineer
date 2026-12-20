import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from finance_functions import add_transaction,format_amount,summarize
class FinanceFunctionTests(unittest.TestCase):
    def test_add_returns_new_list(self):
        original=[]; result=add_transaction(original,1250,"Coffee")
        self.assertEqual(original,[]); self.assertEqual(result[0]["amount_cents"],1250)
    def test_summary(self): self.assertEqual(summarize([{"amount_cents":100},{"amount_cents":250}]),{"count":2,"total_cents":350})
    def test_format(self): self.assertEqual(format_amount(1250),"12.50"); self.assertEqual(format_amount(-5),"-0.05")
    def test_rejects_bool(self):
        with self.assertRaises(TypeError): add_transaction([],True,"x")
if __name__=="__main__": unittest.main()
