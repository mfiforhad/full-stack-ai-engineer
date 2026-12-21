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

Add a transaction validation function that rejects missing descriptions, empty categories, negative cents and a text amount. Write one test for each invalid case and one valid case. Explain why validation belongs at the boundary where untrusted data enters the program.

## Failure experiment and transfer

Try adding an integer to a string and dividing by zero. Read the error type and message; do not memorize it without understanding which operation failed. Complete LAB-009 and commit your typed transaction model. DAY-010 will add decisions and loops over these records.

## Official references

- [Python tutorial: An informal introduction](https://docs.python.org/3/tutorial/introduction.html)
- [Python built-in types](https://docs.python.org/3/library/stdtypes.html)
- [Python expressions](https://docs.python.org/3/reference/expressions.html)

**Review state:** drafted; technical and pedagogical review still required.
