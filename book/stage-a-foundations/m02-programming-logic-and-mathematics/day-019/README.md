---
day_id: DAY-019
title: "Review and integration - mathematics"
stage: A
module: 2
mandatory_disciplines: ["D-003","D-016"]
prerequisites: ["DAY-017","DAY-018"]
lesson_type: review
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-019"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Validates P-001's financial summary end to end."
transfer_from: "Prior build: DAY-017, DAY-018"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "How do you check a reported total?"
  - "What is a numeric regression?"
  - "Which policy change affects every total?"
integration_checkpoint: "Commit the review; DAY-020's gate uses it as evidence."
failure_experiment: "Change the rounding policy silently and show how the review catches it."
---

# DAY-019 — Review and integration: mathematics

## Verify the number, not just the program

A program can run without an exception and still produce a wrong total. Financial and statistical outputs need independent checks. Today you will recompute a small example by hand, compare it with code, and identify the earliest point where a result becomes wrong.

## Outcomes

You will integrate rates, Decimal money and statistics, check a reported figure independently, and explain a numeric regression.

## Review workflow

```mermaid
flowchart TD
    A["Choose a small known dataset"] --> B["Calculate expected values by hand"]
    B --> C["Run the program"]
    C --> D["Compare each intermediate result"]
    D --> E{"First mismatch found?"}
    E -->|Yes| F["Inspect the responsible function and policy"]
    F --> G["Fix and add a regression test"]
    E -->|No| H["Record verified result and assumptions"]
    G --> C
```

Keep the dataset small enough to calculate manually. Record the currency, rate, rounding rule and whether a statistical variance is population or sample variance. A number without its assumptions is difficult to interpret.

## Guided build

Use the functions from DAY-016 through DAY-018 to produce a report containing:
- Original amount and calculated fee.
- Rounded amount under the selected policy.
- Mean and median of the sample amounts.
- Population variance, with units and interpretation.

Create a trace table showing the input and output of each calculation.

## Independent challenge

A report's total is 1 cent higher than the hand calculation. Check the source values, rate conversion, rounding point and formatting. Identify whether the error comes from calculation or display. Change one thing at a time and add a regression test that fails before the correction.

## Failure experiment

Change the rounding policy silently. Compare the result on a half-cent boundary and explain why the difference must be recorded as a business rule. Restore the declared policy.

## Deliverable and transfer

Complete LAB-019 with hand calculations, a comparison report, a detected regression and a test proving the correction. DAY-020 uses this evidence in the independent M02 gate.

## Official references

- [Python `decimal`](https://docs.python.org/3/library/decimal.html)
- [Python `statistics`](https://docs.python.org/3/library/statistics.html)

**Review state:** drafted; technical and pedagogical review still required.
