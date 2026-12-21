import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution"))

from main import (
    running_category_totals, take, transaction_stream, valid_rows,
)


class IteratorLessonTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            ("Food", 450, "A1"),
            ("Rent", 95000, "A2"),
            ("Food", 300, "A1"),
            ("Bad", -1, "A9"),
        ]

    def test_generator_is_lazy_and_iterable(self):
        stream = valid_rows(self.rows)
        self.assertTrue(iter(stream) is stream)
        self.assertEqual(next(stream), ("Food", 450, "A1"))

    def test_transaction_stream_filters_invalid_rows(self):
        self.assertEqual(
            list(transaction_stream(self.rows)),
            self.rows[:3],
        )

    def test_running_totals_yield_incremental_results(self):
        self.assertEqual(
            list(running_category_totals(self.rows)),
            [("Food", 450), ("Rent", 95000), ("Food", 750)],
        )

    def test_take_handles_zero_and_limit(self):
        self.assertEqual(take(iter([1, 2, 3]), 2), [1, 2])
        self.assertEqual(take(iter([1, 2]), 0), [])

    def test_take_does_not_overconsume_source(self):
        visited = []
        def source():
            for value in range(5):
                visited.append(value)
                yield value
        self.assertEqual(take(source(), 2), [0, 1])
        self.assertEqual(visited, [0, 1])

    def test_take_rejects_negative_limit(self):
        with self.assertRaises(ValueError):
            take(iter([1]), -1)


if __name__ == "__main__":
    unittest.main()
