import unittest
from solution import gate_passes
class Lab008Tests(unittest.TestCase):
    def test_all_checks_required(self): self.assertTrue(gate_passes({"setup":True,"git":True,"debugging":True,"secret_scan":True}))
    def test_one_failure_blocks_gate(self): self.assertFalse(gate_passes({"setup":True,"git":True,"debugging":False,"secret_scan":True}))
if __name__=="__main__": unittest.main()
