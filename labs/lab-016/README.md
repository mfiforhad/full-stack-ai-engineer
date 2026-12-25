# LAB-016 — Percentages, rates and rounding

**Day:** DAY-016 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Compute a discount and a tax rate by hand, then compare float and Decimal results. Implement apply_rate and percent_of with an explicit rounding policy.

## Independent extension

Find a percentage calculation that rounds differently from the stated policy and fix it. Explain whether the difference comes from representation, formula or rounding stage.

## Acceptance

Test 0%, 100%, a repeating fraction and a negative amount. Compare the result with a hand calculation and verify the documented rounding stage.
- Include a hand calculation with units.
- Add one boundary test and save the test output.

Run: python -m unittest discover -s labs/lab-016 -v.
