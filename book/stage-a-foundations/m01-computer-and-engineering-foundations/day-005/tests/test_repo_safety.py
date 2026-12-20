import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from repo_safety import missing_ignore_patterns
class RepoSafetyTests(unittest.TestCase):
    def test_reports_missing_patterns(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/".gitignore"; p.write_text(".venv/\n.env\n", encoding="utf-8")
            self.assertEqual(missing_ignore_patterns(p), ["*.pyc", "__pycache__/"])
    def test_complete_file(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/".gitignore"; p.write_text(".venv/\n.env\n__pycache__/\n*.pyc\n", encoding="utf-8")
            self.assertEqual(missing_ignore_patterns(p), [])
if __name__ == "__main__": unittest.main()
