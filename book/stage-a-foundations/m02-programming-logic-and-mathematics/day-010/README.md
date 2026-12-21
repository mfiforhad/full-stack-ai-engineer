---
day_id: DAY-010
title: "Conditions and loops"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-009"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-010"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Lets P-001 filter and total transactions without silent infinite loops."
transfer_from: "Prior build: DAY-009"
transfer_to: "DAY-013 - Collections, iteration and aggregation"
recall_prompts:
  - "What guarantees a loop terminates?"
  - "How does an accumulator change across iterations?"
  - "Which branch is missed by an if without else?"
integration_checkpoint: "Commit the loop functions; DAY-013 aggregates with them."
failure_experiment: "Remove the loop's update step and observe the hang; explain why the guard alone is insufficient."
---

# DAY-010 — Conditions and loops

## 1. Context — the problem

A finance program must make decisions: include a transaction only when it meets a rule, and repeat an operation for every transaction. A condition selects a path. A loop repeats a block of work. If a loop has no progress step, it may never finish. This day builds the filtering and running-total behaviour for P-001:M-01.

## 2. Measurable learning outcomes

- Write conditions that cover every branch.
- Write loops with a guaranteed termination condition.
- Use an accumulator to calculate a transaction total across repeated loop iterations.

## 3. Prerequisites

- DAY-009: variables, types and expressions.
- Use integer cents for the simple money examples in this lesson.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| Boolean condition | An expression whose result is True or False. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Branch | One possible path selected by a condition. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Loop | A repeated block of instructions. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Iteration | One pass through a loop body. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Accumulator | A variable that collects a result over repeated steps. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Termination | The condition or event that makes repetition stop. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A condition asks a yes/no question. A conditional statement selects which branch runs when that condition is true or false. An if/elif/else structure chooses one branch based on that result. A loop repeats a block while a condition remains true or once for each item in a collection. A correct loop needs progress: something must change so that its stopping condition can eventually become true, or the iterator must eventually run out of items. An accumulator starts with an initial value and is updated during each iteration. For a sum, the initial value is usually zero and each accepted amount is added. Always consider the empty collection: a well-designed sum of no items is zero, and the loop should finish immediately.

A condition divides execution into paths, so list each possible outcome before writing the if statement. A loop repeats work, and every repeated process needs a stopping rule. A for loop over a finite collection naturally stops when the iterator is exhausted. A while loop needs a progress operation that eventually changes its condition. An accumulator stores a running result, so its initial value and update rule determine correctness. Empty input is not an exceptional case for every task; a sum can naturally be zero while a required average may need a clear error.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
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
```

The program starts with a total, examines one item, optionally adds its amount, and advances. It stops when no item remains. The advance step is essential.

## 7. Small example

```python
amounts = [100, 250, 75]
total = 0
for amount in amounts:
    total = total + amount
print(total)
```

Expected output: 425. The total changes from 0 to 100, then 350, then 425.



Run this tiny Python example:

```python
amounts = [100, 250, 75]
total = 0
for amount in amounts:
    total += amount
print(total)
```

Expected output:

```text
425
```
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

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```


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
```bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-010/tests -v
```



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Missing else branch. | Some inputs have no defined behaviour. | This makes behaviour harder to predict, reproduce or verify. | Decide what happens for every case. |
| Accumulator starts with the wrong value. | The result includes an unintended offset. | This makes behaviour harder to predict, reproduce or verify. | For addition, start at zero. |
| Loop variable never changes. | The stopping condition may never become true. | This makes behaviour harder to predict, reproduce or verify. | Identify and test the progress step. |
| Mutating the list while iterating. | Items may be skipped or repeated. | This makes behaviour harder to predict, reproduce or verify. | Build a new result list. |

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



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Lets P-001 filter and total transactions without silent infinite loops.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. The examples use basic Python control flow; record your installed Python version. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Lets P-001 filter and total transactions without silent infinite loops.
- **Transfer from:** Prior build: DAY-009
- **Transfer concept:** loop
- **Transfer reason:** DAY-013 builds collection aggregation on the same iteration and accumulator pattern.
- **Transfer to:** DAY-013 - Collections, iteration and aggregation
- **Recall prompts:** What guarantees a loop terminates? | How does an accumulator change across iterations? | Which branch is missed by an if without else?
- **Integration checkpoint:** Commit the loop functions; DAY-013 aggregates with them.
- **Failure experiment:** Remove the loop's update step and observe the hang; explain why the guard alone is insufficient.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-010 conditions and loops. Include the functions, tests and trace table.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-010"`.
## 20. Instructor solution

The complete implementation is in solution/transaction_logic.py. It returns a new filtered list and calculates a total without mutating the input.
