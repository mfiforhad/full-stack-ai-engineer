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

# DAY-014 — Review and integration: programming logic

## Put the pieces together

You have worked with types, conditions, loops, functions, contracts and collections. Today you will trace how those pieces work together. The goal is not to add a new language feature; it is to find where a wrong result first appears.

## Outcomes

You will trace data across function boundaries, explain a decomposition choice, and locate a defect by comparing actual intermediate values with expected values.

## A small transaction pipeline

```mermaid
flowchart TD
    A["Raw transaction records"] --> B["Validate each record"]
    B --> C["Filter by requested rule"]
    C --> D["Group by category"]
    D --> E["Calculate totals"]
    E --> F["Format a report"]
```

A trace table records the value entering and leaving each step. If the final total is wrong, the first step whose output differs from your hand calculation is the best place to investigate.

## Guided review

Use the solution functions from DAY-009 through DAY-013. Create a small input with three records, including two in the same category. Calculate the expected result by hand. Then run each function in order and record its input and output.

| Step | Input | Expected output | Actual output |
|---|---|---|---|
| Validate | Raw records | All valid | Fill in |
| Filter | Valid records | Matching records | Fill in |
| Group | Matching records | Category groups | Fill in |
| Total | Category groups | Exact cents totals | Fill in |

## Independent challenge

The final report shows a total that is 100 cents too high. You are given a trace with one incorrect intermediate value. Find the earliest incorrect function output, explain why it is wrong, correct it and add a regression test.

## Failure experiment

Reverse the order of filtering and aggregation in a copy of your pipeline. Use an input where the order changes the result. Explain why order matters and restore the intended sequence.

## Deliverable and transfer

Complete LAB-014 with a hand trace, integrated program output, one located defect and its regression test. DAY-015 will use the same trace-first habit to design an algorithm before writing code.

## Official references

- [Python tutorial: Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python `unittest`](https://docs.python.org/3/library/unittest.html)

**Review state:** drafted; technical and pedagogical review still required.
