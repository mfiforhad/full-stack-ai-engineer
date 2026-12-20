---
day_id: DAY-014
title: "Review and integration - programming logic"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: [DAY-012, DAY-013]
lesson_type: integration
related_projects: [P-001:M-01]
practical_exercises: [LAB-014]
assessment_ids: [A-002]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "A function can be correct by itself while the full transaction pipeline calls it in the wrong order or passes the wrong shape of data."
project_application: "Proves the P-001 logic pipeline is correct before packaging."
transfer_from: "Prior build: DAY-012, DAY-013"
transfer_to: "DAY-015 - Algorithms and step-by-step reasoning"
recall_prompts:
  - "Where do you look first when a total is wrong?"
  - "What does a trace record at each function boundary?"
  - "How does decomposition affect testability?"
integration_checkpoint: "Commit the integrated program; DAY-015 generalises the trace into an algorithm."
failure_experiment: "Reverse two function calls and show how the trace reveals the wrong order."
---

# DAY-014 — Review and integration - programming logic

## 1. Context — the problem

A function can be correct by itself while the full transaction pipeline calls it in the wrong order or passes the wrong shape of data. Proves the P-001 logic pipeline is correct before packaging.

## 2. Measurable learning outcomes

- Trace a multi-function program from input to output.
- Explain a decomposition choice and its trade-off.
- Find the earliest point where a wrong result appears.

## 3. Prerequisites

- DAY-012: complete the lesson and retain its code and tests.
- DAY-013: complete the lesson and retain its code and tests.
- Python 3, an editor and a terminal.

## 4. Key vocabulary

| Term | Meaning |
|---|---|
| integration | A precise name for a data structure or step in the workflow. |
| pipeline | A precise name for a data structure or step in the workflow. |
| trace table | A precise name for a data structure or step in the workflow. |
| function boundary | A precise name for a data structure or step in the workflow. |
| regression | A precise name for a data structure or step in the workflow. |

## 5. First-principles explanation

Integration connects functions that were developed and tested separately. Each function has an input and an output. A trace table records the value at each boundary so you can find the first place where the real result differs from the expected result. Debugging the earliest incorrect value is more efficient than staring at the final total. A function boundary also makes a good test boundary: test the function's contract, then test the complete pipeline with a small example.

Keep the data shape visible. Draw one small example by hand, predict the output, run the code and compare. Prefer returning a new result to changing input data unless mutation is an explicit part of the design.

## 6. Visual model

~~~mermaid
flowchart LR
    A[Raw transaction rows] --> B[Validate records]
    B --> C[Filter records]
    C --> D[Group by category]
    D --> E[Calculate totals]
    E --> F[Format report]
~~~

Text equivalent: Each step consumes the previous step's output. A trace records the input and output at each arrow so the first incorrect stage can be found.

## 7. Small example

Trace two transactions through validation, filtering and total calculation. Write the expected row count and total after every stage before running the program.

## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read and trace the example by hand. | Input/output table. |
| 90 min | Complete the guided implementation. | Working functions. |
| 75 min | Solve the independent challenge. | Your own solution. |
| 45 min | Test empty, single and many-item inputs. | Test output and fix note. |
| 30 min | Recall and explain the design. | Written answers. |
| 15 min | Review and commit. | Git checkpoint. |

## 9. Guided implementation

Integrate the DAY-009 to DAY-013 functions into one small program. Record a trace for a sample input and identify the first function whose output differs from the hand calculation.

1. Inspect the starter function signatures.
2. Decide what collection shape each function should return.
3. Implement the function without modifying its input.
4. Run the tests and inspect a failing example.
5. Compare with solution/ after your attempt.

## 10. Independent challenge

Given a wrong total, locate the earliest function whose output diverges from the hand trace. Explain whether the defect is in data, a function contract or the order of operations.

Acceptance criteria:
- Empty, one-item and many-item inputs are handled.
- The source data remains unchanged.
- Output ordering and grouping are documented.
- Add at least one test beyond the supplied suite.

## 11. Testing and debugging

Re-run the trace on empty input and a boundary input. Confirm the program stops with a clear error for malformed data and does not silently change the source records.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-014/tests -v
~~~

For a wrong aggregate, inspect one group at a time. Compare the input rows, selected rows and calculated total. Do not debug only from the final number.

## 12. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Changing the input collection during iteration. | Items can be skipped or processed twice. | Build a new collection. |
| Choosing a list when key lookup is central. | Repeated searches make the code harder to follow. | Use a dictionary keyed by the grouping value. |
| Ignoring empty input. | The code may fail before doing useful work. | Define and test the empty result. |

## 13. Retrieval and explain-back

1. Where do you look first when a total is wrong?
2. What does a trace record at each function boundary?
3. How does decomposition affect testability?

Explain the diagram using a small set of three records and show the intermediate collection.

## 14. Completion criteria

- [ ] I can explain why this data structure fits the task.
- [ ] I completed the guided implementation.
- [ ] I attempted the independent challenge.
- [ ] I tested empty, single and many-item inputs.
- [ ] I verified the input is unchanged.
- [ ] I completed the failure experiment.
- [ ] I committed code and evidence.

## 15. Assessment evidence

A-002: submit the functions, tests and a short explanation of the chosen collection. Daily work is preparation, not a human-approved gate pass.

## 16. Project connection

Proves the P-001 logic pipeline is correct before packaging.

## 17. References and verification

See resources.md. Record the Python version used. Independent review is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-012, DAY-013
- **Transfer to:** DAY-015 - Algorithms and step-by-step reasoning
- **Recall prompts:** Where do you look first when a total is wrong? | What does a trace record at each function boundary? | How does decomposition affect testability?
- **Integration checkpoint:** Commit the integrated program; DAY-015 generalises the trace into an algorithm.
- **Failure experiment:** Reverse two function calls and show how the trace reveals the wrong order.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-014 review and integration - programming logic. Include functions, tests and an example input/output table.

## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one acceptable design and includes tests for important boundaries.
