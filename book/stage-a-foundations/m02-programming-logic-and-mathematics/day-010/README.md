---
day_id: DAY-010
title: "Conditions and loops"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: [DAY-009]
lesson_type: practice
related_projects: [P-001:M-01]
practical_exercises: [LAB-010]
assessment_ids: [A-002]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001:M-01 - apply conditions and loops to transaction filtering and running totals."
project_application: "Lets P-001 filter and total transactions without silent infinite loops."
transfer_from: "Prior build: DAY-009"
transfer_to: "DAY-013 - Collections, iteration and aggregation"
recall_prompts:
  - "What guarantees a loop terminates?"
  - "How does an accumulator change across iterations?"
  - "Which branch is missed by an if without else?"
integration_checkpoint: "Commit the loop functions; DAY-013 aggregates with them."
failure_experiment: "Remove the loop's update step in a disposable copy and observe why the termination condition is never reached; stop the run safely and restore the update."
---

# DAY-010 — Conditions and loops

## 1. Context — the problem

A finance program must make decisions: include a transaction only when it meets a rule, and repeat an operation for every transaction. A condition selects a path. A loop repeats a block of work. If a loop has no progress step, it may never finish. This day builds the filtering and running-total behaviour for P-001:M-01.

## 2. Measurable learning outcomes

- Write conditions that cover every branch.
- Write loops with a guaranteed termination condition.
- Use an accumulator correctly.

## 3. Prerequisites

- DAY-009: variables, types and expressions.
- Use integer cents for the simple money examples in this lesson.

## 4. Key vocabulary

| Term | Meaning |
|---|---|
| Boolean condition | An expression whose result is True or False. |
| Branch | One possible path selected by a condition. |
| Loop | A repeated block of instructions. |
| Iteration | One pass through a loop body. |
| Accumulator | A variable that collects a result over repeated steps. |
| Termination | The condition or event that makes repetition stop. |

## 5. First-principles explanation

A condition asks a yes/no question. An if/elif/else structure chooses one branch based on that result. A loop repeats a block while a condition remains true or once for each item in a collection. A correct loop needs progress: something must change so that its stopping condition can eventually become true, or the iterator must eventually run out of items. An accumulator starts with an initial value and is updated during each iteration. For a sum, the initial value is usually zero and each accepted amount is added. Always consider the empty collection: a well-designed sum of no items is zero, and the loop should finish immediately.

## 6. Visual model

~~~mermaid
flowchart TD
    A[Start with empty total] --> B[Get next transaction]
    B --> C{Another item exists?}
    C -->|No| D[Return total]
    C -->|Yes| E{Amount meets rule?}
    E -->|Yes| F[Add amount to total]
    E -->|No| G[Skip amount]
    F --> H[Advance to next item]
    G --> H
    H --> B
~~~

The program starts with a total, examines one item, optionally adds its amount, and advances. It stops when no item remains. The advance step is essential.

## 7. Small example

~~~python
amounts = [100, 250, 75]
total = 0
for amount in amounts:
    total = total + amount
print(total)
~~~

Expected output: 425. The total changes from 0 to 100, then 350, then 425.

## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Trace conditions and loops by hand. | A branch table and loop trace. |
| 90 min | Implement filtering and running totals. | Working functions. |
| 75 min | Repair a loop that may not terminate. | Independent solution. |
| 45 min | Test empty, one-item, excluded and boundary inputs. | Test output. |
| 30 min | Explain the accumulator and stopping condition. | Recall answers. |
| 15 min | Commit the working functions and tests. | Git checkpoint. |

## 9. Guided implementation

1. Open starter/transaction_logic.py.
2. Implement filter_transactions so it returns a new list containing only transactions at or above the threshold.
3. Implement running_balance so it begins at zero and adds each amount.
4. Use a for loop over the input list; do not change the source list.
5. Run the tests for empty input, one item, all items excluded and a boundary threshold.
6. Write a trace table showing the accumulator before and after each iteration.

## 10. Independent challenge

Rewrite a loop that can run forever so termination is provable, and add a test for the empty list.

Acceptance criteria:
- Empty input returns an empty filtered list and a zero total.
- A single transaction is handled correctly.
- Transactions below the threshold are excluded.
- The original input list is unchanged.
- A boundary value equal to the threshold is included.
- Your explanation identifies the progress step and stopping condition.

## 11. Testing and debugging

Test empty input, one item, all items excluded and a boundary threshold. The failure experiment removes the loop's update step. Do not leave a runaway loop running: use a small timeout or stop it safely, then restore the progress step.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-010/tests -v
~~~

## 12. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Missing else branch. | Some inputs have no defined behaviour. | Decide what happens for every case. |
| Accumulator starts with the wrong value. | The result includes an unintended offset. | For addition, start at zero. |
| Loop variable never changes. | The stopping condition may never become true. | Identify and test the progress step. |
| Mutating the list while iterating. | Items may be skipped or repeated. | Build a new result list. |

## 13. Retrieval and explain-back

1. What guarantees a loop terminates?
2. How does an accumulator change across iterations?
3. Which branch is missed by an if without else?

Explain why the sum of an empty list is zero and show the accumulator after each step for [100, 250, 75].

## 14. Completion criteria

- [ ] I can trace each branch.
- [ ] I can explain the loop's progress and termination.
- [ ] I implemented filtering and a running total.
- [ ] I tested empty, one-item, excluded and boundary inputs.
- [ ] I confirmed the input list is unchanged.
- [ ] I completed the failure experiment.
- [ ] I committed the code and tests.

## 15. Assessment evidence

A-002: submit the hand trace, filtering and total functions, and tests for empty, single and boundary inputs. This is daily evidence, not a human-approved gate pass.

## 16. Project connection

P-001:M-01 uses this logic to filter and total transactions. The functions remain small so later lessons can group and test them independently.

## 17. References and verification

See resources.md. The examples use basic Python control flow; record your installed Python version. Independent review is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-009
- **Transfer to:** DAY-013 - Collections, iteration and aggregation
- **Recall prompts:** What guarantees a loop terminates? How does an accumulator change across iterations? Which branch is missed by an if without else?
- **Integration checkpoint:** Commit the loop functions; DAY-013 aggregates with them.
- **Failure experiment:** Remove the loop's update step in a disposable copy and observe why the termination condition is never reached; stop the run safely and restore the update.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-010 conditions and loops. Include the functions, tests and trace table.

## 20. Instructor solution

The complete implementation is in solution/transaction_logic.py. It returns a new filtered list and calculates a total without mutating the input.
