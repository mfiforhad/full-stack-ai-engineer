# LAB-019 — Review and integration - mathematics

**Day:** DAY-019 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Recompute a monthly summary from the ledger by hand and compare with the program. Produce a review report covering precision, rates and statistics.

## Independent extension

Introduce a rounding regression, detect it from the report, and fix it. Explain which test should prevent the same defect from returning.

## Acceptance

Rerun all numeric tests after the fix and confirm no other figure changed. Change the rounding policy silently in a disposable branch and show which comparison catches it.
- Include a hand calculation and explain the dataset used.
- Add one test and save its output.

Run: python -m unittest discover -s labs/lab-019 -v.
