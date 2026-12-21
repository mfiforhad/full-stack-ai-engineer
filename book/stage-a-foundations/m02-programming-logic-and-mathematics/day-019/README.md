---
day_id: DAY-019
title: "Review and integration - mathematics"
stage: A
module: 2
mandatory_disciplines: ["D-003","D-016"]
prerequisites: ["DAY-017","DAY-018"]
lesson_type: review
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-019"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Validates P-001's financial summary end to end."
transfer_from: "Prior build: DAY-017, DAY-018"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "How do you check a reported total?"
  - "What is a numeric regression?"
  - "Which policy change affects every total?"
integration_checkpoint: "Commit the review; DAY-020's gate uses it as evidence."
failure_experiment: "Change the rounding policy silently and show how the review catches it."
---

# DAY-019 — Review and integration - mathematics

## 1. Context — the problem

A numeric report is only trustworthy when its money, rates and statistical summaries agree with an independent hand calculation. Validates P-001's financial summary end to end.

## 2. Measurable learning outcomes

- Integrate money, rates, rounding and statistics in one review.
- Check a reported figure against a hand calculation.
- Explain a regression in a numeric result.

## 3. Prerequisites

- DAY-017: complete the lesson and retain its calculation or code evidence.
- DAY-018: complete the lesson and retain its calculation or code evidence.
- Python 3 and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| integration review | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| numeric regression | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| rounding policy | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| reconciliation | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| hand check | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A numeric regression is a change that makes a previously correct result wrong. Evaluation compares the output against an explicit expectation and the documented policy. A review compares the program's output with an independent calculation and checks that the policy has not changed silently. Use the same input records and the same rounding point for both calculations. Compare totals, counts and summary statistics separately so you can identify which part drifted. If a number changes, inspect the source records and policy before assuming the new result is correct.

A statistic is a summary of a dataset, not a replacement for the data. Always state what was measured, which records were included and what the statistic can or cannot tell you.



A review report should separate source data, transformation rules and calculated output. A hand check is independent only when it does not repeat the same code path or reuse the same mistaken assumption. Reconcile counts and totals before interpreting a mean or median. A rounding policy change can affect every line item, tax calculation and final balance, so it needs an explicit versioned decision and regression tests. Keep the expected policy beside the tests, then compare the result of the whole pipeline with the small hand-worked example.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

~~~mermaid
flowchart TD
    A[Input ledger] --> B[Apply explicit money policy]
    B --> C[Calculate rates and totals]
    C --> D[Calculate statistics]
    D --> E[Compare with hand checks]
    E --> F{All figures agree?}
    F -->|Yes| G[Record review evidence]
    F -->|No| H[Find first divergent calculation]
    H --> B
~~~

Text equivalent: Apply one stated money policy, calculate totals and statistics, compare each result independently, then investigate the first divergence.

## 7. Small example

For amounts 100, 200 and 300 cents, the total is 600 cents and the mean is 200 cents. If a report returns 599 cents, inspect the conversion and rounding step before changing the expected result.



Run this tiny Python example:

```python
from decimal import Decimal
values = [Decimal("1.00"), Decimal("2.00"), Decimal("3.00")]
print(sum(values))
```

Expected output:

```text
6.00
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Calculate a small example by hand. | Hand-worked table. |
| 90 min | Implement the guided summary. | Working functions. |
| 75 min | Interpret a skewed dataset. | Independent explanation. |
| 45 min | Test single, equal, skewed and empty data. | Test output. |
| 30 min | Recall and explain the statistic. | Written answers. |
| 15 min | Commit code and the report. | Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

~~~bash
python -m unittest discover -s tests -v
~~~


Recompute a monthly summary from the ledger by hand and compare with the program. Produce a review report covering precision, rates and statistics.

1. Write down the values and the expected result by hand.
2. Implement the calculation in small steps.
3. State the behaviour for an empty dataset.
4. Compare the program result with the hand calculation.
5. Explain why the chosen summary answers the question being asked.

## 10. Independent challenge

Introduce a rounding regression, detect it from the report, and fix it. Explain which test should prevent the same defect from returning.

Acceptance criteria:
- The calculation is correct for a single value, equal values and skewed data.
- Empty input has explicit behaviour.
- The report explains what the statistic means.
- Add one extra test and save the output.

## 11. Testing and debugging

Rerun all numeric tests after the fix and confirm no other figure changed. Change the rounding policy silently in a disposable branch and show which comparison catches it.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-019/tests -v
~~~

If a statistic is wrong, sort or list the values and recompute by hand. Check the denominator and the empty-data policy before changing the implementation.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Reporting mean only. | A skewed dataset can pull the mean away from a typical value. | This makes behaviour harder to predict, reproduce or verify. | Compare mean and median. |
| Dividing by zero on empty input. | No observations exist to summarize. | This makes behaviour harder to predict, reproduce or verify. | Define an explicit empty-sample result or error. |
| Calling population variance sample variance. | The denominator and interpretation differ. | This makes behaviour harder to predict, reproduce or verify. | Name the variance definition in the report. |

## 13. Retrieval and explain-back

1. How do you check a reported total?
2. What is a numeric regression?
3. Which policy change affects every total?

Explain the diagram and identify one question that mean cannot answer by itself.

## 14. Completion criteria

- [ ] I calculated a small dataset by hand.
- [ ] I implemented and tested the summary functions.
- [ ] I tested single, equal, skewed and empty data.
- [ ] I explained why mean and median differ.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed the code and report.

## 15. Assessment evidence

A-002: submit hand calculations, code, tests and a note choosing the statistic that best fits the question. Daily evidence is preparation, not a human-approved pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Validates P-001's financial summary end to end.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. Record the Python version and test output. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Validates P-001's financial summary end to end.
- **Transfer from:** Prior build: DAY-017, DAY-018
- **Transfer concept:** statistics
- **Transfer reason:** DAY-020's gate uses the review evidence.
- **Transfer to:** DAY-020 - Module gate - programming logic and mathematics
- **Recall prompts:** How do you check a reported total? | What is a numeric regression? | Which policy change affects every total?
- **Integration checkpoint:** Commit the review; DAY-020's gate uses it as evidence.
- **Failure experiment:** Change the rounding policy silently and show how the review catches it.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-019 review and integration - mathematics. Include hand calculations, implementation, tests and interpretation note.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-019"`.
## 20. Instructor solution

The reference implementation is in solution/. It states the population/sample convention explicitly; do not compare results until the convention is the same.
