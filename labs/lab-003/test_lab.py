import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import count_error_lines
class Lab003Tests(unittest.TestCase):
    def test_counts_without_mutating(self):
        rows=["INFO ready","ERROR disk","error timeout"]
        self.assertEqual(count_error_lines(rows),2)
        self.assertEqual(rows,["INFO ready","ERROR disk","error timeout"])
    def test_empty_input(self): self.assertEqual(count_error_lines([]),0)
if __name__ == "__main__": unittest.main()
