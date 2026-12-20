import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from category_totals import group_by_category,totals_by_category
class CategoryTests(unittest.TestCase):
    def test_groups_and_totals(self):
        rows=[{"category":"food","amount_cents":100},{"category":"travel","amount_cents":250},{"category":"food","amount_cents":50}]
        self.assertEqual(totals_by_category(rows),{"food":150,"travel":250})
        self.assertEqual(len(group_by_category(rows)["food"]),2)
    def test_empty(self): self.assertEqual(group_by_category([]),{}); self.assertEqual(totals_by_category([]),{})
    def test_source_is_unchanged(self):
        rows=[{"category":"food","amount_cents":10}]; before=[dict(x) for x in rows]; totals_by_category(rows); self.assertEqual(rows,before)
if __name__=="__main__": unittest.main()
