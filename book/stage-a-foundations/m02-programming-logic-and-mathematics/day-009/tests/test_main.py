import unittest
from main import validate_transaction

class TransactionTypeTests(unittest.TestCase):
    def test_valid_record(self):
        validate_transaction({"description":"Lunch","category":"food","amount_cents":1250})

    def test_text_amount_rejected(self):
        with self.assertRaises(TypeError):
            validate_transaction({"description":"Lunch","category":"food","amount_cents":"1250"})

    def test_bool_amount_rejected(self):
        with self.assertRaises(TypeError):
            validate_transaction({"description":"Lunch","category":"food","amount_cents":True})

    def test_negative_amount_rejected(self):
        with self.assertRaises(ValueError):
            validate_transaction({"description":"Lunch","category":"food","amount_cents":-1})

    def test_blank_category_rejected(self):
        with self.assertRaises(ValueError):
            validate_transaction({"description":"Lunch","category":" ","amount_cents":1250})

if __name__ == "__main__": unittest.main()
