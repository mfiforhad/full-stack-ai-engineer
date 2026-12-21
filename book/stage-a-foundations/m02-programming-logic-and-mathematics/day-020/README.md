---
day_id: DAY-020
title: "Module gate - programming logic and mathematics"
stage: A
module: 2
mandatory_disciplines: ["D-003","D-016"]
prerequisites: ["DAY-012","DAY-015","DAY-017","DAY-019"]
lesson_type: assessment
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-020"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Completes P-001:M-01 (CLI finance logic with decimal money and summary math)."
transfer_from: "Prior build: DAY-012, DAY-015, DAY-017, DAY-019"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "Which four checks does this gate run?"
  - "How do you prove money precision?"
  - "What is the first sign of a logic defect?"
integration_checkpoint: "Commit the P-001:M-01 deliverable; M03 packages it."
failure_experiment: "Remove the rounding policy and show which gate check fails."
---

# DAY-020 — Module gate: programming logic and mathematics

## Purpose

This is an individual practical assessment. It checks whether you can build and explain a small, correct transaction-logic component. You may use your notes, but you must complete the unseen changes yourself and explain the decisions.

## Competencies

You must demonstrate:
- Correct variable types and validation.
- Conditions and loops with boundary tests.
- Small functions with explicit inputs and outputs.
- Preconditions, postconditions and invariants.
- Collection aggregation and a simple algorithm.
- Percentage calculations, Decimal money and a stated rounding policy.
- Mean, median and variance with correct interpretation.

## Gate sequence

```mermaid
flowchart TD
    A["Receive unseen transaction dataset"] --> B["Validate fields and types"]
    B --> C["Filter and aggregate records"]
    C --> D["Calculate fee and rounded money values"]
    D --> E["Calculate statistical summaries"]
    E --> F["Run tests and hand-check selected outputs"]
    F --> G["Explain edge cases and design choices"]
    G --> H{"All critical criteria met?"}
    H -->|Yes| I["Record gate evidence"]
    H -->|No| J["Targeted practice and retest"]
```

## Candidate task

Given an unseen set of transaction records:
1. Validate each record and reject malformed values.
2. Filter records by a threshold and calculate category totals.
3. Calculate a percentage fee using the supplied rounding policy.
4. Calculate mean, median and population variance for the specified amount field.
5. Add tests for empty input, one record, ties, negative values and half-cent boundaries.
6. Explain one invariant and show how a test protects it.

The assessor should vary the data and include at least one boundary case not shown in your guided examples.

## Evidence to submit

- Source code and tests.
- A clean test-run command and output.
- Hand calculations for selected outputs.
- A note naming the currency and rounding policy.
- A trace showing where a planted defect first changes the result.
- A short explanation of the algorithm's behaviour when n is zero or exceeds the input length.

## Pass and retest

Assessment A-002 contains the detailed rubric. Passing requires correct results and a clear explanation; memorized definitions alone are insufficient. A critical failure requires targeted practice and a fresh retest with a different dataset. Do not claim this module is passed until the assessor records the evidence.

## Transfer to P-001

Commit the M02 deliverable: CLI finance logic with exact money handling and summary calculations. P-001:M-02 will package and validate the logic, so the next build must preserve these correctness properties.

**Review state:** drafted; assessment and human review still required.
