import unittest
from main import top_n_by_amount

class TopNTests(unittest.TestCase):
    def setUp(self):
        self.records=[{"id":"a","amount_cents":100},{"id":"b","amount_cents":300},{"id":"c","amount_cents":300},{"id":"d","amount_cents":50}]

    def test_descending_and_stable_ties(self):
        self.assertEqual([r["id"] for r in top_n_by_amount(self.records,3)],["b","c","a"])

    def test_zero_or_negative_n(self):
        self.assertEqual(top_n_by_amount(self.records,0),[])
        self.assertEqual(top_n_by_amount(self.records,-2),[])

    def test_n_larger_than_list(self):
        self.assertEqual(len(top_n_by_amount(self.records,20)),4)

    def test_does_not_mutate_source(self):
        original=list(self.records)
        top_n_by_amount(self.records,2)
        self.assertEqual(self.records,original)

if __name__ == "__main__": unittest.main()
