import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from solution import check_amount


class Lab021Tests(unittest.TestCase):
    def test_none_is_missing(self):
        self.assertFalse(check_amount(None)["ok"])

    def test_zero_is_valid(self):
        self.assertTrue(check_amount(0)["ok"])

    def test_bool_and_float_are_rejected(self):
        self.assertFalse(check_amount(True)["ok"])
        self.assertFalse(check_amount(12.5)["ok"])

    def test_whole_text_is_valid(self):
        self.assertTrue(check_amount("1250")["ok"])

    def test_invalid_text_is_rejected(self):
        for value in ("", "12.50", "abc", "-5"):
            with self.subTest(value=value):
                self.assertFalse(check_amount(value)["ok"])


if __name__ == "__main__":
    unittest.main()
