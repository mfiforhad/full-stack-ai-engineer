import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import receipt_line, text_size


class Lab022Tests(unittest.TestCase):
    def test_receipt_formats_cents(self):
        self.assertEqual(receipt_line("Café", 1250), "USD 12.50 - Café")

    def test_receipt_rejects_invalid_input(self):
        with self.assertRaises(ValueError):
            receipt_line("   ", 100)
        with self.assertRaises(TypeError):
            receipt_line("Coffee", True)
        with self.assertRaises(ValueError):
            receipt_line("Coffee", -1)

    def test_text_size_counts_utf8_bytes(self):
        characters, byte_count = text_size("Café")
        self.assertEqual(characters, 4)
        self.assertEqual(byte_count, 5)

    def test_emoji_is_one_character_but_more_bytes(self):
        characters, byte_count = text_size("😀")
        self.assertEqual(characters, 1)
        self.assertGreater(byte_count, 1)


if __name__ == "__main__":
    unittest.main()
