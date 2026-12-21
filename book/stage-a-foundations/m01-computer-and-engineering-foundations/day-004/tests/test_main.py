import unittest
from main import unpinned_requirements, validate_pins

class RequirementPinTests(unittest.TestCase):
    def test_ignores_comments_and_blanks(self):
        self.assertEqual(unpinned_requirements(["","# note","requests==2.32.3"]),[])

    def test_finds_floating_versions(self):
        self.assertEqual(unpinned_requirements(["requests>=2","httpx","rich==1"]),["requests>=2","httpx"])

    def test_validation_lists_all_failures(self):
        with self.assertRaisesRegex(ValueError,"requests.*httpx"):
            validate_pins(["requests>=2","httpx"])

    def test_exact_pins_pass(self):
        validate_pins(["requests==2.32.3","httpx==0.27.2"])

if __name__ == "__main__": unittest.main()
