# LAB-025 — Python basics integration

**Day:** DAY-025  
**Project:** P-001 Personal Finance Manager  
**Question:** Does the whole slice still behave when the pieces are combined?

## Task

Implement in `starter.py`:

- `validate(row)` — return a normalized `(category, amount_cents, account_id)` tuple or raise a clear error.
- `add(rows, row)` — return a new list with one validated row: no mutation of the input.
- `receipt(row)` — return a line such as `USD 4.50 - Café (A1)`.
- `report(rows)` — return a deterministic multi-line report with sorted categories, a total and sorted account ids.
- `copy_rows(rows)` — return an independent outer list.
- `account_report(rows, account_id)` — return `account: USD n.nn (k records)`.

## Run

```bash
python -m unittest discover -s labs/lab-025 -v
```

The tests import `solution.py`. Include an aliasing test in your own notes.
