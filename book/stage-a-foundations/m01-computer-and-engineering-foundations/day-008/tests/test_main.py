import unittest
from main import REQUIRED_EVIDENCE, evaluate_gate

class FoundationsGateTests(unittest.TestCase):
    def test_all_evidence_passes(self):
        passed,missing=evaluate_gate({name:True for name in REQUIRED_EVIDENCE})
        self.assertTrue(passed); self.assertEqual(missing,[])

    def test_missing_and_false_evidence_fail(self):
        passed,missing=evaluate_gate({"process_model":True,"safe_paths":False})
        self.assertFalse(passed)
        self.assertEqual(missing,["safe_paths","reproducible_setup","git_workflow","debugging","secret_hygiene"])

    def test_extra_evidence_does_not_hide_missing_required(self):
        passed,missing=evaluate_gate({"everything":True})
        self.assertFalse(passed); self.assertEqual(len(missing),6)

if __name__ == "__main__": unittest.main()
