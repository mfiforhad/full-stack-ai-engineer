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

**Acceptance criteria**

- Acceptance criteria: every reported figure has a hand-checkable expected value and stated assumptions.
- The learner detects a rounding regression and proves the fix with a test.


A report's total is 1 cent higher than the hand calculation. Check the source values, rate conversion, rounding point and formatting. Identify whether the error comes from calculation or display. Change one thing at a time and add a regression test that fails before the correction.

## Failure experiment

Change the rounding policy silently. Compare the result on a half-cent boundary and explain why the difference must be recorded as a business rule. Restore the declared policy.

## Deliverable and transfer

Complete LAB-019 with hand calculations, a comparison report, a detected regression and a test proving the correction. DAY-020 uses this evidence in the independent M02 gate.

## Official references

- [Python `decimal`](https://docs.python.org/3/library/decimal.html)
- [Python `statistics`](https://docs.python.org/3/library/statistics.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Review and integration - mathematics

This lesson advances the M02 programming-logic sequence and prepares the learner to apply numeric reasoning in P-001. Work through the small example first; then implement the idea with tests and a hand calculation.

## Measurable learning outcomes

- Integrate money, rates, rounding and statistics in one review
- Check a reported figure against a hand calculation
- Explain a regression in a numeric result

## Prerequisites

Complete DAY-017, DAY-018 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| regression | A previously correct result becoming wrong after a change. | A defect introduced by a code or configuration change. |
| evaluation | Checking a result against a stated standard. | A systematic comparison of observed outcomes with expected criteria. |
| statistics | Methods for summarizing and reasoning about data. | A mathematical discipline for describing samples and populations. |

| numeric baseline | A known result used for comparison. | A deterministic expected output and input fixture used to detect later regressions. |

## First-principles explanation

A numeric report combines several calculations, and each calculation depends on assumptions. A money total depends on the input values and currency. A fee depends on the rate and the point at which rounding occurs. A statistical summary depends on which observations are included and whether the calculation describes a population or a sample. A numeric regression occurs when a code or configuration change makes a previously correct result wrong. To find it, calculate a small expected result independently, run the program, and compare intermediate values. The first mismatch identifies the earliest stage that needs investigation. Do not change several formulas at once because that hides which change fixed or broke the result. Keep the rounding policy and dataset assumptions visible, and add a regression test that protects the corrected behaviour.


A numeric baseline is a known result calculated from a known dataset and policy. A regression is a change that makes a previously correct result incorrect. Compare the current output with the baseline and inspect intermediate values before changing formulas. A tolerance may be appropriate for approximate measurements, but exact money comparisons should follow the declared currency and rounding rules. A deterministic fixture makes the test repeatable. Record the dataset, code change, rounding policy and expected output in the report. A hypothesis should predict which intermediate value will differ; the observed delta either supports or rejects it. A regression test then protects the corrected behaviour against later changes.

## Visual model

```mermaid
flowchart TD
    A["Choose known dataset"] --> B["Calculate expected values by hand"]
    B --> C["Run numeric pipeline"]
    C --> D["Compare intermediate results"]
    D --> E{"Mismatch?"}
    E -->|Yes| F["Find first incorrect step"]
    F --> G["Fix and add regression test"]
    E -->|No| H["Record verified assumptions"]
```

## Small example

```python
from decimal import Decimal
amounts = [Decimal("10.00"), Decimal("20.00")]
print(sum(amounts))
# Expected output: 30.00
```

**Expected output**

```text
30.00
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

1. Choose a small dataset and record the currency and rounding policy.
2. Run the rate, money and statistics calculations and compare them with hand values.
3. Introduce a rounding change in a disposable copy, detect it and add a regression test.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: every reported figure has a hand-checkable expected value and stated assumptions.
- The learner detects a rounding regression and proves the fix with a test.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand calculation | A rounding or dataset assumption was skipped | Record the exact inputs and policy | Recalculate the same case |
| A result looks plausible but is wrong | Only the final output was checked | Compare intermediate values | Find the first mismatch |
| Empty input causes a crash | No empty-input policy was defined | Raise a clear exception or return a documented result | Add an empty-input test |

## Retrieval and explain-back

- How can you independently check a reported total?
- What is a numeric regression?
- Which rounding-policy change can affect every report?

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

P-001 and P-001:M-01 — Validates P-001's financial summary end to end.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Validates P-001's financial summary end to end.

**transfer_from:** Prior build: DAY-017, DAY-018

**transfer_to:** DAY-020 - Module gate - programming logic and mathematics

**recall_prompts:**
- How do you check a reported total?
- What is a numeric regression?
- Which policy change affects every total?

**integration_checkpoint:** Commit the review; DAY-020's gate uses it as evidence.

**failure_experiment:** Change the rounding policy silently and show how the review catches it.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-019 practice"
```
