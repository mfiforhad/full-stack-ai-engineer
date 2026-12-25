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


## Context — the problem

**Canonical day-map title:** Module gate - programming logic and mathematics

This lesson advances the M02 programming-logic sequence and prepares the learner to apply numeric reasoning in P-001. Work through the small example first; then implement the idea with tests and a hand calculation.

## Measurable learning outcomes

- Demonstrate correct logic, edge cases, precision and statistics without assistance
- Defend every numeric policy choice
- Pass the M02 gate by solving an unseen task and defending each result

## Prerequisites

Complete DAY-012, DAY-015, DAY-017, DAY-019 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| correctness | Whether a result follows the rules of the problem. | Conformance to specified behaviour across valid and invalid inputs. |
| edge cases | Inputs near limits or unusual conditions. | Boundary inputs that test assumptions and branch behaviour. |
| precision | How finely a value is represented. | The number of meaningful digits or fractional places retained. |
| statistics | Methods for summarizing and reasoning about data. | A mathematical discipline for describing samples and populations. |

## First-principles explanation

A module gate checks whether a learner can use several ideas together without being guided through every step. A transaction program must validate its inputs, apply clear conditions, aggregate values correctly and preserve its invariants. Financial calculations need a stated representation and rounding policy. Statistical summaries need a defined dataset and an explanation of what each measure means. The assessor should provide an unseen dataset so the learner cannot pass only by repeating a memorized example. Evidence includes source code, tests, a clean test run, hand calculations and an explanation of edge cases. A gate is not passed merely because files exist or a script runs once. The pass rule must define which criteria are critical, what evidence is observable and how a failed criterion can be retested. This separates structural completion from demonstrated competence.


A competency gate is an assessment decision based on stated criteria and evidence. A rubric explains what counts as sufficient performance. An unseen dataset tests transfer: the learner must apply the idea rather than repeat the worked example. A pass rule identifies critical requirements and the threshold; a missing artifact or failed critical criterion should block a pass. Remediation targets the specific gap, and a retest uses a different case to check whether the skill has been learned. Evidence may include code, tests, hand calculations, a trace, a policy note and an oral explanation. The existence of files is only structural evidence; an assessor must still judge correctness, reasoning and independent performance.

## Visual model

```mermaid
flowchart TD
    A["Receive unseen dataset"] --> B["Validate and process records"]
    B --> C["Calculate money and statistics"]
    C --> D["Run tests and hand checks"]
    D --> E["Explain invariants and policies"]
    E --> F{"All critical criteria met?"}
    F -->|Yes| G["Record gate evidence"]
    F -->|No| H["Practice and retest"]
```

## Small example

```python
checks = {"logic": True, "money": True, "statistics": True}
print(all(checks.values()))
# Expected output: True
```

**Expected output**

```text
True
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

1. Read the gate rubric and identify the critical criteria.
2. Complete the unseen task without copying the reference solution.
3. Run tests, hand-check outputs and explain one invariant and one rounding decision.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: all critical competencies have observable evidence and tests pass on an unseen dataset.
- Missing evidence or a critical failure blocks the gate and triggers a targeted retest.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand calculation | A rounding or dataset assumption was skipped | Record the exact inputs and policy | Recalculate the same case |
| A result looks plausible but is wrong | Only the final output was checked | Compare intermediate values | Find the first mismatch |
| Empty input causes a crash | No empty-input policy was defined | Raise a clear exception or return a documented result | Add an empty-input test |

## Retrieval and explain-back

- Which competencies are checked by this gate?
- How do you prove that a money result follows the chosen policy?
- Why is file presence not the same as passing an assessment?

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

P-001 and P-001:M-01 — Completes P-001:M-01 (CLI finance logic with decimal money and summary math).

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Completes P-001:M-01 (CLI finance logic with decimal money and summary math).

**transfer_from:** Prior build: DAY-012, DAY-015, DAY-017, DAY-019

**transfer_to:** P-001:M-02 - Validated, tested, packaged Python module

**recall_prompts:**
- Which four checks does this gate run?
- How do you prove money precision?
- What is the first sign of a logic defect?

**integration_checkpoint:** Commit the P-001:M-01 deliverable; M03 packages it.

**failure_experiment:** Remove the rounding policy and show which gate check fails.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-020 practice"
```
