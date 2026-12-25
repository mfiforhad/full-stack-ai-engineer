import tempfile
import unittest
from pathlib import Path
from main import execution_trace

class ExecutionTraceTests(unittest.TestCase):
    def test_missing_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = execution_trace(str(Path(tmp)/"missing.py"), "data.csv")
        self.assertEqual(len(result), 1)
        self.assertIn("source file not found", result[0])

    def test_missing_input_is_distinct(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp)/"app.py"; src.write_text("print('hi')", encoding="utf-8")
            result = execution_trace(str(src), str(Path(tmp)/"missing.csv"))
        self.assertTrue(any("Input check" in x for x in result))

    def test_existing_files_return_ordered_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"app.py"; data=Path(tmp)/"data.csv"
            src.write_text("print('hi')", encoding="utf-8"); data.write_text("x", encoding="utf-8")
            result=execution_trace(str(src), str(data))
        self.assertEqual(len(result), 6)
        self.assertIn("CPU:", result[4])

if __name__ == "__main__": unittest.main()
