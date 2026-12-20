---
day_id: DAY-011
title: "Functions and decomposition"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: [DAY-009, DAY-010]
lesson_type: practice
related_projects: [P-001:M-01]
practical_exercises: [LAB-011]
assessment_ids: [A-002]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "A single long script is difficult to understand and test. Small functions give each part of the finance workflow one clear job."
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

| Term | Meaning |
|---|---|
| function | A precise name for a part of the program or reasoning process. |
| parameter | A precise name for a part of the program or reasoning process. |
| argument | A precise name for a part of the program or reasoning process. |
| return value | A precise name for a part of the program or reasoning process. |
| pure function | A precise name for a part of the program or reasoning process. |
| global state | A precise name for a part of the program or reasoning process. |

## 5. First-principles explanation

A function gives a name to a small piece of work. Parameters are the names in its definition; arguments are the values supplied when it is called. A return value sends a result back to the caller. A pure function depends only on its inputs and produces a result without changing outside state. Pure functions are easier to test because the same input should produce the same output and one test does not depend on what another test did earlier. Not every function must be pure, but keeping calculations pure and putting input/output at the edges makes a program easier to reason about.

Use the smallest example that demonstrates the rule. Write down the expected result before running it. A good design makes the rule visible in code and easy to test.

## 6. Visual model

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

## 12. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Hidden shared state. | Results depend on earlier calls or test order. | Pass inputs explicitly and return results. |
| Unstated assumptions. | Callers cannot know which inputs are valid. | Write preconditions and postconditions. |
| Testing only one example. | Edge cases remain unexamined. | Add boundary and invalid-input tests. |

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

## 16. Project connection

Gives P-001:M-01 a testable function layer.

## 17. References and verification

See resources.md. Record the Python version used. Independent technical and pedagogical review is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-009, DAY-010
- **Transfer to:** DAY-012 - Logical reasoning and invariants
- **Recall prompts:** What makes a function pure? | Why avoid hidden global state? | How do parameters and return values travel?
- **Integration checkpoint:** Commit the functions; DAY-012 states their preconditions and postconditions.
- **Failure experiment:** Introduce a global counter and show how it makes two tests interfere; remove it.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-011 functions and decomposition. Include code, tests and a short learning note.

## 20. Instructor solution

The reference implementation is in solution/. It demonstrates one acceptable design; compare the reasoning and test coverage, not only the final output.
