---
day_id: DAY-016
title: "Percentages, rates and rounding"
stage: A
module: 2
mandatory_disciplines: [D-003]
prerequisites: [DAY-009]
lesson_type: practice
related_projects: [P-001:M-01]
practical_exercises: [LAB-016]
assessment_ids: [A-002]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Discounts, tax and percentage changes are common finance operations, but the result depends on the rate, units and point at which rounding occurs."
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

| Term | Meaning |
|---|---|
| percentage | A precise name for a numeric concept or policy used in this lesson. |
| rate | A precise name for a numeric concept or policy used in this lesson. |
| base amount | A precise name for a numeric concept or policy used in this lesson. |
| rounding | A precise name for a numeric concept or policy used in this lesson. |
| binary floating point | A precise name for a numeric concept or policy used in this lesson. |

## 5. First-principles explanation

A percentage is a rate expressed per hundred. Ten percent is 10/100, or 0.10. To calculate a discount, multiply the base amount by the rate; to calculate the discounted amount, subtract the discount from the base. Tax often adds a rate-based amount to a base. The calculation must state whether the rate is represented as 10 or 0.10, what unit the amount uses, and when the result is rounded. Binary floating-point stores values using powers of two, so many decimal fractions such as 0.1 are approximations. For exact money, use integer minor units or Decimal with a stated rounding policy.

Write down the policy before implementing it. A calculation is not fully specified until the input units, rounding rule and boundary behaviour are clear.

## 6. Visual model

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

## 12. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Rounding at an undocumented point. | Small differences accumulate or become inconsistent. | State when and how rounding occurs. |
| Mixing units. | A percentage, rate and amount are not interchangeable. | Name units in variables and explanations. |
| Using binary float for exact decimal money. | Some decimal fractions have no exact binary representation. | Use integer minor units or Decimal with a policy. |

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

## 16. Project connection

Gives P-001 correct tax and discount math.

## 17. References and verification

See resources.md. The numeric examples should be checked against the stated policy and the installed Python version. Independent review is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-009
- **Transfer to:** DAY-017 - Decimal money and precision
- **Recall prompts:** Why does 0.1 + 0.2 differ from 0.3? | When do you round? | How do percentage and rate differ?
- **Integration checkpoint:** Commit the rate functions; DAY-017 replaces float money with Decimal.
- **Failure experiment:** Show that 0.1 + 0.2 != 0.3 and explain the representation error.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-016 percentages, rates and rounding. Include the policy note, code and tests.

## 20. Instructor solution

The complete reference implementation is in solution/. The solution follows the stated rounding and precision rules; alternative implementations must pass the same tests.
