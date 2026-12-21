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

Compare mean and median for an ordinary ledger and a ledger containing one unusually large transaction. Explain which summary better answers “what is a typical transaction?” and which better answers “what is the arithmetic average?”.

## Failure experiment and transfer

Call each function with an empty list. Make the intended behaviour explicit and test it. Complete LAB-018 with hand calculations and code output. DAY-019 will combine these summaries with money precision and rate calculations.

## Official references

- [Python `statistics` module](https://docs.python.org/3/library/statistics.html)
- [NIST: Measures of central tendency](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm)

**Review state:** drafted; technical and pedagogical review still required.
