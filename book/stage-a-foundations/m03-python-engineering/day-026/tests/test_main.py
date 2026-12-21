import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from main import (
    category_total, format_amount, make_category_reporter,
    make_transaction, only_account,
)


class FunctionLessonTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            make_transaction("Food", 450, "A1"),
            make_transaction("Rent", 95000, "A2"),
            make_transaction("Food", 300, "A1", note="lunch"),
        ]

    def test_format_amount_and_boundaries(self):
        self.assertEqual(format_amount(0), "USD 0.00")
        self.assertEqual(format_amount(125), "USD 1.25")
        with self.assertRaises(TypeError):
            format_amount(True)
        with self.assertRaises(ValueError):
            format_amount(-1)

    def test_positional_keyword_and_default_arguments(self):
        self.assertEqual(make_transaction("Food", 200, "A1")["note"], "")
        row = make_transaction(
            category=" Travel ", amount_cents=500, account_id=" A3 ", note=" bus "
        )
        self.assertEqual(row["category"], "Travel")
        self.assertEqual(row["note"], "bus")

    def test_category_total_and_account_filter(self):
        self.assertEqual(category_total(self.rows, "Food"), 750)
        self.assertEqual(len(only_account(self.rows, "A1")), 2)
        self.assertEqual(only_account(self.rows, "missing"), [])

    def test_closure_keeps_its_own_category(self):
        food_reporter = make_category_reporter("Food")
        rent_reporter = make_category_reporter("Rent")
        self.assertEqual(food_reporter(self.rows), 750)
        self.assertEqual(rent_reporter(self.rows), 95000)

    def test_closure_does_not_depend_on_later_name_rebinding(self):
        reporter = make_category_reporter("Food")
        category = "Rent"
        self.assertEqual(reporter(self.rows), 750)
        self.assertEqual(category, "Rent")


if __name__ == "__main__":
    unittest.main()
