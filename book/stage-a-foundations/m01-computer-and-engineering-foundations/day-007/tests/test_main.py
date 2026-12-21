import unittest
from main import summarize_debug_state

class DebugStateTests(unittest.TestCase):
    def test_reports_presence_without_values(self):
        result=summarize_debug_state(["DEMO_API_KEY","MODE"],{"DEMO_API_KEY":"fake-secret","MODE":"test"})
        self.assertEqual(result,["DEMO_API_KEY: present","MODE: present"])
        self.assertNotIn("fake-secret"," ".join(result))

    def test_reports_missing_key(self):
        self.assertEqual(summarize_debug_state(["TOKEN"],{}),["TOKEN: missing"])

    def test_empty_value_is_missing(self):
        self.assertEqual(summarize_debug_state(["TOKEN"],{"TOKEN":""}),["TOKEN: missing"])

if __name__ == "__main__": unittest.main()
