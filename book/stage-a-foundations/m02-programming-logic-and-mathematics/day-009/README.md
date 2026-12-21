---
day_id: DAY-009
title: "Variables, types and expressions"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-008"]
lesson_type: introduction
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-009"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Defines the typed transaction record P-001:M-01 needs before any money math."
transfer_from: "Prior build: DAY-008"
transfer_to: "DAY-011 - Functions and decomposition"
recall_prompts:
  - "Why is a float a poor choice for money?"
  - "What is the difference between assignment and comparison?"
  - "How do you predict an expression's type?"
integration_checkpoint: "Commit the typed transaction model; DAY-010 adds decisions and loops over it."
failure_experiment: "Divide by zero and concatenate a string with an int; explain each error and the correct fix."
---

# DAY-009 — Variables, types and expressions

## A program needs names and values

A variable is a name that refers to a value. A type describes what kind of value it is and which operations make sense. Choosing types deliberately prevents confusing results—for example, adding a number to a text label or accidentally treating a count as a price.

## Outcomes

You will choose types for a simple transaction record, predict expression results, and distinguish assignment (`=`) from comparison (`==`).

## Core types

| Type | Example | Use |
|---|---|---|
| `int` | `3` | Whole-number counts or integer minor currency units. |
| `float` | `3.5` | Approximate real-number calculations; not a safe default for exact money. |
| `str` | `"food"` | Text such as a description or category. |
| `bool` | `True` | A yes/no condition. |
| `None` | `None` | The absence of a value. |

```mermaid
flowchart TD
    A["Receive a value"] --> B["Identify its meaning"]
    B --> C["Choose a type"]
    C --> D["Apply an operation"]
    D --> E["Check result and result type"]
```

Python is dynamically typed: a name can be rebound to a value of another type. That flexibility does not remove the need to choose and validate types carefully.

## Guided build

A transaction record for this exercise has:
- `description`: non-empty text.
- `category`: non-empty text.
- `amount_cents`: a whole number of cents.

Use integer cents for this first record so that a value such as 1250 means 12 currency units and 50 minor units. DAY-016 and DAY-017 will teach percentage calculations and the `Decimal` type in more depth.

Complete `starter/main.py` to validate a transaction dictionary. Reject booleans for `amount_cents`: in Python, `bool` is a subclass of `int`, so `isinstance(True, int)` is true. Check the exact intended type.

## Predict before running

For each expression, write the result and its type before checking it in Python:

```python
7 / 2
7 // 2
"7" + "2"
7 == 2
bool("")
```

Do not confuse `=` (assign a value) with `==` (compare two values).

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: field types match their meanings; bool is not accepted as an integer amount; zero and boundary values are tested.
- The learner explains assignment versus comparison with an example.


Add a transaction validation function that rejects missing descriptions, empty categories, negative cents and a text amount. Write one test for each invalid case and one valid case. Explain why validation belongs at the boundary where untrusted data enters the program.

## Failure experiment and transfer

Try adding an integer to a string and dividing by zero. Read the error type and message; do not memorize it without understanding which operation failed. Complete LAB-009 and commit your typed transaction model. DAY-010 will add decisions and loops over these records.

## Official references

- [Python tutorial: An informal introduction](https://docs.python.org/3/tutorial/introduction.html)
- [Python built-in types](https://docs.python.org/3/library/stdtypes.html)
- [Python expressions](https://docs.python.org/3/reference/expressions.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Variables, types and expressions

Represent transaction fields with types that match their meaning and predict what expressions produce. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Choose correct types for money, counts and text
- Predict the result type of an expression before running it
- Explain how assignment binds a value while comparison checks equality between expressions

## Prerequisites

- Complete DAY-008 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| variable | A name that refers to a value. | A binding between an identifier and an object in a program's namespace. |
| type | A category that determines valid operations. | A runtime classification defining an object's behaviour and supported operations. |
| expression | Code that produces a value. | A syntactic construct evaluated to produce an object or result. |
| assignment | An operation that binds a name to a value. | A statement that evaluates a right-hand side and binds its result to a target. |

## First-principles explanation

A variable is a name bound to an object. The object's type determines which operations it supports and how those operations behave. An integer is useful for whole-number counts or integer minor currency units; a string represents text; a boolean represents a true-or-false value. A float represents a binary floating-point approximation, so it is not the safest default for exact money. Python is dynamically typed, meaning a name can later refer to a different kind of object, but a program should still validate values at its boundaries. An expression is code that produces a value. Assignment binds a name to a value, while comparison checks whether values satisfy a relation. The result of an expression also has a type. Predicting both the value and type before running an expression helps catch accidental conversions and invalid operations early.


A Python name is a binding in a namespace; it refers to an object rather than containing a typed memory slot in the way some other languages do. Assignment changes the binding, while equality compares values. Two names can refer to the same mutable object, so changing a list through one alias is visible through the other. Explicit conversion makes a type change visible. None is a sentinel for no value, and bool is a subclass of int, which can surprise code that uses broad isinstance checks. Validate untrusted input at the boundary, distinguish missing from zero, and choose types according to meaning rather than convenience.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Receive value"] --> B["Identify meaning"]
    B --> C["Choose type"]
    C --> D["Evaluate expression"]
    D --> E["Check result and type"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
amount_cents = 1250
print(type(amount_cents).__name__, amount_cents)
# Expected output:
# int 1250
```

**Expected output**

```text
int 1250
```

## Learning plan

| Time | Activity | Evidence |
|---|---|---|
| 30 min | Recall prerequisites and read the lesson | Three written predictions |
| 60 min | Work through the small example | Command and observed output |
| 90 min | Complete the guided implementation | Working code or documented workflow |
| 90 min | Attempt the independent challenge | Tests and acceptance evidence |
| 30 min | Review mistakes and explain the result | Short learning note |

## Guided implementation

1. Create a transaction dictionary with description, category and amount_cents.
2. Predict the type of each field and expression.
3. Validate normal, invalid and boundary values with tests.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: field types match their meanings; bool is not accepted as an integer amount; zero and boundary values are tested.
- The learner explains assignment versus comparison with an example.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- What is the difference between assignment and comparison?
- Why is bool a special case when checking integers?
- Which type is appropriate for a whole-number count?

## Completion criteria

- [ ] I can explain the main idea without reading the lesson aloud.
- [ ] I completed the guided implementation and ran its command.
- [ ] I attempted the independent challenge and met its acceptance criteria.
- [ ] I tested normal, invalid and boundary cases.
- [ ] I recorded one failure, my hypothesis, the correction and the regression result.

## Assessment evidence

**Assessment package:** A-002


**Pass rule:** the learner must provide observable artifacts for every listed outcome, and all required tests for normal, invalid and boundary cases must pass. A screenshot or a copied solution alone is not sufficient. The assessor may change the input and ask the learner to explain the result.

## Project connection

This foundation supports P-001 (Personal Finance Manager): Defines the typed transaction record P-001:M-01 needs before any money math. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Defines the typed transaction record P-001:M-01 needs before any money math.

**transfer_from:** Prior build: DAY-008

**transfer_to:** DAY-011 - Functions and decomposition

**recall_prompts:**
- Why is a float a poor choice for money?
- What is the difference between assignment and comparison?
- How do you predict an expression's type?

**integration_checkpoint:** Commit the typed transaction model; DAY-010 adds decisions and loops over it.

**failure_experiment:** Divide by zero and concatenate a string with an int; explain each error and the correct fix.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-009 practice"
```
