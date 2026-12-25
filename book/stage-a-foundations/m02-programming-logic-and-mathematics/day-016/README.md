---
day_id: DAY-016
title: "Percentages, rates and rounding"
stage: A
module: 2
mandatory_disciplines: ["D-003"]
prerequisites: ["DAY-009"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-016"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Gives P-001 correct tax and discount math."
transfer_from: "Prior build: DAY-009"
transfer_to: "DAY-017 - Decimal money and precision"
recall_prompts:
  - "Why does 0.1 + 0.2 differ from 0.3?"
  - "When do you round?"
  - "How do percentage and rate differ?"
integration_checkpoint: "Commit the rate functions; DAY-017 replaces float money with Decimal."
failure_experiment: "Show that 0.1 + 0.2 != 0.3 and explain the representation error."
---

# DAY-016 — Percentages, rates and rounding

## Percentages are ratios

A percentage is a ratio out of 100. A 15% rate can be written as 15/100 or 0.15. To calculate a 15% fee on 2,000 cents, multiply 2,000 by 0.15. The arithmetic is simple; the important engineering decision is when and how to round.

## Outcomes

You will calculate a percentage and a rate, state a rounding rule, and explain why binary floating-point values are not exact decimal fractions in general.

## Guided examples

A 10% discount on 1,500 cents is 150 cents, so the discounted amount is 1,350 cents. A 7.5% fee on 1,500 cents is 112.5 cents before rounding. The final result depends on the currency's minor unit and the chosen rounding policy.

```mermaid
flowchart TD
    A["Amount and percentage rate"] --> B["Convert percentage to a ratio"]
    B --> C["Multiply to get unrounded result"]
    C --> D["Apply the stated rounding policy"]
    D --> E["Record the rounded result and policy"]
```

Do not round every intermediate step automatically. Repeated rounding can create a different result from rounding once at the end. The correct policy depends on the business rule and applicable accounting requirements.

## Floating-point experiment

Run:

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

Many decimal fractions have no exact finite representation in binary floating point. The computer stores a nearby representable value. This is expected behaviour, not a Python bug. It is one reason not to use `float` as the default representation for money.

## Guided build

Complete `apply_rate` and `percent_of` in the starter. Use `Decimal` constructed from strings so the exercise does not introduce a new binary approximation. Accept a rounding mode explicitly and quantize to the requested number of decimal places.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the formula, rounding mode and rounding point are explicit.
- Normal, invalid and boundary values produce results that match a hand calculation.


Calculate a discount and a fee for 0%, 100%, 7.5% and a repeating fraction. Write down the unrounded result, the chosen rounding mode and the final result. Add tests for negative amounts only if your stated business rule allows them; otherwise reject them.

## Failure experiment and transfer

Change the rounding mode and observe which boundary values change. Explain why the code must make the policy visible rather than relying on an unexplained default. Complete LAB-016. DAY-017 will turn these rules into a dedicated money type using `Decimal`.

## Official references

- [Python `decimal`](https://docs.python.org/3/library/decimal.html)
- [Python floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Percentages, rates and rounding

This lesson advances the M02 programming-logic sequence and prepares the learner to apply numeric reasoning in P-001. Work through the small example first; then implement the idea with tests and a hand calculation.

## Measurable learning outcomes

- Compute percentages and rates correctly
- Choose a rounding rule deliberately
- Explain why binary floating point misrepresents money

## Prerequisites

Complete DAY-009 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| percentage | A ratio expressed out of one hundred. | A dimensionless proportion multiplied by 100 for display. |
| rate | A quantity compared with a reference amount. | A ratio used as a multiplier or per-unit measure. |
| rounding | Choosing a nearby representable amount. | Applying a specified rule to reduce numeric precision. |
| binary floating point | A computer number format using powers of two. | A finite binary representation that approximates many real and decimal values. |

## First-principles explanation

A percentage expresses a ratio out of one hundred. To calculate a percentage of an amount, convert the percentage into a ratio by dividing it by one hundred, then multiply. A rate can also represent a fee or tax applied to a base amount. The calculation may produce more fractional digits than the currency supports, so the program needs an explicit rounding policy. Rounding too early at each intermediate step can change the final result. Binary floating-point numbers store values using powers of two, so many decimal fractions such as one tenth cannot be represented exactly. The displayed result may look familiar while the stored value is slightly different. For financial calculations, use a representation and policy designed for decimal values, such as Decimal, and make the rounding mode and rounding point part of the business rule.


The base amount is the quantity to which a rate is applied. A percentage divides a numerator by a denominator of one hundred; percentage points describe the direct difference between two percentage values and are not the same as a relative percent change. Fees, taxes and discounts may have different rounding rules. Binary floating point stores a nearby representable value for many decimal fractions, while Decimal is designed for decimal arithmetic. Quantization chooses a fixed exponent, and the rounding mode determines how halfway values are resolved. Rounding stage matters: rounding each line item can differ from rounding only the final total. Record the base, rate, units, precision, mode and point of rounding so another person can reproduce the result.

## Visual model

```mermaid
flowchart TD
    A["Amount and percentage"] --> B["Convert percentage to ratio"]
    B --> C["Calculate unrounded value"]
    C --> D["Apply explicit rounding rule"]
    D --> E["Record result and policy"]
```

## Small example

```python
print(0.1 + 0.2 == 0.3)
# Expected output: False
```

**Expected output**

```text
False
```

## Learning plan

| Time | Activity | Evidence |
|---|---|---|
| 30 min | Recall prerequisite concepts | Three written predictions |
| 60 min | Work through the small example | Command and observed output |
| 90 min | Guided implementation | Working functions |
| 90 min | Independent challenge | Tests and acceptance evidence |
| 30 min | Review and explain-back | Learning note |

## Guided implementation

1. Calculate a discount and fee by hand before using Python.
2. Implement apply_rate and percent_of with Decimal inputs.
3. Test 0%, 100%, repeating fractions and the selected rounding mode.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the formula, rounding mode and rounding point are explicit.
- Normal, invalid and boundary values produce results that match a hand calculation.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand calculation | A rounding or dataset assumption was skipped | Record the exact inputs and policy | Recalculate the same case |
| A result looks plausible but is wrong | Only the final output was checked | Compare intermediate values | Find the first mismatch |
| Empty input causes a crash | No empty-input policy was defined | Raise a clear exception or return a documented result | Add an empty-input test |

## Retrieval and explain-back

- How do you convert a percentage into a multiplier?
- Why can 0.1 + 0.2 differ from 0.3?
- When should a rounding policy be applied?

## Completion criteria

- [ ] I can explain the concept in my own words.
- [ ] I completed the guided implementation.
- [ ] I met the independent challenge acceptance criteria.
- [ ] I tested normal, invalid and boundary inputs.
- [ ] I recorded a failure, hypothesis, correction and regression result.

## Assessment evidence

**Assessment package:** A-002


**Pass rule:** all stated outcomes must have observable evidence, and the normal, invalid and boundary tests must pass. A copied solution or screenshot alone is not sufficient; the learner must explain the result and adapt it to a changed input.

## Project connection

P-001 and P-001:M-01 — Gives P-001 correct tax and discount math.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Gives P-001 correct tax and discount math.

**transfer_from:** Prior build: DAY-009

**transfer_to:** DAY-017 - Decimal money and precision

**recall_prompts:**
- Why does 0.1 + 0.2 differ from 0.3?
- When do you round?
- How do percentage and rate differ?

**integration_checkpoint:** Commit the rate functions; DAY-017 replaces float money with Decimal.

**failure_experiment:** Show that 0.1 + 0.2 != 0.3 and explain the representation error.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-016 practice"
```
