import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from debug_config import add_amounts, required_setting
class DebugConfigTests(unittest.TestCase):
    def test_setting_is_loaded_without_being_echoed(self):
        self.assertEqual(required_setting("DEMO_TOKEN", {"DEMO_TOKEN":"fake-demo-value"}), ("fake-demo-value", None))
    def test_missing_setting_has_safe_error(self):
        value,error=required_setting("DEMO_TOKEN", {})
        self.assertIsNone(value); self.assertIn("missing", error); self.assertNotIn("fake", error)
    def test_add_amounts(self): self.assertEqual(add_amounts([2,3,5]),10)
if __name__ == "__main__": unittest.main()
