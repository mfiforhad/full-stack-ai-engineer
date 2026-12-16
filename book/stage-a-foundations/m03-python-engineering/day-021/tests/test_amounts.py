import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from amounts import classify, describe_transaction, validate_amount_cents


class AmountTests(unittest.TestCase):
    def test_classifies_each_primitive(self):
        self.assertEqual(classify(None), "missing")
        self.assertEqual(classify(True), "boolean")
        self.assertEqual(classify(1250), "integer")
        self.assertEqual(classify(12.5), "float")
        self.assertEqual(classify("Coffee"), "text")

    def test_zero_is_a_valid_amount(self):
        valid, reason = validate_amount_cents(0)
        self.assertTrue(valid)
        self.assertIn("valid", reason)

    def test_missing_boolean_and_float_are_rejected(self):
        self.assertFalse(validate_amount_cents(None)[0])
        self.assertFalse(validate_amount_cents(True)[0])
        self.assertFalse(validate_amount_cents(12.5)[0])

    def test_whole_number_text_is_accepted(self):
        self.assertTrue(validate_amount_cents("1250")[0])
        self.assertTrue(validate_amount_cents("0")[0])

    def test_invalid_text_is_rejected(self):
        self.assertFalse(validate_amount_cents("")[0])
        self.assertFalse(validate_amount_cents("12.50")[0])
        self.assertFalse(validate_amount_cents("abc")[0])
        self.assertFalse(validate_amount_cents("-5")[0])

    def test_describe_transaction(self):
        self.assertEqual(describe_transaction(1250, " Coffee "), "1250 cents: Coffee")
        self.assertIn("invalid", describe_transaction(1250, " "))
        self.assertIn("invalid", describe_transaction(None, "Coffee"))


if __name__ == "__main__":
    unittest.main()
