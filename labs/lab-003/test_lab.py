import unittest
from solution import paid_rows

class Lab003Tests(unittest.TestCase):
    def test_filters_and_sorts(self):
        rows=[{"id":"a","amount":"25","status":"paid"},{"id":"b","amount":"10","status":"pending"},{"id":"c","amount":"5","status":"paid"}]
        self.assertEqual([row["id"] for row in paid_rows(rows)],["c","a"])
    def test_empty_input(self):
        self.assertEqual(paid_rows([]),[])

if __name__ == "__main__":
    unittest.main()
