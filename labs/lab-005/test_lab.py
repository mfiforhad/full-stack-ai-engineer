import unittest
from solution import missing_patterns
class Lab005Tests(unittest.TestCase):
    def test_reports_missing(self): self.assertEqual(missing_patterns([".env", ".venv/"]), ["*.pyc", "__pycache__/"])
    def test_complete(self): self.assertEqual(missing_patterns([".venv/", ".env", "__pycache__/", "*.pyc"]), [])
if __name__ == "__main__": unittest.main()
