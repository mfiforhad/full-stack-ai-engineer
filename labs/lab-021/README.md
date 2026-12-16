# LAB-021 — Type and truthiness checkpoint

**Day:** DAY-021  
**Project:** P-001 Personal Finance Manager  
**Question:** Which inputs are present, zero, empty or invalid?

## Task

Implement `check_amount(value)` in `starter.py` so it returns a dictionary with:

- `ok`: `True` or `False`
- `kind`: the type name from `type(value).__name__`
- `reason`: a short explanation

Rules:

1. `None` is missing, not zero.
2. A boolean is not an amount.
3. A non-negative `int` is valid.
4. A whole-number string such as `"1250"` is valid; `"12.50"` and `"abc"` are not.
5. Zero is valid.

## Run

```bash
python -m unittest discover -s labs/lab-021 -v
```

The tests import `solution.py`. Attempt the starter first, then compare with the solution.
