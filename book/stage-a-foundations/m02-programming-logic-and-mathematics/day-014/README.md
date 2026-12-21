---
day_id: DAY-014
title: "Review and integration - programming logic"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-012","DAY-013"]
lesson_type: review
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-014"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Proves the P-001 logic pipeline is correct before packaging."
transfer_from: "Prior build: DAY-012, DAY-013"
transfer_to: "DAY-015 - Algorithms and step-by-step reasoning"
recall_prompts:
  - "Where do you look first when a total is wrong?"
  - "What does a trace record at each boundary?"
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

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| integration | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| pipeline | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| trace table | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| function boundary | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| regression | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

Integration connects functions that were developed and tested separately. Each function has an input and an output. A trace table records the value at each boundary so you can find the first place where the real result differs from the expected result. Debugging the earliest incorrect value is more efficient than staring at the final total. A function boundary also makes a good test boundary: test the function's contract, then test the complete pipeline with a small example.

Keep the data shape visible. Draw one small example by hand, predict the output, run the code and compare. Prefer returning a new result to changing input data unless mutation is an explicit part of the design.



Integration failures often occur at the boundary between two functions: a caller passes the wrong shape, a function assumes a field is present, or the pipeline applies a filter before validating a record. A trace table makes these transitions visible. For each stage, record the input count, output count, key fields and calculated totals. The first stage where the observed value differs from the hand calculation is the best place to investigate. A full end-to-end test complements, but does not replace, focused tests for each function contract.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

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



Run this tiny Python example:

```python
stages = ["validate", "filter", "group", "total"]
print(" -> ".join(stages))
```

Expected output:

```text
validate -> filter -> group -> total
```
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

Run the lesson checks from this lesson directory:

~~~bash
python -m unittest discover -s tests -v
~~~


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



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Changing the input collection during iteration. | Items can be skipped or processed twice. | This makes behaviour harder to predict, reproduce or verify. | Build a new collection. |
| Choosing a list when key lookup is central. | Repeated searches make the code harder to follow. | This makes behaviour harder to predict, reproduce or verify. | Use a dictionary keyed by the grouping value. |
| Ignoring empty input. | The code may fail before doing useful work. | This makes behaviour harder to predict, reproduce or verify. | Define and test the empty result. |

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



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Proves the P-001 logic pipeline is correct before packaging.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. Record the Python version used. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Proves the P-001 logic pipeline is correct before packaging.
- **Transfer from:** Prior build: DAY-012, DAY-013
- **Transfer concept:** trace
- **Transfer reason:** DAY-015 uses the trace table to write pseudocode for a new algorithm.
- **Transfer to:** DAY-015 - Algorithms and step-by-step reasoning
- **Recall prompts:** Where do you look first when a total is wrong? | What does a trace record at each boundary? | How does decomposition affect testability?
- **Integration checkpoint:** Commit the integrated program; DAY-015 generalises the trace into an algorithm.
- **Failure experiment:** Reverse two function calls and show how the trace reveals the wrong order.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-014 review and integration - programming logic. Include functions, tests and an example input/output table.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-014"`.
## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one acceptable design and includes tests for important boundaries.
