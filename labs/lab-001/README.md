# LAB-001 — How a computer runs a program

**Day:** DAY-001  
**Module:** M01  
**Assessment evidence:** A-001

## Problem

Create a four-stage execution trace and a small diagnostic program that distinguishes a missing file, an empty file, and a file that exceeds a chosen size limit.

## Learner task

1. Read the task and starter file before opening the solution.
2. Implement the TODOs using only concepts introduced by this day.
3. Add at least one test beyond the supplied cases.
4. Run the tests and save the output with your learning notes.
5. Explain one failure you caused deliberately and how you restored the working version.

## Independent extension

Given a CSV-summing script, predict the failing layer for a missing file, an empty file and a file larger than the configured limit before running it.

## Run

```bash
python -m unittest discover -s labs/lab-001 -v
```

For LAB-003, the integration test invokes Bash. Run it in Git Bash, WSL or a Bash shell.

The starter and solution are separate. Attempt the starter first; the solution is for comparison after your own attempt.
