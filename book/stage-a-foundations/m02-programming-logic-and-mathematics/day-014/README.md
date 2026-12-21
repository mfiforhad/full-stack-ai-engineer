---
day_id: DAY-014
title: "Review and integration - programming logic"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-012","DAY-013"]
lesson_type: review
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-014"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Proves the P-001 logic pipeline is correct before packaging."
transfer_from: "Prior build: DAY-012, DAY-013"
transfer_to: "DAY-015 - Algorithms and step-by-step reasoning"
recall_prompts:
  - "Where do you look first when a total is wrong?"
  - "What does a trace record at each boundary?"
  - "How does decomposition affect testability?"
integration_checkpoint: "Commit the integrated program; DAY-015 generalises the trace into an algorithm."
failure_experiment: "Reverse two function calls and show how the trace reveals the wrong order."
---

# DAY-014 — Review and integration: programming logic

## Put the pieces together

You have worked with types, conditions, loops, functions, contracts and collections. Today you will trace how those pieces work together. The goal is not to add a new language feature; it is to find where a wrong result first appears.

## Outcomes

You will trace data across function boundaries, explain a decomposition choice, and locate a defect by comparing actual intermediate values with expected values.

## A small transaction pipeline

```mermaid
flowchart TD
    A["Raw transaction records"] --> B["Validate each record"]
    B --> C["Filter by requested rule"]
    C --> D["Group by category"]
    D --> E["Calculate totals"]
    E --> F["Format a report"]
```

A trace table records the value entering and leaving each step. If the final total is wrong, the first step whose output differs from your hand calculation is the best place to investigate.

## Guided review

Use the solution functions from DAY-009 through DAY-013. Create a small input with three records, including two in the same category. Calculate the expected result by hand. Then run each function in order and record its input and output.

| Step | Input | Expected output | Actual output |
|---|---|---|---|
| Validate | Raw records | All valid | Fill in |
| Filter | Valid records | Matching records | Fill in |
| Group | Matching records | Category groups | Fill in |
| Total | Category groups | Exact cents totals | Fill in |

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the integrated result matches the hand calculation for normal and empty input.
- A planted defect is traced to the earliest incorrect function output and prevented by a regression test.


The final report shows a total that is 100 cents too high. You are given a trace with one incorrect intermediate value. Find the earliest incorrect function output, explain why it is wrong, correct it and add a regression test.

## Failure experiment

Reverse the order of filtering and aggregation in a copy of your pipeline. Use an input where the order changes the result. Explain why order matters and restore the intended sequence.

## Deliverable and transfer

Complete LAB-014 with a hand trace, integrated program output, one located defect and its regression test. DAY-015 will use the same trace-first habit to design an algorithm before writing code.

## Official references

- [Python tutorial: Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python `unittest`](https://docs.python.org/3/library/unittest.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Review and integration - programming logic

This lesson advances the M02 programming-logic sequence. It reuses the earlier transaction model and prepares the next lesson or integration checkpoint. Work through the small example first; then implement the idea with your own tests.

## Measurable learning outcomes

- Trace a multi-function program from input to output
- Explain a decomposition choice and its trade-off
- Find the earliest point where a wrong result appears

## Prerequisites

Complete DAY-012, DAY-013 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| algorithm | A repeatable set of steps for a problem. | A finite procedure that maps inputs to outputs. |
| trace | A record of values as a program runs. | A stepwise account of execution and intermediate state. |
| decomposition | Splitting a large task into smaller parts. | Separating a problem into components with clear responsibilities. |

| integration | Combining several steps into one working flow. | A system-level check that validates components and their data contracts together. |

## First-principles explanation

An integrated program is a sequence of smaller operations that pass data from one step to the next. Each function should have a clear input and output so that the result can be checked at each boundary. A trace records those intermediate values. When the final report is wrong, comparing the trace with a hand calculation helps find the first incorrect step. The first mismatch is usually more useful than staring at the final output because later functions may only be carrying an earlier mistake forward. The order of operations also matters. Filtering before aggregation produces a different result from aggregating every record and filtering the totals afterward. Integration review therefore checks both the correctness of each function and the order in which the functions are connected. Tests should include empty input and malformed records, not only a successful example.


An integration pipeline connects components through data contracts. Each boundary should make clear what shape of data it receives and what it returns. Intermediate values let you trace how input becomes output. If a report is wrong, compare expected and actual values at each boundary and find the first mismatch. Later steps may simply propagate an earlier defect. The order of operations is part of the algorithm: filtering before aggregation is not always equivalent to filtering an already aggregated result. Fixtures make test inputs repeatable; regression tests protect a correction from being lost in a later change. Integration review therefore checks individual functions, their contracts, their order and the complete data flow.

## Visual model

```mermaid
flowchart TD
    A["Input records"] --> B["Validate"]
    B --> C["Filter"]
    C --> D["Group"]
    D --> E["Aggregate"]
    E --> F["Format report"]
    F --> G["Compare with hand trace"]
```

## Small example

```python
records = [{"amount": 4}, {"amount": 6}]
print(sum(row["amount"] for row in records))
# Expected output: 10
```

**Expected output**

```text
10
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

1. Select a small dataset and calculate the expected result by hand.
2. Run each function in order and record its input and output.
3. Compare the first mismatching value, fix the responsible step and add a regression test.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the integrated result matches the hand calculation for normal and empty input.
- A planted defect is traced to the earliest incorrect function output and prevented by a regression test.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand trace | A step or assumption was skipped | Record intermediate values | Repeat the same input |
| A test depends on a previous test | Shared mutable state | Pass values explicitly or return new values | Run tests in a different order |
| Boundary input behaves unexpectedly | The rule was not defined precisely | State the inclusive/exclusive or empty-input rule | Add a boundary test |

## Retrieval and explain-back

- Where should you look first when a total is wrong?
- What does a trace record at each function boundary?
- Why can the order of filtering and aggregation change a result?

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

P-001 and P-001:M-01 — Proves the P-001 logic pipeline is correct before packaging.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Proves the P-001 logic pipeline is correct before packaging.

**transfer_from:** Prior build: DAY-012, DAY-013

**transfer_to:** DAY-015 - Algorithms and step-by-step reasoning

**recall_prompts:**
- Where do you look first when a total is wrong?
- What does a trace record at each boundary?
- How does decomposition affect testability?

**integration_checkpoint:** Commit the integrated program; DAY-015 generalises the trace into an algorithm.

**failure_experiment:** Reverse two function calls and show how the trace reveals the wrong order.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-014 practice"
```
