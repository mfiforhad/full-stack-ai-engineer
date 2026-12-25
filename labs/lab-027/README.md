# LAB-027 — Split a finance script into modules

**Day:** DAY-027  
**Project:** P-001 Personal Finance Manager

## Task

Create three files in one directory: `ledger.py`, `reporting.py` and `main.py`.

- `ledger.py` owns validation, adding a transaction and account totals.
- `reporting.py` imports only the public ledger helper it needs and formats a stable report.
- `main.py` is the entry point. It calls a `main()` function only when executed directly.

Keep imports at module level, avoid circular imports, and do not run the report merely because another file imports a helper.

## Run

```bash
python -m unittest discover -s labs/lab-027 -v
```

The tests use the reference solution. Explain the difference between importing a module and running its entry point.