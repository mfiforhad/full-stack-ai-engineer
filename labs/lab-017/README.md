# LAB-017 — Decimal money and precision

**Day:** DAY-017 · **Project:** P-001:M-01 · **Assessment:** A-002

## Task

Implement a money helper that accepts Decimal values and a three-letter currency code, applies the stated rounding policy and rejects float inputs. Test exact cents and half-cent boundaries.

## Independent extension

Audit the earlier finance functions for float money. Replace every occurrence with Decimal or integer minor units and justify the representation choice for each field.

## Acceptance

Test exact cents, half-cent boundaries, large amounts and mixed currencies. Try adding a float to Decimal and explain why the operation is rejected or unsafe.
- Include a hand calculation with units.
- Add one boundary test and save the test output.

Run: python -m unittest discover -s labs/lab-017 -v.
