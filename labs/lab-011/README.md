# LAB-011 — Functions and decomposition

**Day:** DAY-011 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Split a long transaction script into add_transaction, summarize and format_amount. Give each function typed parameters and return values. Test each function independently.

## Independent extension

Refactor a function that both changes a global list and returns a value. Pass the list as an explicit input or return a new value instead, then explain the trade-off.

## Acceptance

Test each function with valid, boundary and invalid arguments. Add a test that calls the same function twice with the same input and verifies the same output. Introduce a shared global counter, demonstrate test interference, then remove it.
- Add at least one test of your own.
- Save the test output and explain one failure and its correction.

Run: python -m unittest discover -s labs/lab-011 -v.
