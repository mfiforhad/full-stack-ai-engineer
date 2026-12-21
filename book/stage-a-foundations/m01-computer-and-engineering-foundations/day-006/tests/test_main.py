import unittest
from main import Criterion, validate_criterion

class CriterionTests(unittest.TestCase):
    def test_clear_criterion_passes(self):
        validate_criterion(Criterion("a user is signed in","they save a blank description","the transaction is not saved"))

    def test_blank_field_fails(self):
        with self.assertRaises(ValueError):
            validate_criterion(Criterion("user is signed in","","message is shown"))

    def test_vague_wording_fails(self):
        with self.assertRaisesRegex(ValueError,"vague"):
            validate_criterion(Criterion("user opens page","they submit","it works well"))

if __name__ == "__main__": unittest.main()
