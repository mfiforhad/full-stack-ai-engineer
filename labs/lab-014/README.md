# LAB-014 — Review and integration - programming logic

**Day:** DAY-014 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Integrate the DAY-009 to DAY-013 functions into one small program. Record a trace for a sample input and identify the first function whose output differs from the hand calculation.

## Independent extension

Given a wrong total, locate the earliest function whose output diverges from the hand trace. Explain whether the defect is in data, a function contract or the order of operations.

## Acceptance

Re-run the trace on empty input and a boundary input. Confirm the program stops with a clear error for malformed data and does not silently change the source records.
- Preserve the input collection.
- Add an extra test and save the test output.

Run: python -m unittest discover -s labs/lab-014 -v.
