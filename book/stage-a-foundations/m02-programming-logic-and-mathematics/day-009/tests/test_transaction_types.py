import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from transaction_types import make_transaction,total_cents
class TransactionTypeTests(unittest.TestCase):
    def test_fields_keep_expected_types(self):
        row=make_transaction(1250," Coffee ","food")
        self.assertIs(type(row["amount_cents"]),int); self.assertIs(type(row["description"]),str)
    def test_boolean_is_not_integer_money(self):
        with self.assertRaises(TypeError): make_transaction(True,"x","food")
    def test_empty_description_is_rejected(self):
        with self.assertRaises(ValueError): make_transaction(0," ","food")
    def test_expression_result(self): self.assertEqual(total_cents(125,3),375)
if __name__=="__main__": unittest.main()
