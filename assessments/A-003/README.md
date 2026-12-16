# A-003 — M03 Python basics assessment

**Covers:** DAY-021 to DAY-025  
**Project:** P-001 Personal Finance Manager  
**Type:** integrated practical assessment

## Scenario

You are given transaction rows in the form `(category, amount_cents, account_id)`. Produce a validated statement for a personal finance report. The statement must reject malformed rows, keep the caller's list unchanged, total each category, list each account once and format money with two-digit cents.

## Required functions

Implement in `starter.py`:

1. `normalize(row)` — return `(category, amount_cents, account_id)` with surrounding whitespace removed. Raise `TypeError` for a non-tuple, a boolean amount or a non-integer amount; raise `ValueError` for an empty category, a negative amount or an empty account id.
2. `add_row(rows, row)` — return a new list with the normalized row appended; do not mutate the input.
3. `receipt(row)` — return a line such as `USD 12.50 - Café (A1)`.
4. `statement(rows)` — return a deterministic multi-line report:
   - first line `P-001 Statement`
   - one `Category: USD n.nn` line per category, sorted by category
   - `Total: USD n.nn`
   - `Accounts: A1, A2` sorted
5. `copy_rows(rows)` — return an independent outer list.
6. `explain_copy()` — return a two-sentence explanation of why `copy = rows` is not an independent copy and why `list(rows)` is sufficient for tuples of immutable fields.

## Evidence to submit

- The completed `starter.py`.
- A test log for normal, invalid, boundary and aliasing cases.
- A short note explaining why `None`, `0`, `""` and `True` are handled differently.

## Pass rule

The automated tests pass, the caller's list is unchanged, the report is deterministic, invalid rows are rejected with the required exception type, and the explanation distinguishes presence, zero and emptiness. Copying the solution without the explanation does not meet the standard.

Run:

```bash
python -m unittest discover -s assessments/A-003 -v
```

The tests import `solution.py`; keep the learner-facing starter incomplete until the attempt is finished.
