import unittest
from main import transfer

class TransferInvariantTests(unittest.TestCase):
    def test_success_preserves_total(self):
        before=10000+2500
        result=transfer(10000,2500,3000)
        self.assertEqual(result,(7000,5500)); self.assertEqual(sum(result),before)

    def test_rejects_zero_and_negative_amount(self):
        for amount in (0,-1):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                transfer(100,100,amount)

    def test_rejects_insufficient_funds(self):
        with self.assertRaisesRegex(ValueError,"insufficient"):
            transfer(50,100,51)

    def test_rejects_boolean_as_integer(self):
        with self.assertRaises(TypeError):
            transfer(True,100,1)

    def test_rejects_negative_balance(self):
        with self.assertRaises(ValueError):
            transfer(-1,100,1)

if __name__ == "__main__": unittest.main()
