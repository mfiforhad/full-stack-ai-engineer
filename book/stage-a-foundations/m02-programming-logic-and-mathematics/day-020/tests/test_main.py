import unittest
from main import REQUIRED_CHECKS, evaluate_m02_gate

class M02GateTests(unittest.TestCase):
    def test_all_competencies_pass(self):
        self.assertEqual(evaluate_m02_gate({key:True for key in REQUIRED_CHECKS}),(True,[]))

    def test_one_missing_competency_fails(self):
        evidence={key:True for key in REQUIRED_CHECKS}; evidence["money_precision"]=False
        self.assertEqual(evaluate_m02_gate(evidence),(False,["money_precision"]))

    def test_missing_evidence_fails_closed(self):
        passed,failed=evaluate_m02_gate({})
        self.assertFalse(passed); self.assertEqual(list(failed),list(REQUIRED_CHECKS))

if __name__ == "__main__": unittest.main()
