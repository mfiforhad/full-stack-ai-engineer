# LAB-028 — Parse records without hiding failures

**Day:** DAY-028  
**Project:** P-001 Personal Finance Manager

## Task

Implement `InvalidTransactionError`, `parse_transaction_line`, `load_transactions` and `safe_load_transactions`.

A valid line has exactly three comma-separated fields: category, integer cents and account ID. The strict loader stops at the first invalid line. The safe loader keeps valid rows and records each rejected line number and message. Preserve the original `ValueError` as the cause when integer conversion fails.

Do not catch every exception. Unexpected programming errors should remain visible.

## Run

```bash
python -m unittest discover -s labs/lab-028 -v
```