# LAB-031 — Integrate a safe transaction import pipeline

**Day:** DAY-031  
**Project:** P-001 Personal Finance Manager

## Goal

Connect parsing, validation, file access and reporting without circular imports or import-time side effects.

## Task

Implement:
- `parse_row(row, line_number)`: validate a three-column CSV row and return category, integer cents and account ID.
- `read_transactions(path)`: yield parsed rows from a UTF-8 CSV file using a context manager.
- `category_totals(rows)`: return deterministic category totals without mutating the input.

Raise `InvalidTransactionError` for malformed transaction data. Do not catch and hide `FileNotFoundError`.

## Acceptance criteria

- Valid and Unicode categories are preserved.
- Missing columns, non-integer amounts and negative amounts raise a clear domain error.
- Empty files produce an empty report.
- File access begins when the generator is consumed, not when the module is imported.
- Importing modules has no output or file-system side effects.

## Run

```bash
python -m unittest discover -s labs/lab-031 -v
```
