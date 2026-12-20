import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from ranking import top_n_by_amount
class RankingTests(unittest.TestCase):
    def test_ties_keep_input_order(self):
        a={"id":"a","amount_cents":100}; b={"id":"b","amount_cents":100}; c={"id":"c","amount_cents":50}
        self.assertEqual(top_n_by_amount([a,b,c],2),[a,b])
    def test_zero_and_empty(self): self.assertEqual(top_n_by_amount([{"amount_cents":1}],0),[]); self.assertEqual(top_n_by_amount([],3),[])
    def test_more_than_length_returns_all(self): self.assertEqual(len(top_n_by_amount([{"amount_cents":1}],5)),1)
    def test_input_is_not_mutated(self):
        rows=[{"amount_cents":1},{"amount_cents":3}]; before=list(rows); top_n_by_amount(rows,2); self.assertEqual(rows,before)
if __name__=="__main__": unittest.main()
