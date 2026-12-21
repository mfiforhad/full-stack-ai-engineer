---
day_id: DAY-015
title: "Algorithms and step-by-step reasoning"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-014"]
lesson_type: introduction
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-015"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Adds ranked spending views to P-001."
transfer_from: "Prior build: DAY-014"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "Why write pseudocode first?"
  - "What is a rough cost estimate?"
  - "Which boundary breaks a top-n function?"
integration_checkpoint: "Commit the algorithm; DAY-020's gate checks edge-case coverage."
failure_experiment: "Use a comparison that ignores ties and show the wrong output; fix it and add a test."
---

# DAY-015 — Algorithms and step-by-step reasoning

## Plan the steps before writing code

An algorithm is a clear sequence of steps for solving a problem. Pseudocode lets you describe those steps without worrying about Python syntax. A trace checks the algorithm on a small example before you implement it.

## Outcomes

You will write pseudocode, trace an algorithm by hand, implement it, and compare simple approaches using a rough count of work.

## Example: choose the largest transactions

Pseudocode:

```text
make an empty result list
repeat until n results have been selected or no records remain:
    find the largest remaining amount
    add that record to the result
    remove it from the remaining records
return the result
```

This simple repeated-selection approach is easy to understand, but searching for the largest remaining item repeatedly can take more work as the input grows. Sorting once and taking the first n items is often simpler for a general-purpose implementation.

```mermaid
flowchart TD
    A["Receive records and n"] --> B{"Is n greater than zero?"}
    B -->|No| C["Return empty list"]
    B -->|Yes| D["Sort records by amount descending"]
    D --> E["Select first n records"]
    E --> F["Return selected records"]
```

## Guided build

Complete `top_n_by_amount(records, n)` in `starter/main.py`. Return a new list ordered from largest amount to smallest. If two records have the same amount, preserve their original order. If n is zero or negative, return an empty list. If n is larger than the number of records, return all records.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: results are ordered largest first and ties preserve their input order.
- The source list is unchanged and n=0 or negative n returns an empty result.


Compare your solution with a repeated-maximum algorithm on a small list. Count comparisons or describe the dominant operations. You do not need advanced mathematical notation yet; explain why repeatedly searching the remaining list becomes more expensive as the list grows.

## Failure experiment

Change the sort key so that ties are ignored or the order is reversed. Use two equal-amount records to expose the defect. Restore stable tie behaviour and add a regression test.

## Deliverable and transfer

Complete LAB-015 with pseudocode, a hand trace, implementation and tests for ties, n=0, n greater than list length and negative amounts. DAY-020 will include edge-case reasoning in the M02 gate.

## Official references

- [Python sorting techniques](https://docs.python.org/3/howto/sorting.html)
- [Python `sorted`](https://docs.python.org/3/library/functions.html#sorted)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Algorithms and step-by-step reasoning

This lesson advances the M02 programming-logic sequence. It reuses the earlier transaction model and prepares the next lesson or integration checkpoint. Work through the small example first; then implement the idea with your own tests.

## Measurable learning outcomes

- Write clear pseudocode that lists algorithm steps before implementation
- Reason about an algorithm's steps and rough cost
- Translate pseudocode into tested code

## Prerequisites

Complete DAY-014 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| algorithm | A repeatable set of steps for a problem. | A finite procedure that maps inputs to outputs. |
| pseudocode | A plain-language outline of an algorithm. | An informal, language-independent representation of computational steps. |
| trace | A record of values as a program runs. | A stepwise account of execution and intermediate state. |
| complexity intuition | A rough sense of how work grows with input size. | Qualitative reasoning about time or space growth as input size changes. |

## First-principles explanation

An algorithm is a finite sequence of steps that solves a problem. Pseudocode describes those steps in ordinary language before the programmer commits to a particular syntax. A trace applies the steps to a small input and records the intermediate state. For ranking transactions, the task must define what happens when two records have the same amount, when n is zero, and when n is larger than the number of records. Sorting the records and selecting the first n is a clear approach. A stable sort preserves the original order of records that have equal keys, which makes tie behaviour predictable. Complexity intuition asks how the amount of work grows as the input becomes larger. A single timing measurement is not a proof because machine load, caching and input shape can affect the time.


An algorithm must define its behaviour for every allowed input, including ties and empty data. Sorting orders records according to a key or comparator. A stable sort preserves the relative order of equal-key records. Selecting a slice after sorting gives a simple top-n result. Complexity describes how work or memory grows with input size: sorting comparison algorithms commonly scale around n log n, while repeatedly searching the remaining list for a maximum can require quadratic work. These are growth patterns, not a promise about exact seconds. Benchmarks are affected by hardware, caching, interpreter overhead and input distribution. Use pseudocode and a hand trace to establish correctness before comparing approaches.

## Visual model

```mermaid
flowchart TD
    A["Receive records and n"] --> B{"Is n positive?"}
    B -->|No| C["Return empty result"]
    B -->|Yes| D["Sort by amount descending"]
    D --> E["Take first n records"]
    E --> F["Return stable ranking"]
```

## Small example

```python
records = [100, 300, 200]
print(sorted(records, reverse=True)[:2])
# Expected output: [300, 200]
```

**Expected output**

```text
[300, 200]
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

1. Write pseudocode for selecting the largest n amounts.
2. Implement a stable descending sort and handle n at the boundaries.
3. Test ties, zero, negative n and n greater than the list length.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: results are ordered largest first and ties preserve their input order.
- The source list is unchanged and n=0 or negative n returns an empty result.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand trace | A step or assumption was skipped | Record intermediate values | Repeat the same input |
| A test depends on a previous test | Shared mutable state | Pass values explicitly or return new values | Run tests in a different order |
| Boundary input behaves unexpectedly | The rule was not defined precisely | State the inclusive/exclusive or empty-input rule | Add a boundary test |

## Retrieval and explain-back

- Why write pseudocode before code?
- What does a stable sort do with equal keys?
- Why is one timing measurement not enough to prove complexity?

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

P-001 and P-001:M-01 — Adds ranked spending views to P-001.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Adds ranked spending views to P-001.

**transfer_from:** Prior build: DAY-014

**transfer_to:** DAY-020 - Module gate - programming logic and mathematics

**recall_prompts:**
- Why write pseudocode first?
- What is a rough cost estimate?
- Which boundary breaks a top-n function?

**integration_checkpoint:** Commit the algorithm; DAY-020's gate checks edge-case coverage.

**failure_experiment:** Use a comparison that ignores ties and show the wrong output; fix it and add a test.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-015 practice"
```
