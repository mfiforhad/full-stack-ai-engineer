import unittest
from solution import is_exact_pin
class Lab004Tests(unittest.TestCase):
    def test_exact_pin(self): self.assertTrue(is_exact_pin("demo==1.2.3"))
    def test_range_is_not_exact_pin(self): self.assertFalse(is_exact_pin("demo>=1"))
    def test_empty_version_is_not_pin(self): self.assertFalse(is_exact_pin("demo=="))
if __name__ == "__main__": unittest.main()
