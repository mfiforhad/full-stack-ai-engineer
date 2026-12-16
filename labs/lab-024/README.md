# LAB-024 — Category index and account set

**Day:** DAY-024  
**Project:** P-001 Personal Finance Manager  
**Question:** When do you need a dictionary, and when do you need a set?

## Task

Records have the shape `(category, amount_cents, account_id)`. Implement in `starter.py`:

- `totals_by_category(records)` — dictionary from category to total cents.
- `unique_accounts(records)` — set of account ids.
- `account_total(records, account_id)` — total for one account, or `0` when absent.
- `has_duplicate_account(records)` — `True` when an account id appears more than once.
- `sorted_totals(records)` — list of `(category, total)` pairs sorted by category.

Amounts are non-negative integers. Do not mutate the input list.

## Run

```bash
python -m unittest discover -s labs/lab-024 -v
```

The tests import `solution.py`.
