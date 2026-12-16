# LAB-022 — Text and receipt formatting

**Day:** DAY-022  
**Project:** P-001 Personal Finance Manager  
**Question:** How do you format a receipt without breaking Unicode or cents?

## Task

Implement `receipt_line(description, amount_cents)` in `starter.py`:

- Normalize surrounding and repeated whitespace in the description.
- Reject an empty description, a boolean amount and a negative amount.
- Format whole units and two-digit cents with an f-string.
- Keep accented characters intact.
- Return a line such as `USD 12.50 - Café`.

Then implement `text_size(text)` returning `(characters, bytes)` using UTF-8.

## Run

```bash
python -m unittest discover -s labs/lab-022 -v
```

The tests import `solution.py`. Attempt the starter first.
