import unittest
from main import find_suspected_secrets

class SecretPatternTests(unittest.TestCase):
    def test_detects_common_assignment_names(self):
        found=find_suspected_secrets("API_KEY=not-real\npassword: fake-value\nnormal=true")
        self.assertEqual(len(found),2)
        self.assertTrue(all("normal=true" not in x for x in found))

    def test_returns_lines_not_values(self):
        self.assertEqual(find_suspected_secrets("token='fake-token-value'"),["token='fake-token-value'"])

    def test_empty_text(self):
        self.assertEqual(find_suspected_secrets(""),[])

if __name__ == "__main__": unittest.main()
