# LAB-007 — Debugging routines and safe secret handling

**Day:** DAY-007 · **Assessment:** A-001

## Task

Debug a deliberately wrong total function. Add a breakpoint, inspect the input and intermediate result, correct the defect, then load a demo configuration value from an environment variable without printing it.

## Independent extension

Diagnose a script that works in one terminal but fails in another because a required environment variable is absent. Add a safe missing-configuration message and a repository scan that catches a fake credential.

## Acceptance

Reproduce the environment mismatch, confirm the fix in both shells, run the unit tests and scan a clean repository. Confirm the scan detects a deliberately fake token pattern.
- The solution is your own attempt before you inspect solution.py.
- Add one extra test and record the command output.

Run: python -m unittest discover -s labs/lab-007 -v.
