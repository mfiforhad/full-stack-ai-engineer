import unittest
from main import add_transaction, summarize, format_amount

class FunctionTests(unittest.TestCase):
    def test_add_returns_new_list(self):
        original=[{"amount_cents":100}]
        result=add_transaction(original,{"amount_cents":50})
        self.assertEqual(len(original),1); self.assertEqual(len(result),2)

    def test_summary(self):
        self.assertEqual(summarize([{"amount_cents":100},{"amount_cents":250}]),{"total_cents":350,"count":2})

    def test_format_cents(self):
        self.assertEqual(format_amount(1250),"12.50")
        self.assertEqual(format_amount(-5),"-0.05")

if __name__ == "__main__": unittest.main()
