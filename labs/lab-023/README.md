# LAB-023 — Ledger slices and comprehensions

**Day:** DAY-023  
**Project:** P-001 Personal Finance Manager  
**Question:** How do you summarize and slice a ledger without changing it?

## Task

Implement in `starter.py`:

- `recent(ledger, count)` — return the last `count` records in a new list; `count=0` returns an empty list.
- `positive_total(ledger)` — return the sum of amounts strictly greater than zero, using a comprehension.
- `summary(ledger)` — return `(record_count, net_total, positive_count)`.
- `without_first(ledger)` — return a new list without the first record; an empty ledger returns an empty list.

Records are tuples `(description, amount_cents)`. Do not mutate the input.

## Run

```bash
python -m unittest discover -s labs/lab-023 -v
```

The tests import `solution.py`.
