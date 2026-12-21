import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import *

class Lab026Tests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            make_transaction("Food", 450, "A1"),
            make_transaction("Rent", 95000, "A2"),
            make_transaction("Food", 300, "A1"),
        ]

    def test_amount_and_validation(self):
        self.assertEqual(format_amount(125), "USD 1.25")
        with self.assertRaises(TypeError):
            format_amount(True)
        with self.assertRaises(ValueError):
            format_amount(-1)

    def test_default_and_keyword_arguments(self):
        self.assertEqual(make_transaction("Food", 10, "A1")["note"], "")
        self.assertEqual(make_transaction(category="Food", amount_cents=10,
                         account_id="A1", note=" tea ")["note"], "tea")

    def test_queries_do_not_mutate_input(self):
        self.assertEqual(category_total(self.rows, "Food"), 750)
        selected = only_account(self.rows, "A1")
        self.assertEqual(len(selected), 2)
        self.assertIsNot(selected, self.rows)
        self.assertEqual(len(self.rows), 3)

    def test_closure_remembers_category(self):
        report_food = make_category_reporter("Food")
        self.assertEqual(report_food(self.rows), 750)

if __name__ == "__main__":
    unittest.main()
