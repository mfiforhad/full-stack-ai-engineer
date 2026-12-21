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

## Make decisions and repeat safely

A condition chooses which path a program follows. A loop repeats a block of work. A loop needs a clear stopping rule; otherwise it may run forever. An accumulator is a variable that stores a result as the loop processes each item.

## Outcomes

You will write conditions that cover the intended cases, use a loop with a clear stopping condition, and calculate a running total without changing the original list.

## Trace a loop

Imagine transaction amounts of 500, 250 and 125 cents. Start a balance at zero. Add one amount at a time:

| Step | Amount | Balance before | Balance after |
|---:|---:|---:|---:|
| 1 | 500 | 0 | 500 |
| 2 | 250 | 500 | 750 |
| 3 | 125 | 750 | 875 |

```mermaid
flowchart TD
    A["Start with index 0 and total 0"] --> B{"Are there items left?"}
    B -->|Yes| C["Read current amount"]
    C --> D["Add amount to total"]
    D --> E["Move index forward"]
    E --> B
    B -->|No| F["Return total"]
```

The loop progresses because the index changes. The condition alone does not guarantee termination; the loop body must make progress toward the stopping condition.

## Guided build

Complete two functions in `starter/main.py`:
- `filter_transactions` returns records whose amount is at least a requested minimum.
- `running_balance` adds the amounts in order and returns the final total.

Use integer cents. Do not mutate the original list. The solution tests cover empty input, one record, filtering and mixed values.

Run:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

Add a function that counts how many transactions are above a threshold. Test:
- An empty list.
- One matching record.
- No matching records.
- All records matching.
- A value exactly equal to the threshold.

State whether the threshold is inclusive (`>=`) or exclusive (`>`) and make the code and tests agree.

## Failure experiment

Remove the index update from a copy of the loop and run it only with a small, safe test input under a short manual observation. Stop it if it does not progress. Explain why the loop condition remains true and restore the update. Never run an uncontrolled infinite loop on production data.

## Deliverable and transfer

Complete LAB-010 with a hand trace, implementation and boundary tests. DAY-013 will group and aggregate collections using the same iteration and accumulator ideas.

## Official references

- [Python tutorial: if statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python tutorial: for statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python tutorial: break and continue](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue)

**Review state:** drafted; technical and pedagogical review still required.
