import tempfile
import unittest
from pathlib import Path
from main import resolve_project_path

class ProjectPathTests(unittest.TestCase):
    def test_relative_path_uses_project_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(resolve_project_path(tmp,"data/a.csv"), (Path(tmp)/"data/a.csv").resolve())

    def test_absolute_inside_is_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/"a.csv"
            self.assertEqual(resolve_project_path(tmp,str(target)), target.resolve())

    def test_parent_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError): resolve_project_path(tmp,"../outside.txt")

    def test_absolute_outside_is_rejected(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            with self.assertRaises(ValueError): resolve_project_path(a,str(Path(b)/"private.txt"))

if __name__ == "__main__": unittest.main()
