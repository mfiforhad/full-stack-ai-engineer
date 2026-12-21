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

**Acceptance criteria**

- Acceptance criteria: repeated categories combine into one total and different categories remain separate.
- The functions return new collections and leave the input list and records unchanged.


Add a test for an empty list, one category, several categories, and a category that appears more than once. Explain why the output is a dictionary rather than a list. Then add a sorted display step without changing the underlying aggregation result.

## Common mistake: mutate while iterating

If you remove items from a list while looping over that same list, the next item can shift into the current position and be skipped. Prefer building a new list, or use an explicit index strategy when mutation is truly required.

## Failure experiment and transfer

Create a small copy of a list and remove matching values during iteration. Record which values were skipped. Then rewrite the operation to create a new list and compare. Complete LAB-013 and commit the aggregation. DAY-014 will trace the whole program from input to output.

## Official references

- [Python tutorial: Data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python dictionaries](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Collections, iteration and aggregation

This lesson advances the M02 programming-logic sequence. It reuses the earlier transaction model and prepares the next lesson or integration checkpoint. Work through the small example first; then implement the idea with your own tests.

## Measurable learning outcomes

- Choose a list or dictionary for a task and justify it
- Iterate and aggregate without mutating the source
- Group records by a key

## Prerequisites

Complete DAY-010, DAY-011 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| list | An ordered group of items. | A mutable Python sequence indexed by position. |
| dictionary | A collection that looks up values by key. | A mutable mapping from hashable keys to values. |
| aggregation | Combining many records into a summary. | A computation that reduces a collection into totals or grouped results. |
| grouping | Putting records with the same key together. | Partitioning records by a shared attribute such as category. |

## First-principles explanation

A list stores an ordered sequence of values. It is useful when the program must preserve order or process every item. A dictionary stores key-value pairs and is useful when a program needs to find a value by a key, such as a category name. Aggregation combines multiple records into a smaller summary. For example, a program can walk through transaction records and add each amount to the total for that record's category. The dictionary begins empty; when a category appears for the first time, its total begins at zero. Each matching record updates the total. Avoid changing a list while iterating over it because removing an item can shift later items and cause the loop to skip work. A safer approach is to build a new collection and leave the original input unchanged.


Lists preserve sequence; dictionaries provide mapping-based lookup. Dictionary keys must be hashable, and a key identifies one value in the mapping. Grouping creates a collection for each category; aggregation reduces each group to a summary such as a total or count. Insertion order is preserved in modern Python dictionaries, but a report may still need explicit sorting for a stable display. Mutation can create aliasing: two names may refer to the same list or dictionary. A shallow copy duplicates only the outer container, not nested records. Build new result collections when the task promises not to change its input. For larger datasets, the choice of lookup and aggregation strategy affects memory use and runtime.

## Visual model

```mermaid
flowchart TD
    A["Transaction list"] --> B["Read next record"]
    B --> C["Find its category key"]
    C --> D["Add amount to category total"]
    D --> E{"More records?"}
    E -->|Yes| B
    E -->|No| F["Return summary dictionary"]
```

## Small example

```python
totals = {}
for category, amount in [("food", 500), ("food", 250)]:
    totals[category] = totals.get(category, 0) + amount
print(totals["food"])
# Expected output: 750
```

**Expected output**

```text
750
```

## Learning plan

| Time | Activity | Evidence |
|---|---|---|
| 30 min | Recall prerequisite concepts | Three written predictions |
| 60 min | Work through the small example | Command and observed output |
| 90 min | Guided implementation | Working functions |
| 90 min | Independent challenge | Tests and acceptance evidence |
| 30 min | Review and explain-back | Learning note |

## Guided implementation

1. Create a small list with repeated and different categories.
2. Implement grouping and category totals using a dictionary.
3. Test empty input and confirm the original records do not change.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: repeated categories combine into one total and different categories remain separate.
- The functions return new collections and leave the input list and records unchanged.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand trace | A step or assumption was skipped | Record intermediate values | Repeat the same input |
| A test depends on a previous test | Shared mutable state | Pass values explicitly or return new values | Run tests in a different order |
| Boundary input behaves unexpectedly | The rule was not defined precisely | State the inclusive/exclusive or empty-input rule | Add a boundary test |

## Retrieval and explain-back

- When is a dictionary more useful than a list?
- Why can removing items during iteration skip values?
- How does a grouping key decide which records belong together?

## Completion criteria

- [ ] I can explain the concept in my own words.
- [ ] I completed the guided implementation.
- [ ] I met the independent challenge acceptance criteria.
- [ ] I tested normal, invalid and boundary inputs.
- [ ] I recorded a failure, hypothesis, correction and regression result.

## Assessment evidence

**Assessment package:** A-002


**Pass rule:** all stated outcomes must have observable evidence, and the normal, invalid and boundary tests must pass. A copied solution or screenshot alone is not sufficient; the learner must explain the result and adapt it to a changed input.

## Project connection

P-001 and P-001:M-01 — Produces the per-category totals P-001 displays.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Produces the per-category totals P-001 displays.

**transfer_from:** Prior build: DAY-010, DAY-011

**transfer_to:** DAY-014 - Review and integration - programming logic

**recall_prompts:**
- When is a dictionary better than a list?
- Why avoid mutating while iterating?
- How do you group records by a key?

**integration_checkpoint:** Commit the aggregation; DAY-014 reviews the logic end to end.

**failure_experiment:** Mutate a list while iterating it and explain the skipped or repeated elements.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-013 practice"
```
