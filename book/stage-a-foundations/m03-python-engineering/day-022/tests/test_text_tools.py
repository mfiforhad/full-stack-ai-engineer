import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from text_tools import clean_description, describe_bytes, format_receipt, truncate


class TextToolsTests(unittest.TestCase):
    def test_clean_description_collapses_whitespace(self):
        self.assertEqual(clean_description("  Coffee   and\ttea  "), "Coffee and tea")

    def test_clean_rejects_empty_and_non_text(self):
        with self.assertRaises(ValueError):
            clean_description("   ")
        with self.assertRaises(TypeError):
            clean_description(None)

    def test_truncate_preserves_unicode_and_boundary(self):
        self.assertEqual(truncate("Café notebook", 4), "Café...")
        self.assertEqual(truncate("Coffee", 6), "Coffee")
        self.assertEqual(truncate("Coffee", 2), "Co...")

    def test_format_receipt_uses_two_digit_cents(self):
        self.assertEqual(format_receipt(" Coffee ", 1250), "USD 12.50 - Coffee")
        self.assertEqual(format_receipt("Zero", 0), "USD 0.00 - Zero")

    def test_describe_bytes_distinguishes_characters_and_bytes(self):
        characters, byte_count, encoded = describe_bytes("Café 😀")
        self.assertEqual(characters, 6)
        self.assertGreater(byte_count, characters)
        self.assertEqual(encoded, "Café 😀".encode("utf-8"))

    def test_format_receipt_rejects_invalid_amount(self):
        with self.assertRaises(TypeError):
            format_receipt("Coffee", True)
        with self.assertRaises(ValueError):
            format_receipt("Coffee", -1)


if __name__ == "__main__":
    unittest.main()
