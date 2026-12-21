---
day_id: DAY-010
title: "Conditions and loops"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-009"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-010"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Lets P-001 filter and total transactions without silent infinite loops."
transfer_from: "Prior build: DAY-009"
transfer_to: "DAY-013 - Collections, iteration and aggregation"
recall_prompts:
  - "What guarantees a loop terminates?"
  - "How does an accumulator change across iterations?"
  - "Which branch is missed by an if without else?"
integration_checkpoint: "Commit the loop functions; DAY-013 aggregates with them."
failure_experiment: "Remove the loop's update step and observe the hang; explain why the guard alone is insufficient."
---

# DAY-010 — Conditions and loops

## Make decisions and repeat safely

A condition chooses which path a program follows. A loop repeats a block of work. A loop needs a clear stopping rule; otherwise it may run forever. An accumulator is a variable that stores a result as the loop processes each item.

## Outcomes

You will write conditions that cover the intended cases, use a loop with a clear stopping condition, and calculate a running total without changing the original list.

## Trace a loop

Imagine transaction amounts of 500, 250 and 125 cents. Start a balance at zero. Add one amount at a time:

| Step | Amount | Balance before | Balance after |
|---:|---:|---:|---:|
| 1 | 500 | 0 | 500 |
| 2 | 250 | 500 | 750 |
| 3 | 125 | 750 | 875 |

```mermaid
flowchart TD
    A["Start with index 0 and total 0"] --> B{"Are there items left?"}
    B -->|Yes| C["Read current amount"]
    C --> D["Add amount to total"]
    D --> E["Move index forward"]
    E --> B
    B -->|No| F["Return total"]
```

The loop progresses because the index changes. The condition alone does not guarantee termination; the loop body must make progress toward the stopping condition.

## Guided build

Complete two functions in `starter/main.py`:
- `filter_transactions` returns records whose amount is at least a requested minimum.
- `running_balance` adds the amounts in order and returns the final total.

Use integer cents. Do not mutate the original list. The solution tests cover empty input, one record, filtering and mixed values.

Run:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the filter returns a new list and includes values exactly equal to the threshold.
- The total for an empty list is zero; the input list remains unchanged.


Add a function that counts how many transactions are above a threshold. Test:
- An empty list.
- One matching record.
- No matching records.
- All records matching.
- A value exactly equal to the threshold.

State whether the threshold is inclusive (`>=`) or exclusive (`>`) and make the code and tests agree.

## Failure experiment

Remove the index update from a copy of the loop and run it only with a small, safe test input under a short manual observation. Stop it if it does not progress. Explain why the loop condition remains true and restore the update. Never run an uncontrolled infinite loop on production data.

## Deliverable and transfer

Complete LAB-010 with a hand trace, implementation and boundary tests. DAY-013 will group and aggregate collections using the same iteration and accumulator ideas.

## Official references

- [Python tutorial: if statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python tutorial: for statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python tutorial: break and continue](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Conditions and loops

This lesson advances the M02 programming-logic sequence. It reuses the earlier transaction model and prepares the next lesson or integration checkpoint. Work through the small example first; then implement the idea with your own tests.

## Measurable learning outcomes

- Write conditions that cover every branch
- Write loops with a guaranteed termination condition
- Use an accumulator to update a running total across each loop iteration

## Prerequisites

Complete DAY-009 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| boolean | A core idea used in this lesson. | A defined concept that guides the program's behaviour. |
| conditional | A core idea used in this lesson. | A defined concept that guides the program's behaviour. |
| loop | A core idea used in this lesson. | A defined concept that guides the program's behaviour. |
| accumulator | A core idea used in this lesson. | A defined concept that guides the program's behaviour. |

## First-principles explanation

A condition is an expression that Python evaluates as true or false. An if statement chooses which block runs based on that result. A loop repeats a block, and each repetition is called an iteration. A for loop takes values from an iterable one at a time; a while loop repeats while its condition remains true. A running total is an accumulator: it begins with a starting value and is updated as each record is processed. A correct loop needs both a stopping condition and progress toward that condition. If the condition never becomes false, the loop may not terminate. Empty input is a useful boundary case because the loop body runs zero times and the accumulator should still have a meaningful initial value. Tracing index, current item and total makes each iteration understandable.


An iterable supplies values to an iterator, and each call to next obtains the next value until iteration is complete. A for loop handles that protocol for you. A while loop relies on a guard expression, so the body must update state or move toward termination. Off-by-one errors often appear at the first or last index. Break exits a loop; continue skips to the next iteration. Short-circuit boolean expressions can avoid evaluating later conditions. A list comprehension can build a new collection without mutating the source. State whether a threshold is inclusive or exclusive, and test empty collections, exact boundaries and all-filtered input.

## Visual model

```mermaid
flowchart TD
    A["Initialize index and total"] --> B{"More items?"}
    B -->|Yes| C["Read current item"]
    C --> D["Apply condition and update total"]
    D --> E["Advance to next item"]
    E --> B
    B -->|No| F["Return result"]
```

## Small example

```python
amounts = [500, 250, 125]
total = 0
for amount in amounts:
    total += amount
print(total)
# Expected output: 875
```

**Expected output**

```text
875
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

1. Trace the three amounts by hand and write the total after each step.
2. Complete the filter and running-total functions in starter/main.py.
3. Run the tests against solution/main.py and add an empty-input test.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the filter returns a new list and includes values exactly equal to the threshold.
- The total for an empty list is zero; the input list remains unchanged.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand trace | A step or assumption was skipped | Record intermediate values | Repeat the same input |
| A test depends on a previous test | Shared mutable state | Pass values explicitly or return new values | Run tests in a different order |
| Boundary input behaves unexpectedly | The rule was not defined precisely | State the inclusive/exclusive or empty-input rule | Add a boundary test |

## Retrieval and explain-back

- What guarantees that a loop terminates?
- How does the accumulator change after each iteration?
- What should happen when the input list is empty?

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

P-001 and P-001:M-01 — Lets P-001 filter and total transactions without silent infinite loops.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Lets P-001 filter and total transactions without silent infinite loops.

**transfer_from:** Prior build: DAY-009

**transfer_to:** DAY-013 - Collections, iteration and aggregation

**recall_prompts:**
- What guarantees a loop terminates?
- How does an accumulator change across iterations?
- Which branch is missed by an if without else?

**integration_checkpoint:** Commit the loop functions; DAY-013 aggregates with them.

**failure_experiment:** Remove the loop's update step and observe the hang; explain why the guard alone is insufficient.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-010 practice"
```
