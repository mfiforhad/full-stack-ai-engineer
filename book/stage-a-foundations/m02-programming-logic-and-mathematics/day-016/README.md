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

Calculate a discount and a fee for 0%, 100%, 7.5% and a repeating fraction. Write down the unrounded result, the chosen rounding mode and the final result. Add tests for negative amounts only if your stated business rule allows them; otherwise reject them.

## Failure experiment and transfer

Change the rounding mode and observe which boundary values change. Explain why the code must make the policy visible rather than relying on an unexplained default. Complete LAB-016. DAY-017 will turn these rules into a dedicated money type using `Decimal`.

## Official references

- [Python `decimal`](https://docs.python.org/3/library/decimal.html)
- [Python floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html)

**Review state:** drafted; technical and pedagogical review still required.
