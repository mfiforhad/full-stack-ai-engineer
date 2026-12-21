import unittest
from main import filter_transactions, running_balance

class LoopTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(filter_transactions([],10),[])
        self.assertEqual(running_balance([]),0)

    def test_filter_is_inclusive(self):
        records=[{"amount_cents":5},{"amount_cents":10},{"amount_cents":15}]
        self.assertEqual(filter_transactions(records,10),records[1:])

    def test_running_balance(self):
        self.assertEqual(running_balance([{"amount_cents":500},{"amount_cents":250},{"amount_cents":125}]),875)

    def test_filter_does_not_mutate_source(self):
        records=[{"amount_cents":10},{"amount_cents":20}]
        original=list(records)
        filter_transactions(records,15)
        self.assertEqual(records,original)

if __name__ == "__main__": unittest.main()
