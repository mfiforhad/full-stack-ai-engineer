import unittest
from main import build_report

class IntegratedReportTests(unittest.TestCase):
    def test_pipeline(self):
        records=[{"category":"food","amount_cents":500},{"category":"travel","amount_cents":300},{"category":"food","amount_cents":250}]
        self.assertEqual(build_report(records,300),{"count":3,"total_cents":1050,"totals_by_category":{"food":750,"travel":300}})

    def test_filtering_happens_before_aggregation(self):
        records=[{"category":"food","amount_cents":500},{"category":"food","amount_cents":100}]
        self.assertEqual(build_report(records,200)["total_cents"],500)

    def test_empty_result(self):
        self.assertEqual(build_report([],1),{"count":0,"total_cents":0,"totals_by_category":{}})

if __name__ == "__main__": unittest.main()
