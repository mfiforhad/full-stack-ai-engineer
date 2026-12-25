import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from summary_stats import mean,median,population_variance
class SummaryStatsTests(unittest.TestCase):
    def test_mean_median(self): self.assertEqual(mean([10,10,10,100]),32.5); self.assertEqual(median([10,10,10,100]),10)
    def test_variance_all_equal(self): self.assertEqual(population_variance([5,5,5]),0)
    def test_single_value(self): self.assertEqual(mean([7]),7); self.assertEqual(median([7]),7); self.assertEqual(population_variance([7]),0)
    def test_empty_rejected(self):
        for fn in (mean,median,population_variance):
            with self.subTest(fn=fn.__name__),self.assertRaises(ValueError): fn([])
if __name__=="__main__": unittest.main()
