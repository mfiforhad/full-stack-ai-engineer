# LAB-012 — Logical reasoning and invariants

**Day:** DAY-012 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Annotate a transfer function with its precondition, postcondition and invariant. Add explicit validation and tests for each rule.

## Independent extension

Break one invariant on purpose, find the failing test, and decide whether the code or the stated invariant is wrong. Explain your decision.

## Acceptance

Test a valid transfer, zero amount, negative amount, insufficient funds and a transfer that would create a negative balance. Confirm the total is preserved for every valid transfer.
- Add at least one test of your own.
- Save the test output and explain one failure and its correction.

Run: python -m unittest discover -s labs/lab-012 -v.
