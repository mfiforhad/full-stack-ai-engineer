import unittest
from solution import safe_config
class Lab007Tests(unittest.TestCase):
    def test_present(self): self.assertEqual(safe_config({"TOKEN":"fake"}, "TOKEN"), ("fake", None))
    def test_missing(self): self.assertIn("missing", safe_config({}, "TOKEN")[1])
    def test_secret_not_in_error(self): self.assertNotIn("fake", safe_config({}, "TOKEN")[1])
if __name__ == "__main__": unittest.main()
