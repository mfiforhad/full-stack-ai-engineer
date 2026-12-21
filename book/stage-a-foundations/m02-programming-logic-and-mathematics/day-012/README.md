---
day_id: DAY-012
title: "Logical reasoning and invariants"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-011"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-012"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Protects P-001 money logic with explicit invariants."
transfer_from: "Prior build: DAY-011"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "What is the difference between a precondition and a postcondition?"
  - "What is an invariant?"
  - "Which edge case breaks a typical balance invariant?"
integration_checkpoint: "Commit the contracts; DAY-020's gate reuses them as correctness criteria."
failure_experiment: "Allow a negative transfer amount and show the invariant that fails downstream."
---

# DAY-012 — Logical reasoning and invariants

## Make correctness rules explicit

A program is correct when it follows the rules of the problem, including unusual and boundary cases. A **precondition** is something that must be true before a function runs. A **postcondition** is something that must be true after a successful run. An **invariant** is a rule that must remain true throughout a process or data structure's life.

## Outcomes

You will write preconditions and postconditions, identify an invariant, and use tests and assertions to detect a broken rule.

## Example: a transfer between two balances

Assume both balances are non-negative integer cents and a transfer amount must be positive. A valid transfer subtracts exactly what it adds:

```mermaid
flowchart TD
    A["Receive source, destination and amount"] --> B{"Amount is positive?"}
    B -->|No| X["Reject input"]
    B -->|Yes| C{"Source has enough funds?"}
    C -->|No| Y["Reject insufficient funds"]
    C -->|Yes| D["Subtract from source"]
    D --> E["Add same amount to destination"]
    E --> F["Check total balance is unchanged"]
```

The invariant is that the combined total is unchanged by a successful transfer. This simple model excludes fees, currency conversion and concurrent transfers; those require additional rules later in the course.

## Guided build

Complete `transfer` in `starter/main.py`. It accepts source and destination balances plus an amount. Reject non-integer values (including booleans), negative balances, a non-positive transfer and insufficient funds. Return the two new balances without mutating external state.

Run the tests against the solution. Notice that a test is an executable check of a rule, not just a way to increase a coverage percentage.

## Independent challenge

Add a postcondition check proving that the sum of the two balances is unchanged after a successful transfer. Write one test for every rejected input and one successful transfer. Explain which rule each test protects.

## Failure experiment

Temporarily allow a negative transfer. Work through the resulting balances and identify which precondition and invariant no longer make sense. Restore the rule and keep the regression test.

## Deliverable and transfer

Complete LAB-012 with a contract table listing preconditions, postconditions and invariants, plus tests for each. DAY-020 will use these rules as part of the independent programming-logic gate.

## Official references

- [Python `assert` statement](https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement)
- [Python `unittest`](https://docs.python.org/3/library/unittest.html)

**Review state:** drafted; technical and pedagogical review still required.
