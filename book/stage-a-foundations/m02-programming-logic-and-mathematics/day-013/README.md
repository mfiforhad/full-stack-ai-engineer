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

## Store related values together

A list keeps an ordered sequence of items. A dictionary connects keys to values. A list is useful when order matters or you need to process every record. A dictionary is useful when you need to look up or group information by a key, such as a category name.

## Outcomes

You will choose a collection for a task, group transaction records by category, calculate totals, and avoid changing the original input while iterating.

## Grouping model

```mermaid
flowchart TD
    A["List of transaction records"] --> B["Read one record"]
    B --> C["Get its category"]
    C --> D["Add amount to that category total"]
    D --> E{"More records?"}
    E -->|Yes| B
    E -->|No| F["Return category totals"]
```

Example input: food 500 cents, travel 300 cents, food 250 cents. The result is food 750 and travel 300. The dictionary key is the category; its value is the running total.

## Guided build

Complete:
- `group_by_category(records)`: return a new dictionary mapping each category to a list of matching records.
- `totals_by_category(records)`: return a new dictionary mapping each category to its total amount in cents.

Do not alter the source list or its records. Run the tests against the reference solution.

## Independent challenge

Add a test for an empty list, one category, several categories, and a category that appears more than once. Explain why the output is a dictionary rather than a list. Then add a sorted display step without changing the underlying aggregation result.

## Common mistake: mutate while iterating

If you remove items from a list while looping over that same list, the next item can shift into the current position and be skipped. Prefer building a new list, or use an explicit index strategy when mutation is truly required.

## Failure experiment and transfer

Create a small copy of a list and remove matching values during iteration. Record which values were skipped. Then rewrite the operation to create a new list and compare. Complete LAB-013 and commit the aggregation. DAY-014 will trace the whole program from input to output.

## Official references

- [Python tutorial: Data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python dictionaries](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)

**Review state:** drafted; technical and pedagogical review still required.
