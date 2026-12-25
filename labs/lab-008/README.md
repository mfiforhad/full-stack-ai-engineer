# LAB-008 — Module gate - foundations

**Day:** DAY-008 · **Assessment:** A-001

## Task

Run the gate checklist against the P-001 starter: rebuild the environment, show the commit graph, debug one planted bug and clear the secret scan.

## Independent extension

Given a broken starter, find and fix setup, permission, Git and secret problems without a checklist. Write down the order you used and why.

## Acceptance

Verify the gate checklist end to end from a clean checkout. Remove one foundation, such as the lock snapshot, and confirm the correct check fails instead of reporting a false pass.
- Run the tests and save the output.
- Add one test of your own.
- Explain the failure experiment and the fix.

Run: python -m unittest discover -s labs/lab-008 -v.
