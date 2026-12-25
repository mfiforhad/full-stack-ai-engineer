import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[0]))
from solution import is_hidden, permission_bits, resolve_data_path


class PathToolsTests(unittest.TestCase):
    def test_resolves_from_project_root(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            result = resolve_data_path(root, "data/ledger.csv")
            self.assertEqual(result, (root / "data/ledger.csv").resolve())

    def test_hidden_name_convention(self):
        self.assertTrue(is_hidden(".env"))
        self.assertFalse(is_hidden("report.csv"))
        self.assertTrue(is_hidden("folder/.config"))
        self.assertFalse(is_hidden("folder/config"))

    def test_reads_permission_bits(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "note.txt"
            path.write_text("safe", encoding="utf-8")
            self.assertGreaterEqual(permission_bits(path), 0)


if __name__ == "__main__":
    unittest.main()
