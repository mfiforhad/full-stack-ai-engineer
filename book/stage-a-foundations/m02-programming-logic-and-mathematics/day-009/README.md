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

## 1. Context — the problem

A finance record contains amounts, descriptions and counts. Choosing the wrong type can create invalid calculations or confusing data. Defines the typed transaction record P-001:M-01 needs before any money math.

## 2. Measurable learning outcomes

- Choose correct types for money, counts and text.
- Predict the result type of an expression before running it.
- Explain assignment versus comparison using concrete Python expressions and their resulting values.

## 3. Prerequisites

- DAY-008: complete the lesson and keep its evidence.
- A working Python 3 installation, editor and terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| variable | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| value | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| type | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| expression | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| assignment | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| comparison | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A variable is a name that refers to a value. The value has a type, and that type controls which operations make sense. A count is usually an integer; a description is text; a true/false flag is a boolean. An expression combines values and operations to produce another value. Assignment stores a value under a name; comparison asks whether two values satisfy a relationship and produces a boolean. For this early finance model, store money as an integer number of cents so the value is exact at the cent level. Later lessons will introduce Decimal and explicit rounding rules for richer financial calculations.

Work from observable behaviour. Predict what the program should do, run it, compare the result, and explain any difference before editing.

A value's type determines which operations are valid and how the result behaves. Python's bool is a subclass of int, so a simple isinstance(value, int) check can accidentally accept True as a monetary amount. Field names should carry units: amount_cents is safer than amount when the stored value is an integer minor unit. Strings should be validated before trimming or formatting, and a missing field should not silently become a plausible default. Type decisions should follow domain meaning rather than whichever conversion happens to work.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Choose a field] --> B{What kind of information?}
    B -->|Whole count or cents| C[Integer]
    B -->|Description or label| D[String]
    B -->|Yes or no state| E[Boolean]
    C --> F[Build an expression]
    D --> F
    E --> F
    F --> G[Inspect the result type]
```

Text equivalent: Choose a type based on the meaning of the field, combine values in an expression, then inspect the result rather than guessing.

## 7. Small example

Run a short interpreter session: set amount_cents = 1250, description = 'Coffee', count = 2, and active = True. Print type(amount_cents), type(description), and amount_cents * count. Compare assignment (=) with equality (==).



Run this tiny Python example:

```python
amount_cents = 1250
print(type(amount_cents).__name__)
```

Expected output:

```text
int
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the explanation and run the small example. | Prediction and observation. |
| 90 min | Complete the guided implementation. | Working code and command log. |
| 75 min | Attempt the independent challenge. | Your own solution and acceptance checks. |
| 45 min | Test normal, invalid and boundary cases. | Test output and defect note. |
| 30 min | Recall and explain the model without notes. | Written answers. |
| 15 min | Review and commit. | Focused Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```

Evaluate expressions by hand, then check them in the interpreter, including integer division and string concatenation. Create a typed transaction record and assert the expected type of each field.

1. Read the starter and describe its inputs and outputs.
2. Implement the smallest function first.
3. Run one normal case, then one edge case.
4. Run the full test suite and fix the first failing assertion.
5. Compare with the reference solution only after your attempt.


## 10. Independent challenge

Find three expressions in a starter that rely on implicit coercion or unclear naming. Make the types explicit and explain the change.

Acceptance criteria:
- The expected normal case works.
- Edge cases are handled deliberately.
- At least one new test is added by you.
- You can explain why the result is correct without reading the solution.

## 11. Testing and debugging

Test zero, negative and very large integer cents; empty and non-empty descriptions; and expression results. Divide by zero and concatenate text with an integer in a controlled example, then explain the exception.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-009/tests -v
```

When a test fails, reproduce the smallest case, inspect the input and output, state a hypothesis, change one thing and rerun the complete suite.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Better approach |
| --- | --- | --- | --- |
| Skipping an edge case. | A normal example does not prove the boundary behaviour. | This makes behaviour harder to predict, reproduce or verify. | Test empty, one-item and boundary inputs. |
| Relying on a vague result. | Another person cannot independently verify it. | This makes behaviour harder to predict, reproduce or verify. | Use observable outcomes and explicit assertions. |
| Fixing only the visible symptom. | The same defect may remain in another path. | This makes behaviour harder to predict, reproduce or verify. | Add a regression test and rerun the full suite. |

## 13. Retrieval and explain-back

1. Why is a float a poor choice for money?
2. What is the difference between assignment and comparison?
3. How do you predict an expression's type?

Explain the diagram to a beginner. Give one example that would cause the process to take a different branch.

## 14. Completion criteria

- [ ] I can explain the outcomes in my own words.
- [ ] I completed the guided work.
- [ ] I attempted the independent challenge.
- [ ] I ran normal, invalid and boundary tests.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed the evidence.

## 15. Assessment evidence

A-002: submit the code, tests, observed results and explain-back. Daily work is preparation, not a human-approved gate pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Defines the typed transaction record P-001:M-01 needs before any money math.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. Confirm version-specific behaviour against your installed Python version. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Defines the typed transaction record P-001:M-01 needs before any money math.
- **Transfer from:** Prior build: DAY-008
- **Transfer concept:** variable
- **Transfer reason:** DAY-011 decomposes the same typed variables into functions.
- **Transfer to:** DAY-011 - Functions and decomposition
- **Recall prompts:** Why is a float a poor choice for money? | What is the difference between assignment and comparison? | How do you predict an expression's type?
- **Integration checkpoint:** Commit the typed transaction model; DAY-010 adds decisions and loops over it.
- **Failure experiment:** Divide by zero and concatenate a string with an int; explain each error and the correct fix.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-009 variables, types and expressions. Commit source, tests and evidence; exclude local environment files and credentials.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-009"`.
## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one approach; explain any alternative that also meets the acceptance criteria.
