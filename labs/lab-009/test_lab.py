import unittest
from solution import field_type
class Lab009Tests(unittest.TestCase):
    def test_types(self):
        self.assertEqual(field_type(1),"int"); self.assertEqual(field_type(True),"bool"); self.assertEqual(field_type("x"),"str")
if __name__=="__main__": unittest.main()
