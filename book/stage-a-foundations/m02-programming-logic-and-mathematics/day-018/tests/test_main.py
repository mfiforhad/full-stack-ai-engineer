import unittest
from main import mean, median, population_variance

class StatisticsTests(unittest.TestCase):
    def test_mean_and_median(self):
        self.assertEqual(mean([10,10,10,10,100]),28)
        self.assertEqual(median([10,10,10,10,100]),10)

    def test_even_median(self):
        self.assertEqual(median([1,4,2,3]),2.5)

    def test_population_variance(self):
        self.assertAlmostEqual(population_variance([2,4,4,4,5,5,7,9]),4)

    def test_empty_input_rejected(self):
        for fn in (mean,median,population_variance):
            with self.subTest(fn=fn.__name__), self.assertRaises(ValueError): fn([])

    def test_bool_rejected(self):
        with self.assertRaises(TypeError): mean([True,2])

if __name__ == "__main__": unittest.main()
