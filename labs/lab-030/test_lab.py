import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from solution import *

class Lab030Tests(unittest.TestCase):
    def test_lazy_filter(self):
        stream = valid_rows(iter([("Food", 1, "A1"), ("Bad", -1, "A2")]))
        self.assertEqual(next(stream), ("Food", 1, "A1"))
        self.assertEqual(list(stream), [])

    def test_running_totals(self):
        rows = [("Food", 10, "A1"), ("Food", 15, "A1"), ("Rent", 100, "A2")]
        self.assertEqual(list(running_category_totals(rows)),
                         [("Food", 10), ("Food", 25), ("Rent", 100)])

    def test_take_does_not_overconsume(self):
        visited = []
        def source():
            for value in range(5):
                visited.append(value)
                yield value
        self.assertEqual(take(source(), 2), [0, 1])
        self.assertEqual(visited, [0, 1])

    def test_limit_validation(self):
        with self.assertRaises(ValueError):
            take(iter([1]), -1)

if __name__ == "__main__":
    unittest.main()
