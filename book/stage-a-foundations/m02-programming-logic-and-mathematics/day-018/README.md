---
day_id: DAY-018
title: "Basic probability and statistics"
stage: A
module: 2
mandatory_disciplines: ["D-016"]
prerequisites: ["DAY-016"]
lesson_type: introduction
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-018"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Adds spending summaries to P-001."
transfer_from: "Prior build: DAY-016"
transfer_to: "DAY-019 - Review and integration - mathematics"
recall_prompts:
  - "When does the median beat the mean?"
  - "What is a sample?"
  - "What does variance measure?"
integration_checkpoint: "Commit the statistics; DAY-019 reviews the maths module."
failure_experiment: "Divide by zero for an empty sample and define the intended behaviour."
---

# DAY-018 — Basic probability and statistics

## 1. Context — the problem

A monthly spending report needs summaries, but one unusual transaction can make the average misleading. Adds spending summaries to P-001.

## 2. Measurable learning outcomes

- Compute mean, median and variance by hand and in code.
- Explain what a sample is and why it matters.
- Choose a summary statistic that fits the question.

## 3. Prerequisites

- DAY-016: complete the lesson and retain its calculation or code evidence.
- Python 3 and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| sample | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| mean | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| median | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| variance | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| population variance | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| skew | A statistical or review term used in the calculations. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A dataset is a collection of observations. A distribution describes how those values are spread across the possible range, including clusters, gaps and unusually frequent values. A sample is the subset you actually measured; it may not represent every possible transaction or every future month. The mean is the sum divided by the number of values. The median is the middle value after sorting; for an even count it is the average of the two middle values. Variance measures how spread out values are around the mean. This lesson calculates population variance for the values provided: sum of squared distances from the mean divided by N. Sample variance uses N-1 and answers a different estimation question. A large unusual value can pull the mean upward while the median remains closer to the middle observation.

A statistic is a summary of a dataset, not a replacement for the data. Always state what was measured, which records were included and what the statistic can or cannot tell you.



Statistics summarize a dataset, but each statistic answers a different question. The mean uses every value and is sensitive to unusually large or small observations. The median depends on sorted position and is more resistant to extreme values. Variance measures squared spread around the mean, so its unit is squared; standard deviation returns to the original unit. Population variance divides by N for the complete set being described; sample variance typically divides by N-1 when estimating a larger population. State which definition is used and describe missing or empty observations.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Transaction amounts] --> B[Check sample is not empty]
    B --> C[Sort values]
    C --> D[Calculate mean]
    C --> E[Find median]
    D --> F[Calculate population variance]
    E --> G[Compare summaries]
    F --> G
    G --> H[Choose statistic for the question]
```

Text equivalent: Check that observations exist, sort them, calculate centre and spread, compare summaries and choose the one that answers the question.

## 7. Small example

For [10, 10, 10, 100], the mean is 32.5 and the median is 10. The mean is pulled upward by the large value. Neither statistic explains why that value occurred; inspect the underlying records.



Run this tiny Python example:

```python
values = [10, 10, 10, 100]
print(sum(values) / len(values))
```

Expected output:

```text
32.5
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

```bash
python -m unittest discover -s tests -v
```


Compute mean and median for a small ledger by hand, then compare with code and a skewed dataset. Implement population variance and state what happens for empty input.

1. Write down the values and the expected result by hand.
2. Implement the calculation in small steps.
3. State the behaviour for an empty dataset.
4. Compare the program result with the hand calculation.
5. Explain why the chosen summary answers the question being asked.

## 10. Independent challenge

Explain why mean and median disagree on a skewed ledger and which one you would report for a particular question. Mention what additional context you would inspect.

Acceptance criteria:
- The calculation is correct for a single value, equal values and skewed data.
- Empty input has explicit behaviour.
- The report explains what the statistic means.
- Add one extra test and save the output.

## 11. Testing and debugging

Test a single value, all-equal values, a heavily skewed set and empty input. Divide by zero in a deliberately broken version, then replace the crash with an explicit empty-sample policy.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-018/tests -v
```

If a statistic is wrong, sort or list the values and recompute by hand. Check the denominator and the empty-data policy before changing the implementation.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Reporting mean only. | A skewed dataset can pull the mean away from a typical value. | This makes behaviour harder to predict, reproduce or verify. | Compare mean and median. |
| Dividing by zero on empty input. | No observations exist to summarize. | This makes behaviour harder to predict, reproduce or verify. | Define an explicit empty-sample result or error. |
| Calling population variance sample variance. | The denominator and interpretation differ. | This makes behaviour harder to predict, reproduce or verify. | Name the variance definition in the report. |

## 13. Retrieval and explain-back

1. When does the median beat the mean?
2. What is a sample?
3. What does variance measure?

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

Adds spending summaries to P-001.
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
- **Project application:** Adds spending summaries to P-001.
- **Transfer from:** Prior build: DAY-016
- **Transfer concept:** variance
- **Transfer reason:** DAY-019 reviews variance and the other summary statistics with the money and rate work.
- **Transfer to:** DAY-019 - Review and integration - mathematics
- **Recall prompts:** When does the median beat the mean? | What is a sample? | What does variance measure?
- **Integration checkpoint:** Commit the statistics; DAY-019 reviews the maths module.
- **Failure experiment:** Divide by zero for an empty sample and define the intended behaviour.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-018 basic probability and statistics. Include hand calculations, implementation, tests and interpretation note.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-018"`.
## 20. Instructor solution

The reference implementation is in solution/. It states the population/sample convention explicitly; do not compare results until the convention is the same.
