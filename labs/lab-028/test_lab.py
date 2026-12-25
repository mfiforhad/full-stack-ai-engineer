import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import *

class Lab028Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_transaction_line("Food,450,A1"), ("Food", 450, "A1"))

    def test_invalid_shape_and_amount(self):
        for line in ("Food,1", "Food,no,A1", "Food,-1,A1"):
            with self.subTest(line=line):
                with self.assertRaises(InvalidTransactionError):
                    parse_transaction_line(line)

    def test_exception_chaining(self):
        with self.assertRaises(InvalidTransactionError) as caught:
            parse_transaction_line("Food,no,A1")
        self.assertIsInstance(caught.exception.__cause__, ValueError)

    def test_strict_and_safe_loaders(self):
        with self.assertRaises(InvalidTransactionError):
            load_transactions(["Food,1,A1", "bad"])
        accepted, rejected = safe_load_transactions(["Food,1,A1", "bad"])
        self.assertEqual(accepted, [("Food", 1, "A1")])
        self.assertEqual(rejected[0][0], 2)

if __name__ == "__main__":
    unittest.main()
