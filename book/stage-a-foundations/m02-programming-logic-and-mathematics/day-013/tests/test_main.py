import unittest
from main import group_by_category, totals_by_category

class AggregationTests(unittest.TestCase):
    def setUp(self):
        self.records=[{"category":"food","amount_cents":500},{"category":"travel","amount_cents":300},{"category":"food","amount_cents":250}]

    def test_grouping(self):
        grouped=group_by_category(self.records)
        self.assertEqual([r["amount_cents"] for r in grouped["food"]],[500,250])
        self.assertEqual(len(grouped["travel"]),1)

    def test_totals(self):
        self.assertEqual(totals_by_category(self.records),{"food":750,"travel":300})

    def test_empty_input(self):
        self.assertEqual(group_by_category([]),{})
        self.assertEqual(totals_by_category([]),{})

    def test_does_not_change_input(self):
        before=[dict(r) for r in self.records]
        group_by_category(self.records); totals_by_category(self.records)
        self.assertEqual(self.records,before)

if __name__ == "__main__": unittest.main()
