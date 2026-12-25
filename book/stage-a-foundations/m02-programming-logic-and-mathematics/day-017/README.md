---
day_id: DAY-017
title: "Decimal money and precision"
stage: A
module: 2
mandatory_disciplines: ["D-003"]
prerequisites: ["DAY-016"]
lesson_type: introduction
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-017"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Makes P-001:M-01 totals exact to the cent."
transfer_from: "Prior build: DAY-016"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "Why use Decimal for money?"
  - "What is bankers rounding?"
  - "Where can a float sneak into a total?"
integration_checkpoint: "Commit the money type; DAY-019 reviews the maths."
failure_experiment: "Mix a float into a Decimal sum and show the type error or silent precision loss."
---

# DAY-017 — Decimal money and precision

## Why money needs an explicit representation

Money has a currency and a precision rule. A binary floating-point number is designed for approximate real-number calculations, not exact decimal accounting. Python's `Decimal` type supports decimal arithmetic and explicit rounding. Create a Decimal from a string such as `Decimal("12.30")`, not from a float such as `Decimal(12.30)`.

## Outcomes

You will represent an amount with `Decimal`, apply a rounding rule, reject accidental float input, and test cent and half-cent boundaries.

## The money pipeline

```mermaid
flowchart TD
    A["Receive amount as decimal text"] --> B["Parse into Decimal"]
    B --> C["Validate currency and allowed range"]
    C --> D["Calculate using Decimal values"]
    D --> E["Quantize using explicit rounding policy"]
    E --> F["Format for display"]
```

A currency code is not decoration. Different currencies can have different minor-unit conventions. This lesson's exercise uses two decimal places as a stated teaching assumption; do not generalize it to every currency.

## Guided build

Complete `make_money` and `add_money`:
- Parse a string into `Decimal`.
- Reject float inputs.
- Quantize to two decimal places using `ROUND_HALF_EVEN` (often called banker's rounding).
- Reject adding values with different currency codes.

The code is intentionally small; a production money library must also define currency metadata, conversion rules, persistence and validation boundaries.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: money values are constructed from text and rounded by an explicit policy.
- Tests cover exact cents, half-cent ties, large values and currency mismatch.


Test exact cents, half-cent boundaries, a large amount and an attempt to add two different currencies. Search the code for any conversion from float to Decimal and explain why it is unsafe.

## Failure experiment

Try `Decimal(0.1)` and compare it with `Decimal("0.1")`. Inspect the difference. Then mix a float and Decimal in arithmetic and observe the type error. Restore string-based construction and keep the regression test.

## Deliverable and transfer

Complete LAB-017 with a money implementation, boundary tests and a short float-audit note. DAY-019 will use this representation when checking financial summaries.

## Official references

- [Python `decimal` — exact decimal arithmetic](https://docs.python.org/3/library/decimal.html)
- [Python `Decimal.quantize`](https://docs.python.org/3/library/decimal.html#decimal.Decimal.quantize)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Decimal money and precision

This lesson advances the M02 programming-logic sequence and prepares the learner to apply numeric reasoning in P-001. Work through the small example first; then implement the idea with tests and a hand calculation.

## Measurable learning outcomes

- Represent money with Decimal and a currency
- Apply a stated rounding policy consistently
- Avoid mixing float and Decimal

## Prerequisites

Complete DAY-016 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| decimal | A number represented with base-ten arithmetic rules. | Python's Decimal type for decimal floating-point arithmetic. |
| currency | The unit in which money is expressed. | A standardized monetary unit identified by a currency code. |
| bankers rounding | A rounding rule that chooses the nearest even last digit on ties. | ROUND_HALF_EVEN, which resolves exact halfway cases toward an even retained digit. |
| rounding policy | The rule that determines how fractions are rounded. | A declared choice of rounding mode, precision and rounding point. |

## First-principles explanation

Decimal is a Python type for decimal arithmetic. It is useful when the decimal representation of a value matters, as it often does for money. Construct Decimal values from strings such as "12.30"; constructing from a float carries the float's binary approximation into the Decimal value. A money amount also needs a currency code because the same numeric value in two currencies is not the same amount. Quantize reduces a Decimal to a specified exponent, often two decimal places for a currency that uses hundredths. The rounding mode determines how exact halfway cases are handled. ROUND_HALF_EVEN selects the nearest value and resolves ties toward an even final retained digit. Currency minor-unit rules vary, so two decimal places are only the explicit assumption for this exercise. A real financial system must define currency metadata and conversion rules too.


Decimal arithmetic uses a context that controls precision, rounding and signal behaviour. A Decimal contains a sign, coefficient and exponent; quantize changes the exponent to a chosen scale. Money also needs a currency code and a minor-unit rule. This lesson uses two decimal places as a simple exercise assumption, not a universal currency rule. Constructing from text preserves the written decimal value; constructing from a float can import a binary approximation. Currency conversion is a separate operation requiring an exchange rate, timestamp, source and rounding policy. A production system must not add unlike currencies just because both values are represented by Decimal. Validate the currency and the amount at the boundary.

## Visual model

```mermaid
flowchart TD
    A["Read decimal text and currency"] --> B["Construct Decimal"]
    B --> C["Validate currency"]
    C --> D["Calculate with Decimal"]
    D --> E["Quantize with stated rounding"]
    E --> F["Format amount"]
```

## Small example

```python
from decimal import Decimal
print(Decimal("0.10") + Decimal("0.20"))
# Expected output: 0.30
```

**Expected output**

```text
0.30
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

1. Create money from decimal text and a currency code.
2. Quantize to the stated minor unit using ROUND_HALF_EVEN.
3. Reject float input and reject adding values with different currencies.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: money values are constructed from text and rounded by an explicit policy.
- Tests cover exact cents, half-cent ties, large values and currency mismatch.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand calculation | A rounding or dataset assumption was skipped | Record the exact inputs and policy | Recalculate the same case |
| A result looks plausible but is wrong | Only the final output was checked | Compare intermediate values | Find the first mismatch |
| Empty input causes a crash | No empty-input policy was defined | Raise a clear exception or return a documented result | Add an empty-input test |

## Retrieval and explain-back

- Why construct Decimal from a string?
- What does quantize do?
- How does ROUND_HALF_EVEN handle a tie?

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

P-001 and P-001:M-01 — Makes P-001:M-01 totals exact to the cent.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Makes P-001:M-01 totals exact to the cent.

**transfer_from:** Prior build: DAY-016

**transfer_to:** DAY-020 - Module gate - programming logic and mathematics

**recall_prompts:**
- Why use Decimal for money?
- What is bankers rounding?
- Where can a float sneak into a total?

**integration_checkpoint:** Commit the money type; DAY-019 reviews the maths.

**failure_experiment:** Mix a float into a Decimal sum and show the type error or silent precision loss.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-017 practice"
```
