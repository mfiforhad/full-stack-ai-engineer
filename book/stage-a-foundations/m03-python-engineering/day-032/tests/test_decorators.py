import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))
from decorators import audit, make_threshold_checker


class DecoratorTests(unittest.TestCase):
    def test_closures_keep_independent_thresholds(self):
        low = make_threshold_checker(100)
        high = make_threshold_checker(500)
        self.assertTrue(low(150))
        self.assertFalse(high(150))
        self.assertFalse(low(100))

    def test_decorator_forwards_arguments_and_preserves_metadata(self):
        events = []

        @audit("sum", events)
        def add(left, *, right=0):
            """Add two values."""
            return left + right

        self.assertEqual(add(4, right=5), 9)
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Add two values.")
        self.assertEqual(events, [{"label": "sum", "function": "add"}])

    def test_exception_propagates_and_is_not_logged_as_success(self):
        events = []

        @audit("failure", events)
        def fail():
            raise ValueError("bad input")

        with self.assertRaisesRegex(ValueError, "bad input"):
            fail()
        self.assertEqual(events, [])

    def test_multiple_calls_are_recorded(self):
        events = []

        @audit("read", events)
        def read(value):
            return value

        self.assertEqual(read(1), 1)
        self.assertEqual(read(value=2), 2)
        self.assertEqual(len(events), 2)


if __name__ == "__main__":
    unittest.main()
