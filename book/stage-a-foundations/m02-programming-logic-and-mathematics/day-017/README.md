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

Test exact cents, half-cent boundaries, a large amount and an attempt to add two different currencies. Search the code for any conversion from float to Decimal and explain why it is unsafe.

## Failure experiment

Try `Decimal(0.1)` and compare it with `Decimal("0.1")`. Inspect the difference. Then mix a float and Decimal in arithmetic and observe the type error. Restore string-based construction and keep the regression test.

## Deliverable and transfer

Complete LAB-017 with a money implementation, boundary tests and a short float-audit note. DAY-019 will use this representation when checking financial summaries.

## Official references

- [Python `decimal` — exact decimal arithmetic](https://docs.python.org/3/library/decimal.html)
- [Python `Decimal.quantize`](https://docs.python.org/3/library/decimal.html#decimal.Decimal.quantize)

**Review state:** drafted; technical and pedagogical review still required.
