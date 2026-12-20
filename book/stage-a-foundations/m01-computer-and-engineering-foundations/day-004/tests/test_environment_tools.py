import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from environment_tools import has_unpinned_requirement, read_lock_snapshot
class EnvironmentTests(unittest.TestCase):
    def test_read_lock(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"lock.txt"; p.write_text("# snapshot\npytest==8.3.5\n\n", encoding="utf-8")
            self.assertEqual(read_lock_snapshot(p), ["pytest==8.3.5"])
    def test_pin_detection(self):
        self.assertFalse(has_unpinned_requirement("pytest==8.3.5"))
        self.assertTrue(has_unpinned_requirement("pytest>=8"))
        self.assertTrue(has_unpinned_requirement("pytest=="))
if __name__ == "__main__": unittest.main()
