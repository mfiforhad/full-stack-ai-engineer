---
day_id: DAY-015
title: "Algorithms and step-by-step reasoning"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-014"]
lesson_type: introduction
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-015"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Adds ranked spending views to P-001."
transfer_from: "Prior build: DAY-014"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "Why write pseudocode first?"
  - "What is a rough cost estimate?"
  - "Which boundary breaks a top-n function?"
integration_checkpoint: "Commit the algorithm; DAY-020's gate checks edge-case coverage."
failure_experiment: "Use a comparison that ignores ties and show the wrong output; fix it and add a test."
---

# DAY-015 — Algorithms and step-by-step reasoning

## Plan the steps before writing code

An algorithm is a clear sequence of steps for solving a problem. Pseudocode lets you describe those steps without worrying about Python syntax. A trace checks the algorithm on a small example before you implement it.

## Outcomes

You will write pseudocode, trace an algorithm by hand, implement it, and compare simple approaches using a rough count of work.

## Example: choose the largest transactions

Pseudocode:

```text
make an empty result list
repeat until n results have been selected or no records remain:
    find the largest remaining amount
    add that record to the result
    remove it from the remaining records
return the result
```

This simple repeated-selection approach is easy to understand, but searching for the largest remaining item repeatedly can take more work as the input grows. Sorting once and taking the first n items is often simpler for a general-purpose implementation.

```mermaid
flowchart TD
    A["Receive records and n"] --> B{"Is n greater than zero?"}
    B -->|No| C["Return empty list"]
    B -->|Yes| D["Sort records by amount descending"]
    D --> E["Select first n records"]
    E --> F["Return selected records"]
```

## Guided build

Complete `top_n_by_amount(records, n)` in `starter/main.py`. Return a new list ordered from largest amount to smallest. If two records have the same amount, preserve their original order. If n is zero or negative, return an empty list. If n is larger than the number of records, return all records.

## Independent challenge

Compare your solution with a repeated-maximum algorithm on a small list. Count comparisons or describe the dominant operations. You do not need advanced mathematical notation yet; explain why repeatedly searching the remaining list becomes more expensive as the list grows.

## Failure experiment

Change the sort key so that ties are ignored or the order is reversed. Use two equal-amount records to expose the defect. Restore stable tie behaviour and add a regression test.

## Deliverable and transfer

Complete LAB-015 with pseudocode, a hand trace, implementation and tests for ties, n=0, n greater than list length and negative amounts. DAY-020 will include edge-case reasoning in the M02 gate.

## Official references

- [Python sorting techniques](https://docs.python.org/3/howto/sorting.html)
- [Python `sorted`](https://docs.python.org/3/library/functions.html#sorted)

**Review state:** drafted; technical and pedagogical review still required.
