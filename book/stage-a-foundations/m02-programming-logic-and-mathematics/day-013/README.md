---
day_id: DAY-013
title: "Collections, iteration and aggregation"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-010","DAY-011"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-013"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Produces the per-category totals P-001 displays."
transfer_from: "Prior build: DAY-010, DAY-011"
transfer_to: "DAY-014 - Review and integration - programming logic"
recall_prompts:
  - "When is a dictionary better than a list?"
  - "Why avoid mutating while iterating?"
  - "How do you group records by a key?"
integration_checkpoint: "Commit the aggregation; DAY-014 reviews the logic end to end."
failure_experiment: "Mutate a list while iterating it and explain the skipped or repeated elements."
---

# DAY-013 — Collections, iteration and aggregation

## 1. Context — the problem

A finance report needs to group transactions by category and calculate totals without damaging the original records. Produces the per-category totals P-001 displays.

## 2. Measurable learning outcomes

- Choose a list or dictionary for a task and justify it.
- Iterate and aggregate without mutating the source.
- Group records by a key.

## 3. Prerequisites

- DAY-010: complete the lesson and retain its code and tests.
- DAY-011: complete the lesson and retain its code and tests.
- Python 3, an editor and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| list | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| dictionary | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| key | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| value | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| grouping | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| aggregation | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| mutation | A precise name for a data structure or step in the workflow. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A list keeps an ordered sequence of items. A dictionary maps keys to values and is useful when you need to look up or accumulate information by a key, such as a category name. Grouping means collecting records that share a key. Aggregation means combining values within each group, for example adding the cents for all transactions labelled “food”. Iteration visits one item at a time. If you change a list while iterating over it, the next index may point at a different item and some records can be skipped. A safer beginner pattern is to build a new result collection.

Keep the data shape visible. Draw one small example by hand, predict the output, run the code and compare. Prefer returning a new result to changing input data unless mutation is an explicit part of the design.



A list is appropriate when order and repeated values matter. A dictionary is appropriate when a key identifies a group or value quickly. Grouping by category requires a decision about missing or inconsistent labels: should an empty category be rejected, normalized or assigned to an explicit unknown group? Aggregation should state whether it sums gross amounts, net amounts, refunds or only selected records. The grouped result should be a new structure so a report can be generated without rewriting the source ledger. Preserve enough source information to explain a reported total.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

~~~mermaid
flowchart TD
    A[Transaction list] --> B[Read one transaction]
    B --> C[Get category key]
    C --> D[Find or create category total]
    D --> E[Add amount to total]
    E --> F{More records?}
    F -->|Yes| B
    F -->|No| G[Return grouped totals]
~~~

Text equivalent: Visit each record once, use its category as a dictionary key, add its amount to that category's total, and return the new mapping.

## 7. Small example

For rows with food=100, travel=250 and food=50, the grouped result is food=150 and travel=250. The original rows remain in their original order.



Run this tiny Python example:

```python
totals = {"food": 150, "travel": 250}
print("food=150, travel=250")
```

Expected output:

```text
food=150, travel=250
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


Group transactions by category with a dictionary and compare the result with a list-based version. Implement functions that return new collections.

1. Inspect the starter function signatures.
2. Decide what collection shape each function should return.
3. Implement the function without modifying its input.
4. Run the tests and inspect a failing example.
5. Compare with solution/ after your attempt.

## 10. Independent challenge

Rewrite an aggregation that mutates its input so the input remains unchanged. Prove that with a test and explain which representation is easier to query.

Acceptance criteria:
- Empty, one-item and many-item inputs are handled.
- The source data remains unchanged.
- Output ordering and grouping are documented.
- Add at least one test beyond the supplied suite.

## 11. Testing and debugging

Test empty input, one category and several categories. Assert that the original list and dictionaries are unchanged. Mutate a list while iterating in a disposable example and record the skipped or repeated elements.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-013/tests -v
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

1. When is a dictionary better than a list?
2. Why avoid mutating while iterating?
3. How do you group records by a key?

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

Produces the per-category totals P-001 displays.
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
- **Project application:** Produces the per-category totals P-001 displays.
- **Transfer from:** Prior build: DAY-010, DAY-011
- **Transfer concept:** aggregation
- **Transfer reason:** DAY-014's integration review traces the aggregation built here.
- **Transfer to:** DAY-014 - Review and integration - programming logic
- **Recall prompts:** When is a dictionary better than a list? | Why avoid mutating while iterating? | How do you group records by a key?
- **Integration checkpoint:** Commit the aggregation; DAY-014 reviews the logic end to end.
- **Failure experiment:** Mutate a list while iterating it and explain the skipped or repeated elements.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-013 collections, iteration and aggregation. Include functions, tests and an example input/output table.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-013"`.
## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one acceptable design and includes tests for important boundaries.
