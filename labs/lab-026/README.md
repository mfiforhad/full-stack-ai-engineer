# LAB-026 — Function interfaces for a finance ledger

**Day:** DAY-026  
**Project:** P-001 Personal Finance Manager

## Task

Implement the functions in `starter.py`:

- `format_amount(amount_cents)`: format integer cents as USD text.
- `make_transaction(category, amount_cents, account_id, note="")`: validate text and normalize whitespace.
- `category_total(rows, category)`: sum one category without changing the input.
- `only_account(rows, account_id)`: return a new filtered list.
- `make_category_reporter(category)`: return a closure that remembers one category.

Use positional arguments for the required values, keyword arguments for optional or easily confused values, and a default note of empty text.

## Run

```bash
python -m unittest discover -s labs/lab-026 -v
```

Explain which names are local to each call and why the returned reporter still knows its category after the factory function returns.