import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import audit, make_label


class Lab032Tests(unittest.TestCase):
    def test_independent_closures(self):
        self.assertEqual(make_label("A")("item"), "A: item")
        self.assertEqual(make_label("B")("item"), "B: item")

    def test_wrapper_contract(self):
        events = []

        @audit("total", events)
        def calculate(amount, *, tax=0):
            """Calculate total."""
            return amount + tax

        self.assertEqual(calculate(10, tax=2), 12)
        self.assertEqual(calculate.__name__, "calculate")
        self.assertEqual(calculate.__doc__, "Calculate total.")
        self.assertEqual(events[0]["label"], "total")

    def test_errors_propagate(self):
        events = []

        @audit("broken", events)
        def broken():
            raise RuntimeError("expected")

        with self.assertRaisesRegex(RuntimeError, "expected"):
            broken()
        self.assertEqual(events, [])


if __name__ == "__main__":
    unittest.main()
