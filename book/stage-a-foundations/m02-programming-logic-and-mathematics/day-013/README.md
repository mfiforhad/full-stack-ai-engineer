---
day_id: DAY-013
title: "Collections, iteration and aggregation"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: [DAY-010, DAY-011]
lesson_type: practice
related_projects: [P-001:M-01]
practical_exercises: [LAB-013]
assessment_ids: [A-002]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "A finance report needs to group transactions by category and calculate totals without damaging the original records."
project_application: "Produces the per-category totals P-001 displays."
transfer_from: "Prior build: DAY-010, DAY-011"
transfer_to: "DAY-014 - Review and integration - programming logic"
recall_prompts:
  - "When is a dictionary better than a list?"
  - "Why avoid mutating while iterating?"
  - "How do you group records by a key?"
integration_checkpoint: "Commit the aggregation; DAY-014 reviews the logic end to end."
failure_experiment: "Mutate a list while iterating it and explain why elements may be skipped or repeated."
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

| Term | Meaning |
|---|---|
| list | A precise name for a data structure or step in the workflow. |
| dictionary | A precise name for a data structure or step in the workflow. |
| key | A precise name for a data structure or step in the workflow. |
| value | A precise name for a data structure or step in the workflow. |
| grouping | A precise name for a data structure or step in the workflow. |
| aggregation | A precise name for a data structure or step in the workflow. |
| mutation | A precise name for a data structure or step in the workflow. |

## 5. First-principles explanation

A list keeps an ordered sequence of items. A dictionary maps keys to values and is useful when you need to look up or accumulate information by a key, such as a category name. Grouping means collecting records that share a key. Aggregation means combining values within each group, for example adding the cents for all transactions labelled “food”. Iteration visits one item at a time. If you change a list while iterating over it, the next index may point at a different item and some records can be skipped. A safer beginner pattern is to build a new result collection.

Keep the data shape visible. Draw one small example by hand, predict the output, run the code and compare. Prefer returning a new result to changing input data unless mutation is an explicit part of the design.

## 6. Visual model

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

## 12. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Changing the input collection during iteration. | Items can be skipped or processed twice. | Build a new collection. |
| Choosing a list when key lookup is central. | Repeated searches make the code harder to follow. | Use a dictionary keyed by the grouping value. |
| Ignoring empty input. | The code may fail before doing useful work. | Define and test the empty result. |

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

## 16. Project connection

Produces the per-category totals P-001 displays.

## 17. References and verification

See resources.md. Record the Python version used. Independent review is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-010, DAY-011
- **Transfer to:** DAY-014 - Review and integration - programming logic
- **Recall prompts:** When is a dictionary better than a list? | Why avoid mutating while iterating? | How do you group records by a key?
- **Integration checkpoint:** Commit the aggregation; DAY-014 reviews the logic end to end.
- **Failure experiment:** Mutate a list while iterating it and explain why elements may be skipped or repeated.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-013 collections, iteration and aggregation. Include functions, tests and an example input/output table.

## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one acceptable design and includes tests for important boundaries.
