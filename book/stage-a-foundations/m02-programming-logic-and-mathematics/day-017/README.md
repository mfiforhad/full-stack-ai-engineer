---
day_id: DAY-017
title: "Decimal money and precision"
stage: A
module: 2
mandatory_disciplines: ["D-003"]
prerequisites: ["DAY-016"]
lesson_type: introduction
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-017"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Makes P-001:M-01 totals exact to the cent."
transfer_from: "Prior build: DAY-016"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "Why use Decimal for money?"
  - "What is bankers rounding?"
  - "Where can a float sneak into a total?"
integration_checkpoint: "Commit the money type; DAY-019 reviews the maths."
failure_experiment: "Mix a float into a Decimal sum and show the type error or silent precision loss."
---

# DAY-017 — Decimal money and precision

## 1. Context — the problem

Money calculations must not drift because a decimal fraction was approximated in binary or because two different rounding policies were mixed. Makes P-001:M-01 totals exact to the cent.

## 2. Measurable learning outcomes

- Represent money with Decimal and a currency.
- Apply a stated rounding policy consistently.
- Avoid mixing float and Decimal.

## 3. Prerequisites

- DAY-016: complete the lesson and retain its code and test evidence.
- Python 3 and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| Decimal | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| currency | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| minor unit | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| quantize | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| ROUND_HALF_EVEN | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| precision | A precise name for a numeric concept or policy used in this lesson. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

The Decimal type represents decimal numbers using a decimal coefficient and exponent, so decimal fractions such as 0.1 can be represented exactly when constructed from text. Construct Decimal values from strings or integers, not from a float that already contains a binary approximation. A currency identifies the unit: 10.00 USD and 10.00 BDT are not the same amount. Quantize rounds a Decimal to a chosen exponent, such as two decimal places. ROUND_HALF_EVEN (often called bankers rounding) rounds a tie to the nearest even last digit. This is one policy, not a universal legal rule; real products must follow the applicable currency and accounting policy.

Write down the policy before implementing it. A calculation is not fully specified until the input units, rounding rule and boundary behaviour are clear.



Decimal avoids the binary approximation that affects many base-two floating-point values, but it does not choose the currency, scale or rounding policy for you. Currency codes should be explicit and validated against the product's supported list. A money amount should not silently combine BDT with USD. Quantization chooses a scale; it does not prove that the chosen scale is legally correct for every currency. Construct Decimal values from text or integers, preserve the currency alongside the amount, and reject float values before they enter an authoritative money calculation.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Read amount text] --> B[Create Decimal from text]
    B --> C[Attach currency policy]
    C --> D[Calculate using Decimal]
    D --> E[Quantize at stated point]
    E --> F[Store and display result]
```

Text equivalent: Parse text into Decimal, keep currency explicit, calculate with Decimal, round at the documented point and preserve the result.

## 7. Small example

Create Decimal('0.10') and Decimal('0.20'), add them and compare with 0.1 + 0.2 as floats. Then quantize Decimal('2.345') to two places with ROUND_HALF_EVEN and explain the tie rule.



Run this tiny Python example:

```python
from decimal import Decimal
print(Decimal("0.10") + Decimal("0.20"))
```

Expected output:

```text
0.30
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

```bash
python -m unittest discover -s tests -v
```


Implement a money helper that accepts Decimal values and a three-letter currency code, applies the stated rounding policy and rejects float inputs. Test exact cents and half-cent boundaries.

1. State the units for every input and output.
2. Write the formula or rounding policy in plain language.
3. Implement the smallest function.
4. Compare its result with a hand calculation.
5. Add a test for each boundary before extending the function.

## 10. Independent challenge

Audit the earlier finance functions for float money. Replace every occurrence with Decimal or integer minor units and justify the representation choice for each field.

Acceptance criteria:
- The calculation follows a written policy.
- Normal, zero and boundary values are tested.
- The result is explained with units.
- At least one test is added by you.

## 11. Testing and debugging

Test exact cents, half-cent boundaries, large amounts and mixed currencies. Try adding a float to Decimal and explain why the operation is rejected or unsafe.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-017/tests -v
```

If the output differs from the hand calculation, inspect the input representation and the exact rounding step. Do not change the expected value merely to make a test pass.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Rounding at an undocumented point. | Small differences accumulate or become inconsistent. | This makes behaviour harder to predict, reproduce or verify. | State when and how rounding occurs. |
| Mixing units. | A percentage, rate and amount are not interchangeable. | This makes behaviour harder to predict, reproduce or verify. | Name units in variables and explanations. |
| Using binary float for exact decimal money. | Some decimal fractions have no exact binary representation. | This makes behaviour harder to predict, reproduce or verify. | Use integer minor units or Decimal with a policy. |

## 13. Retrieval and explain-back

1. Why use Decimal for money?
2. What is bankers rounding?
3. Where can a float sneak into a total?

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

Makes P-001:M-01 totals exact to the cent.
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
- **Project application:** Makes P-001:M-01 totals exact to the cent.
- **Transfer from:** Prior build: DAY-016
- **Transfer concept:** decimal
- **Transfer reason:** DAY-020's gate checks money precision.
- **Transfer to:** DAY-020 - Module gate - programming logic and mathematics
- **Recall prompts:** Why use Decimal for money? | What is bankers rounding? | Where can a float sneak into a total?
- **Integration checkpoint:** Commit the money type; DAY-019 reviews the maths.
- **Failure experiment:** Mix a float into a Decimal sum and show the type error or silent precision loss.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-017 decimal money and precision. Include the policy note, code and tests.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-017"`.
## 20. Instructor solution

The complete reference implementation is in solution/. The solution follows the stated rounding and precision rules; alternative implementations must pass the same tests.
