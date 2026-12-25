# LAB-018 — Basic probability and statistics

**Day:** DAY-018 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Compute mean and median for a small ledger by hand, then compare with code and a skewed dataset. Implement population variance and state what happens for empty input.

## Independent extension

Explain why mean and median disagree on a skewed ledger and which one you would report for a particular question. Mention what additional context you would inspect.

## Acceptance

Test a single value, all-equal values, a heavily skewed set and empty input. Divide by zero in a deliberately broken version, then replace the crash with an explicit empty-sample policy.
- Include a hand calculation and explain the dataset used.
- Add one test and save its output.

Run: python -m unittest discover -s labs/lab-018 -v.
