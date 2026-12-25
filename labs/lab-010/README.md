# LAB-010 — Filter transactions and calculate a running balance

**Day:** DAY-010 · **Project:** P-001:M-01 · **Assessment:** A-002

Implement a filter and a running total for a list of transaction dictionaries.

## Tasks
1. Complete the starter functions.
2. Trace the accumulator for three amounts.
3. Test empty input, one item, all excluded and a threshold-equal amount.
4. Remove the progress step in a disposable loop and explain why it cannot terminate; stop the run safely.

## Acceptance
- Filtering returns a new list.
- The total starts at zero and is correct for an empty list.
- The input is not mutated.
- Tests cover normal and boundary behaviour.

Run: python -m unittest discover -s labs/lab-010 -v.
