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

**Acceptance criteria**

- Acceptance criteria: a valid transfer preserves the combined total and never creates a negative balance.
- Zero, negative, non-integer and insufficient-funds transfers are rejected.


Add a postcondition check proving that the sum of the two balances is unchanged after a successful transfer. Write one test for every rejected input and one successful transfer. Explain which rule each test protects.

## Failure experiment

Temporarily allow a negative transfer. Work through the resulting balances and identify which precondition and invariant no longer make sense. Restore the rule and keep the regression test.

## Deliverable and transfer

Complete LAB-012 with a contract table listing preconditions, postconditions and invariants, plus tests for each. DAY-020 will use these rules as part of the independent programming-logic gate.

## Official references

- [Python `assert` statement](https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement)
- [Python `unittest`](https://docs.python.org/3/library/unittest.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Logical reasoning and invariants

This lesson advances the M02 programming-logic sequence. It reuses the earlier transaction model and prepares the next lesson or integration checkpoint. Work through the small example first; then implement the idea with your own tests.

## Measurable learning outcomes

- State preconditions and postconditions for a function
- Identify an invariant that must hold before and after a call
- Find the edge case that breaks an invariant

## Prerequisites

Complete DAY-011 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| invariant | A rule that must remain true. | A condition preserved across every valid state transition. |
| precondition | A rule that must be true before work starts. | A condition the caller must satisfy before invoking an operation. |
| postcondition | A rule that must be true after success. | A condition guaranteed by an operation when it completes successfully. |
| edge case | An unusual input near a boundary. | An input at or near a limit that can expose incorrect assumptions. |

## First-principles explanation

A function contract states the rules around an operation. A precondition is something the caller must make true before calling the function. A postcondition is something the function guarantees when it succeeds. An invariant is a rule that must remain true as the system changes state. For a transfer between two balances, the amount must be positive and the source must contain enough funds. If the transfer succeeds, the source decreases by exactly the amount that the destination increases. Therefore the combined total is unchanged. Writing these rules before coding helps identify missing cases, such as a negative transfer or a transfer larger than the source balance. Tests can then check each rule directly. An assertion can document an internal assumption, but input validation should use explicit exceptions because callers may supply invalid data.


State transitions describe how an operation changes data from one valid state to another. Preconditions protect the transition from invalid input; postconditions describe the guarantee after success; invariants must remain true across every allowed transition. A balance transfer is a conservation rule: the source decreases by the amount that the destination increases. Validation should occur before mutation so a rejected operation does not leave partial changes. Atomicity becomes important when multiple updates must succeed together. Assertions can check internal assumptions during development, but they may be disabled and should not replace explicit input validation. Tests should cover negative values, zero, insufficient funds, wrong types and values at the boundary.

## Visual model

```mermaid
flowchart TD
    A["Receive two balances and amount"] --> B{"Valid positive amount?"}
    B -->|No| X["Reject"]
    B -->|Yes| C{"Enough source funds?"}
    C -->|No| Y["Reject"]
    C -->|Yes| D["Move amount between balances"]
    D --> E["Check combined total is unchanged"]
```

## Small example

```python
before = 1000 + 500
after = 700 + 800
print(before == after)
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

1. Write the preconditions for a valid transfer.
2. Implement transfer so invalid values are rejected before balances change.
3. Test successful and rejected transfers, including the total-balance invariant.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: a valid transfer preserves the combined total and never creates a negative balance.
- Zero, negative, non-integer and insufficient-funds transfers are rejected.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand trace | A step or assumption was skipped | Record intermediate values | Repeat the same input |
| A test depends on a previous test | Shared mutable state | Pass values explicitly or return new values | Run tests in a different order |
| Boundary input behaves unexpectedly | The rule was not defined precisely | State the inclusive/exclusive or empty-input rule | Add a boundary test |

## Retrieval and explain-back

- How does a precondition differ from a postcondition?
- What is an invariant in a transfer?
- Which boundary case could create a negative balance?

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

P-001 and P-001:M-01 — Protects P-001 money logic with explicit invariants.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Protects P-001 money logic with explicit invariants.

**transfer_from:** Prior build: DAY-011

**transfer_to:** DAY-020 - Module gate - programming logic and mathematics

**recall_prompts:**
- What is the difference between a precondition and a postcondition?
- What is an invariant?
- Which edge case breaks a typical balance invariant?

**integration_checkpoint:** Commit the contracts; DAY-020's gate reuses them as correctness criteria.

**failure_experiment:** Allow a negative transfer amount and show the invariant that fails downstream.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-012 practice"
```
