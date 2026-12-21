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

## 1. Context — the problem

A finance report may need to show the largest transactions. Before writing code, you should be able to describe the steps, reason about boundaries and estimate how the work grows as the input gets larger. This day turns a plain-language task into pseudocode, a trace and a tested implementation.

## 2. Measurable learning outcomes

- Write pseudocode before implementing a top-n ranking algorithm.
- Reason about an algorithm's steps and rough cost.
- Translate pseudocode into tested code.

## 3. Prerequisites

- DAY-014: trace a multi-function program and find the earliest wrong result.
- DAY-010: loops, conditions and accumulators.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| Algorithm | A finite, ordered set of steps that solves a problem. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Pseudocode | A readable description of steps that is not tied to one programming language. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Trace | A record of how values change as the steps run. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Complexity | How resource use grows as input size grows. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Boundary case | An input at the edge of the allowed range. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

An algorithm is a plan for solving a problem. Pseudocode lets you check the plan before worrying about Python syntax. Build complexity intuition by comparing how the number of steps grows when the input doubles. A trace follows one example through the plan and records intermediate values. Complexity is about growth, not an exact stopwatch time. Sorting n items typically takes a number of comparisons proportional to n log n; a simple nested comparison may grow closer to n squared. For a small list, either may be fast enough. The useful skill is to state the trade-off and measure when the input size makes it matter. A top-n function must define ties, n=0, n larger than the list and empty input before implementation.



An algorithm must have a finite stopping rule and produce the required result for every valid input. Pseudocode separates the problem-solving plan from language syntax, which makes mistakes easier to spot. A trace records the algorithm's state after each step. Complexity describes how the amount of work grows with input size; it does not predict the exact runtime on a particular computer. Sorting is often a good default because it is clear and reliable. Measure real workloads before choosing a more complicated optimization, and state tie behaviour explicitly.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[State the problem] --> B[Write pseudocode]
    B --> C[Trace a small example]
    C --> D[Identify boundaries and ties]
    D --> E[Implement in Python]
    E --> F[Compare with expected output]
    F --> G[Measure and explain rough cost]
```

Text equivalent: define the task, plan the steps, trace a small input, decide boundary behaviour, implement, test and explain the algorithm's growth.

## 7. Small example

Pseudocode for finding the largest value: start with no best value; visit each item; if it is larger than the current best, replace the best; after the loop, return the best value. Before coding, decide what happens when the list is empty and when two items tie.



Run this tiny Python example:

```python
amounts = [100, 50, 200]
print(sorted(amounts, reverse=True)[:2])
```

Expected output:

```text
[200, 100]
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the problem and write pseudocode. | Pseudocode and boundary list. |
| 90 min | Implement top-n selection. | Working function. |
| 75 min | Compare two approaches by step count. | Written trade-off. |
| 45 min | Test ties, n=0 and n greater than length. | Test output. |
| 30 min | Recall and explain complexity. | Explain-back. |
| 15 min | Commit code and trace. | Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```


1. Write pseudocode for selecting the n largest transactions by amount.
2. Decide whether equal amounts keep their original order.
3. Implement the function using Python's stable sorting behaviour.
4. Trace a list containing a tie.
5. Add explicit behaviour for n=0, n greater than the list length and empty input.
6. Compare the sort-based solution with a simple repeated-selection approach by counting steps on small inputs.

## 10. Independent challenge

Compare two algorithms for the same task by step count and choose one with a written justification.

Acceptance criteria:
- Ties are handled deterministically.
- n=0 returns an empty list.
- n greater than the list length returns all available records.
- Empty input returns an empty list.
- Input order is not mutated.
- The explanation distinguishes rough complexity from measured runtime.

## 11. Testing and debugging

Test ties, n=0, n greater than length and negative amounts. Use a hand trace to confirm which items should appear. If the result is wrong, inspect the comparison and tie policy before changing the sort.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-015/tests -v
```



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Coding before defining ties. | Equal values may produce surprising order. | This makes behaviour harder to predict, reproduce or verify. | State and test a tie policy. |
| Treating runtime as complexity. | One timing result does not show growth. | This makes behaviour harder to predict, reproduce or verify. | Count operations or compare multiple input sizes. |
| Forgetting n=0. | Slicing and loop logic can behave unexpectedly. | This makes behaviour harder to predict, reproduce or verify. | Define the boundary before implementation. |

## 13. Retrieval and explain-back

1. Why write pseudocode first?
2. What is a rough cost estimate?
3. Which boundary breaks a top-n function?

Explain the difference between O(n log n) and O(n squared) in terms of how work grows as n becomes larger.

## 14. Completion criteria

- [ ] I wrote pseudocode before implementation.
- [ ] I traced a tie and a boundary case.
- [ ] I implemented and tested top-n selection.
- [ ] I compared two approaches by step count.
- [ ] I explained the rough cost without claiming an exact runtime.
- [ ] I completed the failure experiment.
- [ ] I committed code and evidence.

## 15. Assessment evidence

A-002: submit pseudocode, trace, step-count comparison and tests for ties and boundaries. Daily evidence is preparation, not a human-approved gate pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Adds ranked spending views to P-001.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. Python's sorting documentation describes the stable sort guarantee used in the solution. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Adds ranked spending views to P-001.
- **Transfer from:** Prior build: DAY-014
- **Transfer concept:** algorithm
- **Transfer reason:** DAY-020's gate tests the edge cases of the algorithms built in M02.
- **Transfer to:** DAY-020 - Module gate - programming logic and mathematics
- **Recall prompts:** Why write pseudocode first? | What is a rough cost estimate? | Which boundary breaks a top-n function?
- **Integration checkpoint:** Commit the algorithm; DAY-020's gate checks edge-case coverage.
- **Failure experiment:** Use a comparison that ignores ties and show the wrong output; fix it and add a test.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-015 top-n algorithm. Include pseudocode, trace, implementation, tests and step-count note.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-015"`.
## 20. Instructor solution

The reference implementation uses a stable sort. It is concise and appropriate for this learning stage; a later data-structures lesson can compare alternative approaches in more depth.
