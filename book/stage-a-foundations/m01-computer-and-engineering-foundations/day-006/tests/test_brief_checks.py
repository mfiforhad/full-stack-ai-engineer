import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from brief_checks import is_testable, vague_terms
class BriefTests(unittest.TestCase):
    def test_flags_vague_words(self): self.assertEqual(vague_terms("make it fast and easy"), ["easy", "fast"])
    def test_measurable_sentence_passes(self): self.assertTrue(is_testable("For 10 rows, return 10 records in the output."))
    def test_empty_is_not_testable(self): self.assertFalse(is_testable("  "))
if __name__ == "__main__": unittest.main()
