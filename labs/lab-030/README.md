# LAB-030 — Stream a large transaction file

**Day:** DAY-030  
**Project:** P-001 Personal Finance Manager

## Task

Implement `valid_rows(rows)`, `running_category_totals(rows)` and `take(items, limit)` as lazy iterators where appropriate.

- `valid_rows` yields valid three-item transaction tuples and skips invalid rows.
- `running_category_totals` yields the category's cumulative total each time a valid row arrives.
- `take` consumes no more than the requested number of values.

Do not build a second full list just to filter the input. Your generator should work with a one-pass iterator.

## Run

```bash
python -m unittest discover -s labs/lab-030 -v
```

Explain why a generator can reduce peak memory use, and why a consumed iterator cannot automatically be restarted.