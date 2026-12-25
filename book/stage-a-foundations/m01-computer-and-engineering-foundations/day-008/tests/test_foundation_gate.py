import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from foundation_gate import missing_evidence, REQUIRED_EVIDENCE
class GateTests(unittest.TestCase):
    def test_missing_evidence_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(missing_evidence(folder), sorted(REQUIRED_EVIDENCE))
    def test_complete_evidence_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in REQUIRED_EVIDENCE: (Path(folder)/name).write_text("evidence",encoding="utf-8")
            self.assertEqual(missing_evidence(folder), [])
if __name__=="__main__": unittest.main()
