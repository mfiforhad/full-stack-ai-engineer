# LAB-013 — Collections, iteration and aggregation

**Day:** DAY-013 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Group transactions by category with a dictionary and compare the result with a list-based version. Implement functions that return new collections.

## Independent extension

Rewrite an aggregation that mutates its input so the input remains unchanged. Prove that with a test and explain which representation is easier to query.

## Acceptance

Test empty input, one category and several categories. Assert that the original list and dictionaries are unchanged. Mutate a list while iterating in a disposable example and record the skipped or repeated elements.
- Preserve the input collection.
- Add an extra test and save the test output.

Run: python -m unittest discover -s labs/lab-013 -v.
