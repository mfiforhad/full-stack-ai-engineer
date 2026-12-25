---
day_id: DAY-011
title: "Functions and decomposition"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-009","DAY-010"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-011"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Gives P-001:M-01 a testable function layer."
transfer_from: "Prior build: DAY-009, DAY-010"
transfer_to: "DAY-012 - Logical reasoning and invariants"
recall_prompts:
  - "What makes a function pure?"
  - "Why avoid hidden global state?"
  - "How do parameters and return values travel?"
integration_checkpoint: "Commit the functions; DAY-012 states their preconditions and postconditions."
failure_experiment: "Introduce a global counter and show how it makes two tests interfere; remove it."
---

# DAY-011 — Functions and decomposition

## Why functions help

A function gives a name to a small piece of work. It can receive input through parameters and return an output. Breaking a long script into small functions makes each step easier to explain, reuse and test.

A **pure function** returns a result based only on its inputs and does not change data outside itself. Pure functions are easier to test because one test does not depend on what another test did.

## Outcomes

You will decompose a small transaction task into functions, use parameters and return values, and remove hidden global state.

## Follow the data

```mermaid
flowchart LR
    A["Transaction input"] --> B["validate_transaction(record)"]
    B --> C["add_transaction(records, record)"]
    C --> D["summarize(records)"]
    D --> E["format_summary(summary)"]
```

Each function should have one clear job. A function that validates, writes a file, prints output and changes a global list is difficult to reuse and test.

## Guided build

Complete `starter/main.py`:
- `add_transaction(records, record)` returns a new list containing the previous records and the new record.
- `summarize(records)` returns the total cents and record count.
- `format_amount(amount_cents)` formats integer cents as a two-decimal display string.

Do not mutate the input list. Do not store the records in a global variable. Run the tests against the reference solution.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: each function has a single stated responsibility and explicit inputs and outputs.
- Calling the same function twice with the same input produces the same result and does not mutate shared state.


Refactor a single long function into at least three smaller functions. Write down each function's inputs, output and responsibility. Add tests that call each function independently. Then compare the new version with the old version using the same sample input.

## Failure experiment

Add a global counter that increments each time a function is called. Run two tests in different orders and observe how the result can depend on prior test activity. Remove the global state and pass the needed value as an argument instead.

## Deliverable and transfer

Complete LAB-011 with three pure functions, tests for valid and boundary input, and a short before/after explanation. DAY-012 will make the rules around those functions explicit as preconditions, postconditions and invariants.

## Official references

- [Python tutorial: Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: More on defining functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Functions and decomposition

This lesson advances the M02 programming-logic sequence. It reuses the earlier transaction model and prepares the next lesson or integration checkpoint. Work through the small example first; then implement the idea with your own tests.

## Measurable learning outcomes

- Decompose a task into small pure functions
- Pass parameters and return values without hidden global state
- Explain why a pure function is easier to test

## Prerequisites

Complete DAY-009, DAY-010 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| function | A named block that performs one job. | A callable object that accepts arguments and may return a value. |
| parameter | A named input a function expects. | A variable in a function definition that receives an argument. |
| return value | The result a function gives back. | The object produced by a return statement and received by its caller. |
| pure function | A function that does not change outside state. | A function whose result depends only on its inputs and has no observable side effects. |

## First-principles explanation

A function gives a name to a piece of work. It can receive information through parameters and send a result back through a return value. A caller does not need to know every line inside the function; it needs to know what inputs are accepted and what output is promised. Decomposition means splitting a larger task into smaller functions with clear responsibilities. A pure function is especially easy to test because it depends only on its inputs and does not change data outside itself. Hidden global state makes behaviour harder to predict: one test may change a value that affects another test. Passing data as an argument and returning a new result makes dependencies visible. Functions should be small enough to explain, but not so tiny that their names hide the actual work.


A function has a signature: its name, parameters and calling conventions. Arguments can be positional or keyword-based, and default values make some inputs optional. Returning a value makes the result available to the caller; printing is a side effect and is not a substitute for returning data. Pure functions improve composability because one result can be passed to the next function without hidden state. Cohesion means the function's operations belong together; coupling describes how strongly it depends on other components. Prefer clear contracts and immutable inputs where practical. Be aware of aliasing and shallow copies: a new outer list can still contain references to the same mutable dictionaries.

## Visual model

```mermaid
flowchart LR
    A["Input records"] --> B["add_transaction"]
    B --> C["summarize"]
    C --> D["format_amount"]
    D --> E["Readable result"]
```

## Small example

```python
def add_tax(amount, rate):
    return amount + amount * rate

print(add_tax(100, 0.1))
# Expected output: 110.0
```

**Expected output**

```text
110.0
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

1. Write down the inputs and output for each required function.
2. Implement add_transaction, summarize and format_amount as separate functions.
3. Run each function's tests independently, then run the full test file.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: each function has a single stated responsibility and explicit inputs and outputs.
- Calling the same function twice with the same input produces the same result and does not mutate shared state.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand trace | A step or assumption was skipped | Record intermediate values | Repeat the same input |
| A test depends on a previous test | Shared mutable state | Pass values explicitly or return new values | Run tests in a different order |
| Boundary input behaves unexpectedly | The rule was not defined precisely | State the inclusive/exclusive or empty-input rule | Add a boundary test |

## Retrieval and explain-back

- What makes a function pure?
- Why should a function return a value instead of changing a global list?
- How do parameters and return values connect a caller to a function?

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

P-001 and P-001:M-01 — Gives P-001:M-01 a testable function layer.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Gives P-001:M-01 a testable function layer.

**transfer_from:** Prior build: DAY-009, DAY-010

**transfer_to:** DAY-012 - Logical reasoning and invariants

**recall_prompts:**
- What makes a function pure?
- Why avoid hidden global state?
- How do parameters and return values travel?

**integration_checkpoint:** Commit the functions; DAY-012 states their preconditions and postconditions.

**failure_experiment:** Introduce a global counter and show how it makes two tests interfere; remove it.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-011 practice"
```
