import unittest
from decimal import Decimal
from solution import cents_to_decimal
class Lab017Tests(unittest.TestCase):
    def test_exact_conversion(self): self.assertEqual(cents_to_decimal(1250),Decimal("12.5"))
    def test_bool_rejected(self):
        with self.assertRaises(TypeError): cents_to_decimal(True)
if __name__=="__main__": unittest.main()
