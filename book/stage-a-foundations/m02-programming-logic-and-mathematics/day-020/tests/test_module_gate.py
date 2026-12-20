import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"solution"))
from module_gate import missing_gate_evidence,REQUIRED
class ModuleGateTests(unittest.TestCase):
    def test_missing_items_are_listed(self):
        with tempfile.TemporaryDirectory() as folder: self.assertEqual(missing_gate_evidence(folder),sorted(REQUIRED))
    def test_complete_bundle(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in REQUIRED: (Path(folder)/name).write_text("evidence",encoding="utf-8")
            self.assertEqual(missing_gate_evidence(folder),[])
if __name__=="__main__": unittest.main()
