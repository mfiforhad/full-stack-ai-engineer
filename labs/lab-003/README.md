# LAB-003 — Filter and sort a CSV report

**Day:** DAY-003 · **Assessment:** A-001

## Problem
Given a simple CSV file with the header id,amount,status, keep only rows whose status is paid, sort them by numeric amount and write a report.csv file. This exercise assumes simple comma-separated fields with no quoted commas; full CSV parsing is a later topic.

## Learner task
1. Read starter.py and the shell starter in the lesson package.
2. Implement a function that filters paid rows and sorts by amount.
3. Run the Bash pipeline on valid, no-match, malformed-header and missing-file inputs.
4. Explain the role of tail, awk, sort, redirection and exit status.

## Acceptance
- The header is retained.
- Only paid rows appear in the report.
- Rows are sorted numerically by amount.
- No matches produce a header-only report and a successful exit.
- Missing files and an unexpected header return non-zero.

Run: python -m unittest discover -s labs/lab-003 -v. The shell integration requires Bash (Git Bash or WSL on Windows).
