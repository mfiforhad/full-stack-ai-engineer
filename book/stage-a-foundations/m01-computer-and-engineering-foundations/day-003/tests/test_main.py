import tempfile
import unittest
from pathlib import Path
from main import write_error_report

class ErrorReportTests(unittest.TestCase):
    def test_filters_errors_and_preserves_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"in.log"; out=Path(tmp)/"out.log"
            original="INFO start\nERROR refused\nWARNING slow\n"
            src.write_text(original,encoding="utf-8")
            self.assertEqual(write_error_report(str(src),str(out)),0)
            self.assertEqual(out.read_text(encoding="utf-8"),"ERROR refused\n")
            self.assertEqual(src.read_text(encoding="utf-8"),original)

    def test_no_matches_is_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"in"; out=Path(tmp)/"out"
            src.write_text("INFO ok\n",encoding="utf-8")
            self.assertEqual(write_error_report(str(src),str(out)),0)
            self.assertEqual(out.read_text(encoding="utf-8"),"")

    def test_missing_input_is_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(write_error_report(str(Path(tmp)/"missing"),str(Path(tmp)/"out")),2)

if __name__ == "__main__": unittest.main()
