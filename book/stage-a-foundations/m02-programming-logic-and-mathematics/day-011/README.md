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

Refactor a single long function into at least three smaller functions. Write down each function's inputs, output and responsibility. Add tests that call each function independently. Then compare the new version with the old version using the same sample input.

## Failure experiment

Add a global counter that increments each time a function is called. Run two tests in different orders and observe how the result can depend on prior test activity. Remove the global state and pass the needed value as an argument instead.

## Deliverable and transfer

Complete LAB-011 with three pure functions, tests for valid and boundary input, and a short before/after explanation. DAY-012 will make the rules around those functions explicit as preconditions, postconditions and invariants.

## Official references

- [Python tutorial: Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: More on defining functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)

**Review state:** drafted; technical and pedagogical review still required.
