---
day_id: DAY-016
title: "Percentages, rates and rounding"
stage: A
module: 2
mandatory_disciplines: ["D-003"]
prerequisites: ["DAY-009"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-016"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Gives P-001 correct tax and discount math."
transfer_from: "Prior build: DAY-009"
transfer_to: "DAY-017 - Decimal money and precision"
recall_prompts:
  - "Why does 0.1 + 0.2 differ from 0.3?"
  - "When do you round?"
  - "How do percentage and rate differ?"
integration_checkpoint: "Commit the rate functions; DAY-017 replaces float money with Decimal."
failure_experiment: "Show that 0.1 + 0.2 != 0.3 and explain the representation error."
---

# DAY-016 — Percentages, rates and rounding

## 1. Context — the problem

Discounts, tax and percentage changes are common finance operations, but the result depends on the rate, units and point at which rounding occurs. Gives P-001 correct tax and discount math.

## 2. Measurable learning outcomes

- Compute percentages and rates correctly.
- Choose a rounding rule deliberately.
- Explain why binary floating point misrepresents money.

## 3. Prerequisites

- DAY-009: complete the lesson and retain its code and test evidence.
- Python 3 and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| percentage | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| rate | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| base amount | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| rounding | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| binary floating point | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A percentage is a rate expressed per hundred. Ten percent is 10/100, or 0.10. To calculate a discount, multiply the base amount by the rate; to calculate the discounted amount, subtract the discount from the base. Tax often adds a rate-based amount to a base. The calculation must state whether the rate is represented as 10 or 0.10, what unit the amount uses, and when the result is rounded. Binary floating-point stores values using powers of two, so many decimal fractions such as 0.1 are approximations. For exact money, use integer minor units or Decimal with a stated rounding policy.

Write down the policy before implementing it. A calculation is not fully specified until the input units, rounding rule and boundary behaviour are clear.



A rate must have a clear representation. Ten percent may be written as 10 when a formula divides by 100, or as 0.10 when a formula multiplies directly. Mixing those conventions creates a hundred-fold error. The base amount and resulting amount must use the same unit. Rounding is a business policy, not a cosmetic display operation: rounding each line and then summing can differ from summing exact values and rounding once. Record the required policy and apply it consistently at the correct boundary.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

~~~mermaid
flowchart TD
    A[Base amount and rate] --> B[Check rate units]
    B --> C[Calculate unrounded result]
    C --> D[Apply stated rounding rule]
    D --> E[Return amount with currency unit]
~~~

Text equivalent: Check the rate representation, calculate first, apply one explicit rounding policy, then return a value with its unit.

## 7. Small example

A 10% discount on 2,000 cents is 200 cents. The discounted amount is 1,800 cents. Write the formula as base × rate, then compare a float calculation with Decimal for 0.1 + 0.2.



Run this tiny Python example:

```python
from decimal import Decimal
print(Decimal("2000") * Decimal("0.10"))
```

Expected output:

```text
200.00
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Work through hand calculations and vocabulary. | Calculation sheet. |
| 90 min | Implement the guided functions. | Working code. |
| 75 min | Solve the independent challenge. | Your own implementation. |
| 45 min | Test boundaries and compare with hand results. | Test log. |
| 30 min | Recall and explain the policy. | Written answers. |
| 15 min | Commit the policy, code and tests. | Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

~~~bash
python -m unittest discover -s tests -v
~~~


Compute a discount and a tax rate by hand, then compare float and Decimal results. Implement apply_rate and percent_of with an explicit rounding policy.

1. State the units for every input and output.
2. Write the formula or rounding policy in plain language.
3. Implement the smallest function.
4. Compare its result with a hand calculation.
5. Add a test for each boundary before extending the function.

## 10. Independent challenge

Find a percentage calculation that rounds differently from the stated policy and fix it. Explain whether the difference comes from representation, formula or rounding stage.

Acceptance criteria:
- The calculation follows a written policy.
- Normal, zero and boundary values are tested.
- The result is explained with units.
- At least one test is added by you.

## 11. Testing and debugging

Test 0%, 100%, a repeating fraction and a negative amount. Compare the result with a hand calculation and verify the documented rounding stage.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-016/tests -v
~~~

If the output differs from the hand calculation, inspect the input representation and the exact rounding step. Do not change the expected value merely to make a test pass.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Rounding at an undocumented point. | Small differences accumulate or become inconsistent. | This makes behaviour harder to predict, reproduce or verify. | State when and how rounding occurs. |
| Mixing units. | A percentage, rate and amount are not interchangeable. | This makes behaviour harder to predict, reproduce or verify. | Name units in variables and explanations. |
| Using binary float for exact decimal money. | Some decimal fractions have no exact binary representation. | This makes behaviour harder to predict, reproduce or verify. | Use integer minor units or Decimal with a policy. |

## 13. Retrieval and explain-back

1. Why does 0.1 + 0.2 differ from 0.3?
2. When do you round?
3. How do percentage and rate differ?

Explain the diagram and calculate one example by hand before running the code.

## 14. Completion criteria

- [ ] I can explain each numeric policy.
- [ ] I completed the guided implementation.
- [ ] I attempted the independent challenge.
- [ ] I tested zero, normal and boundary inputs.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed code, tests and policy notes.

## 15. Assessment evidence

A-002: submit calculations, code, tests and the written policy. This is daily evidence, not a human-approved gate pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Gives P-001 correct tax and discount math.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. The numeric examples should be checked against the stated policy and the installed Python version. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Gives P-001 correct tax and discount math.
- **Transfer from:** Prior build: DAY-009
- **Transfer concept:** rounding
- **Transfer reason:** DAY-017 applies the rounding policy to decimal money.
- **Transfer to:** DAY-017 - Decimal money and precision
- **Recall prompts:** Why does 0.1 + 0.2 differ from 0.3? | When do you round? | How do percentage and rate differ?
- **Integration checkpoint:** Commit the rate functions; DAY-017 replaces float money with Decimal.
- **Failure experiment:** Show that 0.1 + 0.2 != 0.3 and explain the representation error.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-016 percentages, rates and rounding. Include the policy note, code and tests.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-016"`.
## 20. Instructor solution

The complete reference implementation is in solution/. The solution follows the stated rounding and precision rules; alternative implementations must pass the same tests.
