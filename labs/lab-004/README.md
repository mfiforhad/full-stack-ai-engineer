# LAB-004 — Rebuild a Python environment

**Day:** DAY-004 · **Assessment:** A-001

Create a virtual environment, record its interpreter and installed package versions, then rebuild in a second clean folder.

## Steps
1. Complete the functions in `starter.py`.
2. Create an environment with `python -m venv .venv`.
3. Activate it and record `python --version` and `python -m pip freeze --all`.
4. Save the exact package list to a lock snapshot and install from it in a second environment.
5. Compare the results and explain which machine details are not represented by the snapshot.

## Acceptance
- No global package installation is required for the exercise.
- A clean environment can be rebuilt from the recorded snapshot.
- The learner documents interpreter version, package list and platform.

Run: `python -m unittest discover -s labs/lab-004 -v`.
