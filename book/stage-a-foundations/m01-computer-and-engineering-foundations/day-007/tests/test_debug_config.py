import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from debug_config import add_amounts, required_setting, scan_text_for_secrets, naive_round

class DebugConfigTests(unittest.TestCase):
    def test_setting_is_loaded_without_being_echoed(self):
        self.assertEqual(required_setting("DEMO_TOKEN", {"DEMO_TOKEN":"fake-demo-value"}), ("fake-demo-value", None))
    def test_missing_setting_has_safe_error(self):
        value,error=required_setting("DEMO_TOKEN", {})
        self.assertIsNone(value); self.assertIn("missing", error); self.assertNotIn("fake", error)
    def test_add_amounts(self): self.assertEqual(add_amounts([2,3,5]),10)
    def test_float_rounding_surprise_is_reproducible(self): self.assertEqual(naive_round(2.675), 2.67)
    def test_fake_github_token_detected_without_returning_secret(self):
        fake = "ghp_" + "A" * 24
        findings = scan_text_for_secrets("safe line\nTOKEN=" + fake)
        self.assertEqual(findings, [{"line":2,"kind":"github_token"}])
        self.assertNotIn(fake, repr(findings))
    def test_normal_text_has_no_findings(self): self.assertEqual(scan_text_for_secrets("ordinary example text"), [])

if __name__ == "__main__": unittest.main()
