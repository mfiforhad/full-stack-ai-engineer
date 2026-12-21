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

## Summaries describe data; they do not explain everything

Statistics helps summarize a collection of observations. The **mean** is the arithmetic average. The **median** is the middle value after sorting. **Variance** describes how spread out values are around the mean. These measures answer different questions.

## Outcomes

You will calculate mean, median and variance, explain the difference between a population and a sample, and choose a summary that fits the question.

## Work by hand first

For values 10, 10, 10, 10 and 100:
- Mean = 28.
- Median = 10.

The large value pulls the mean upward. If you want a typical value in a highly skewed set, the median may be more informative. Neither statistic is automatically “better”; choose based on the question.

```mermaid
flowchart TD
    A["Numeric observations"] --> B["Check empty input and data meaning"]
    B --> C["Sort values for median"]
    B --> D["Sum values for mean"]
    D --> E["Measure deviations from mean"]
    E --> F["Calculate variance"]
    C --> G["Interpret summaries in context"]
    F --> G
```

Population variance divides the sum of squared deviations by the number of observations. Sample variance uses one fewer in the denominator because it estimates population spread from a sample. State which one you calculate.

## Guided build

Complete `mean`, `median` and `population_variance` in the starter. Define empty-input behaviour explicitly: raise `ValueError` rather than dividing by zero or returning a misleading number. Use numeric values and document whether your function accepts integers, floats or Decimal values.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: mean, median and population variance match hand calculations.
- The learner states why the median or mean is more useful for the chosen question.


Compare mean and median for an ordinary ledger and a ledger containing one unusually large transaction. Explain which summary better answers “what is a typical transaction?” and which better answers “what is the arithmetic average?”.

## Failure experiment and transfer

Call each function with an empty list. Make the intended behaviour explicit and test it. Complete LAB-018 with hand calculations and code output. DAY-019 will combine these summaries with money precision and rate calculations.

## Official references

- [Python `statistics` module](https://docs.python.org/3/library/statistics.html)
- [NIST: Measures of central tendency](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Basic probability and statistics

This lesson advances the M02 programming-logic sequence and prepares the learner to apply numeric reasoning in P-001. Work through the small example first; then implement the idea with tests and a hand calculation.

## Measurable learning outcomes

- Compute mean, median and variance by hand and in code
- Explain what a sample is and why it matters
- Choose a summary statistic that fits the question

## Prerequisites

Complete DAY-016 before beginning. You need Python 3 and a terminal.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| mean | The arithmetic average of values. | The sum of observations divided by their count. |
| median | The middle value after sorting. | The 50th percentile, using the middle pair average for even-sized data. |
| variance | A measure of spread around the mean. | The average squared deviation, with population or sample denominator. |
| sample | A subset of a larger group being studied. | A set of observations used to estimate properties of a population. |
| distribution | The pattern of values in a dataset. | A description of how observations are spread across possible values. |

## First-principles explanation

Statistics describes and summarizes observations. The mean is the sum of the values divided by their count. The median is the middle value after sorting; for an even number of observations, it is commonly the average of the two middle values. Variance measures how spread out values are around the mean by averaging squared differences from that mean. Population variance divides by the number of observations because the data represents the full population being described. Sample variance divides by one fewer because it is used as an estimate of population variance from a sample. The choice must be stated. A large unusual value can pull the mean away from the middle of the data, while the median is less affected by extreme values. Empty input has no mean or median, so the program should define a clear error policy instead of dividing by zero.


An observation is one recorded value. A population is the full group of interest; a sample is a subset used to learn about that group. A statistic summarizes observed data, while a population parameter describes the full population. Mean and median describe central tendency; variance and standard deviation describe spread. An outlier can strongly affect the mean and variance. Skewness describes asymmetry in a distribution. Population variance divides by the number of observations; sample variance uses one fewer in its denominator. Missing values and empty samples require explicit handling because they can change both the denominator and interpretation. Always explain what the dataset represents before interpreting a statistic.

## Visual model

```mermaid
flowchart TD
    A["Numeric observations"] --> B["Check input is non-empty"]
    B --> C["Sort values for median"]
    B --> D["Sum values for mean"]
    D --> E["Measure squared deviations"]
    E --> F["Calculate variance"]
    C --> G["Interpret results in context"]
    F --> G
```

## Small example

```python
values = [10, 10, 10, 10, 100]
print(sum(values) / len(values))
# Expected output: 28.0
```

**Expected output**

```text
28.0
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

1. Calculate mean and median for a small dataset by hand.
2. Implement mean, median and population variance.
3. Test a single value, all-equal values, skewed data and empty input.

Run the lesson package tests from this folder:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: mean, median and population variance match hand calculations.
- The learner states why the median or mean is more useful for the chosen question.

## Testing and debugging

Test a normal case, an invalid case and a boundary case. If a result is wrong, reproduce it with the smallest input, record the output, state one hypothesis and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case and then run the regression tests.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| Output differs from the hand calculation | A rounding or dataset assumption was skipped | Record the exact inputs and policy | Recalculate the same case |
| A result looks plausible but is wrong | Only the final output was checked | Compare intermediate values | Find the first mismatch |
| Empty input causes a crash | No empty-input policy was defined | Raise a clear exception or return a documented result | Add an empty-input test |

## Retrieval and explain-back

- When can median describe a typical value better than mean?
- What is the difference between a sample and a population?
- What does variance measure?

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

P-001 and P-001:M-01 — Adds spending summaries to P-001.

## References and verification

| Source | Version / date | Use |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm language and standard-library behaviour; this authoring pass does not claim runtime verification. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same baseline; not independently re-verified in this authoring pass | Read the linked concept section after the lesson. |

## Transfer to the next build

**build_context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01

**project_application:** Adds spending summaries to P-001.

**transfer_from:** Prior build: DAY-016

**transfer_to:** DAY-019 - Review and integration - mathematics

**recall_prompts:**
- When does the median beat the mean?
- What is a sample?
- What does variance measure?

**integration_checkpoint:** Commit the statistics; DAY-019 reviews the maths module.

**failure_experiment:** Divide by zero for an empty sample and define the intended behaviour.

## Git checkpoint

```bash
git add .
git commit -m "learn: complete DAY-018 practice"
```
