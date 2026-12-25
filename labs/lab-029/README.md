# LAB-029 — Close files even when work fails

**Day:** DAY-029  
**Project:** P-001 Personal Finance Manager

## Task

Implement `read_transactions(path)`, `write_report(path, lines)` and `count_lines(path)`.

Use `Path.open(...)` inside a `with` statement. Select UTF-8 explicitly. Reading must return lines without newline characters. Writing must replace the destination with exactly one line per input item. Let a missing-file error propagate rather than returning fake empty data.

## Run

```bash
python -m unittest discover -s labs/lab-029 -v
```

Explain when the file is closed and why a `with` block is safer than remembering to call `close()`.