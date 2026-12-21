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

## 1. Context — the problem

A single long script is difficult to understand and test. Small functions give each part of the finance workflow one clear job. Gives P-001:M-01 a testable function layer.

## 2. Measurable learning outcomes

- Decompose a task into small pure functions.
- Pass parameters and return values without hidden global state.
- Explain why a pure function is easier to test.

## 3. Prerequisites

- DAY-009: complete the earlier lesson and retain its code and tests.
- DAY-010: complete the earlier lesson and retain its code and tests.
- Python 3, an editor and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| function | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| parameter | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| argument | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| return value | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| pure function | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| global state | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A function gives a name to a small piece of work. Parameters are the names in its definition; arguments are the values supplied when it is called. A return value sends a result back to the caller. A pure function depends only on its inputs and produces a result without changing outside state. Pure functions are easier to test because the same input should produce the same output and one test does not depend on what another test did earlier. Not every function must be pure, but keeping calculations pure and putting input/output at the edges makes a program easier to reason about.

Use the smallest example that demonstrates the rule. Write down the expected result before running it. A good design makes the rule visible in code and easy to test.



A function is a named unit of work. Its parameters describe the information it needs, and its return value describes what it produces. Local variables keep intermediate calculations inside the call. A pure function depends only on its inputs and returns a result without changing shared state. This makes the same input produce the same output and lets a test run independently. File access, printing and other side effects should stay near the edge of the program so the calculation can be reused in a command-line interface, a test or a later API.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

~~~mermaid
flowchart TD
    A[Transaction input] --> B[add_transaction]
    B --> C[Validated record]
    C --> D[summarize]
    D --> E[Summary values]
    E --> F[format_amount]
    F --> G[Display text]
~~~

Text equivalent: Data moves through small functions. Each function accepts explicit inputs and returns a result for the next function.

## 7. Small example

Define def double(value): return value * 2. Call it with 4 and store the result in a new name. Then call it twice with the same input; the result should not depend on previous calls.



Run this tiny Python example:

```python
def double(value):
    return value * 2
print(double(4))
```

Expected output:

```text
8
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read, annotate vocabulary and run the example. | Prediction and notes. |
| 90 min | Complete the guided implementation. | Working functions. |
| 75 min | Solve the independent challenge. | Your own implementation. |
| 45 min | Run tests and investigate a failure. | Test log and fix note. |
| 30 min | Recall and explain without notes. | Written answers. |
| 15 min | Review the diff and commit. | Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

~~~bash
python -m unittest discover -s tests -v
~~~


Split a long transaction script into add_transaction, summarize and format_amount. Give each function typed parameters and return values. Test each function independently.

1. Read the starter and describe each function's input and output.
2. Implement the simplest function first.
3. Keep state local to the function unless the task explicitly requires shared state.
4. Run tests for ordinary and boundary inputs.
5. Compare your implementation with solution/ only after your attempt.

## 10. Independent challenge

Refactor a function that both changes a global list and returns a value. Pass the list as an explicit input or return a new value instead, then explain the trade-off.

Acceptance criteria:
- The result is correct for normal and boundary inputs.
- Invalid input produces a clear, deliberate result.
- The original input is not changed unless mutation is an explicit requirement.
- Add one test that is not already supplied.

## 11. Testing and debugging

Test each function with valid, boundary and invalid arguments. Add a test that calls the same function twice with the same input and verifies the same output. Introduce a shared global counter, demonstrate test interference, then remove it.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/undefined/day-011/tests -v
~~~

When a test fails, reproduce it with the smallest input, inspect intermediate values, state a hypothesis and change one thing at a time.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Hidden shared state. | Results depend on earlier calls or test order. | This makes behaviour harder to predict, reproduce or verify. | Pass inputs explicitly and return results. |
| Unstated assumptions. | Callers cannot know which inputs are valid. | This makes behaviour harder to predict, reproduce or verify. | Write preconditions and postconditions. |
| Testing only one example. | Edge cases remain unexamined. | This makes behaviour harder to predict, reproduce or verify. | Add boundary and invalid-input tests. |

## 13. Retrieval and explain-back

1. What makes a function pure?
2. Why avoid hidden global state?
3. How do parameters and return values travel?

Explain the diagram and show how one test proves the key rule.

## 14. Completion criteria

- [ ] I can explain the outcomes without copying.
- [ ] I completed the guided implementation.
- [ ] I attempted the independent challenge.
- [ ] I ran normal, boundary and invalid-input tests.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed the code and evidence.

## 15. Assessment evidence

A-002: submit code, tests, a trace or contract table and an explain-back. Daily work is preparation, not a human-approved gate pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Gives P-001:M-01 a testable function layer.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. Record the Python version used. Independent technical and pedagogical review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Gives P-001:M-01 a testable function layer.
- **Transfer from:** Prior build: DAY-009, DAY-010
- **Transfer concept:** function
- **Transfer reason:** DAY-012 formalises the preconditions and postconditions of the functions written here.
- **Transfer to:** DAY-012 - Logical reasoning and invariants
- **Recall prompts:** What makes a function pure? | Why avoid hidden global state? | How do parameters and return values travel?
- **Integration checkpoint:** Commit the functions; DAY-012 states their preconditions and postconditions.
- **Failure experiment:** Introduce a global counter and show how it makes two tests interfere; remove it.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-011 functions and decomposition. Include code, tests and a short learning note.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-011"`.
## 20. Instructor solution

The reference implementation is in solution/. It demonstrates one acceptable design; compare the reasoning and test coverage, not only the final output.
