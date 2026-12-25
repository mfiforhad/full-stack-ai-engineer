import unittest
from solution import total_by_key
class Lab013Tests(unittest.TestCase):
    def test_group_totals(self): self.assertEqual(total_by_key([{"kind":"a","n":2},{"kind":"a","n":3},{"kind":"b","n":4}],"kind","n"),{"a":5,"b":4})
    def test_empty(self): self.assertEqual(total_by_key([],"kind","n"),{})
if __name__=="__main__": unittest.main()
