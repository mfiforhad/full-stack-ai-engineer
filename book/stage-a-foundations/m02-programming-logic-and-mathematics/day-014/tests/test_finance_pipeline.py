import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from finance_pipeline import build_report
class PipelineTests(unittest.TestCase):
    def test_pipeline_report(self):
        rows=[{"amount_cents":100,"category":"food"},{"amount_cents":250,"category":"travel"},{"amount_cents":50,"category":"food"}]
        self.assertEqual(build_report(rows,100),{"count":2,"total_cents":350,"by_category":{"food":100,"travel":250}})
    def test_empty(self): self.assertEqual(build_report([]),{"count":0,"total_cents":0,"by_category":{}})
    def test_bad_amount_fails_early(self):
        with self.assertRaises(ValueError): build_report([{"amount_cents":True,"category":"food"}])
if __name__=="__main__": unittest.main()
