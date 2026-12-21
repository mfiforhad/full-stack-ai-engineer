---
day_id: DAY-020
title: "Module gate - programming logic and mathematics"
stage: A
module: 2
mandatory_disciplines: ["D-003","D-016"]
prerequisites: ["DAY-012","DAY-015","DAY-017","DAY-019"]
lesson_type: assessment
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-020"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Completes P-001:M-01 (CLI finance logic with decimal money and summary math)."
transfer_from: "Prior build: DAY-012, DAY-015, DAY-017, DAY-019"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "Which four checks does this gate run?"
  - "How do you prove money precision?"
  - "What is the first sign of a logic defect?"
integration_checkpoint: "Commit the P-001:M-01 deliverable; M03 packages it."
failure_experiment: "Remove the rounding policy and show which gate check fails."
---

# DAY-020 — Module gate - programming logic and mathematics

## 1. Context — the problem

You have practised types, conditions, loops, functions, invariants, collections, algorithms, rates, decimal money and statistics. The gate asks you to use those skills independently on a finance task you have not memorized. It is not enough for the code to run once: you must defend the rules, test the boundaries and explain why the numbers are correct.

## 2. Measurable learning outcomes

- Demonstrate correct logic, edge cases, precision and statistics without assistance.
- Defend every numeric policy choice.
- Demonstrate independent competence by passing the M02 practical gate.

## 3. Prerequisites

- DAY-012: preconditions, postconditions and invariants.
- DAY-015: pseudocode, algorithm tracing and boundary behaviour.
- DAY-017: Decimal money and rounding.
- DAY-019: integrated numeric review and regression diagnosis.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| Gate assessment | A practical demonstration of independent competence. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Evidence | A file, test result, trace or explanation that another person can inspect. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Remediation | Focused practice on a failed criterion before a retest. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Retest | A new task that checks the same skill without reusing the original answer. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A module gate checks whether you can transfer the ideas to a new problem. The title of this lesson is Module gate - programming logic and mathematics, and the assessment uses an unseen task. You should be able to read an unfamiliar input, identify its types, trace the logic, state invariants, choose an algorithm, calculate money under an explicit policy and summarize data without misleading the reader. Each claim needs evidence. A test result supports one behaviour; a hand calculation independently checks a numeric result; an explain-back shows that you understand why the implementation works. If a critical criterion fails, the correct outcome is remediation and a fresh retest, not a softened rubric.



The gate is a decision based on evidence, not on the number of hours spent. The learner should be able to explain the input model, identify invalid states, justify the algorithm, state the rounding and currency policy, and interpret the statistical output. A structural checker can confirm that evidence files exist, while an assessor checks whether the evidence is correct and independent. A failed criterion should lead to a focused practice plan and a new unseen task. Record the result, assessor and date only after a real human decision.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Receive unseen finance task] --> B[Model types and rules]
    B --> C[Implement logic and algorithms]
    C --> D[Apply Decimal and rounding policy]
    D --> E[Calculate and interpret statistics]
    E --> F[Run tests and hand checks]
    F --> G{All critical criteria pass?}
    G -->|Yes| H[Submit gate evidence]
    G -->|No| I[Record remediation targets]
    I --> J[Practise and retest with new data]
```

Text equivalent: model the task, implement it, apply numeric rules, verify with tests and hand calculations, then either submit evidence or remediate and retest.

## 7. Small example

For a ledger with 1,000, 2,500 and 500 cents, calculate the total (4,000 cents) and mean (1,333.333… cents) by hand. State how the mean will be displayed and rounded. Then compare the program's result with your independent calculation.



Run this tiny Python example:

```python
checks = {"logic": True, "precision": True, "statistics": True}
print(all(checks.values()))
```

Expected output:

```text
True
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 30 min | Read the unseen task and write assumptions. | Problem and policy note. |
| 120 min | Implement the required functions independently. | Working CLI logic. |
| 60 min | Add tests for invariants, precision and statistics. | Test suite. |
| 45 min | Run hand checks and diagnose a planted defect. | Trace and regression note. |
| 30 min | Defend policy choices and answer recall prompts. | Explain-back. |
| 15 min | Package and commit the evidence. | Submission checkpoint. |

The assessment may take longer than the planning block if the learner needs remediation. Do not lower the pass standard to fit the clock.

## 9. Guided implementation

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```


Run the gate checklist: invariants, edge cases, money precision and a statistical summary. Assemble the P-001:M-01 deliverable: CLI finance logic with decimal money and summary math.

1. Start from a clean checkout and read the task once without opening the reference solution.
2. Write the field types, business rules and invariants.
3. Implement the required functions with explicit inputs and outputs.
4. Add tests for empty, normal, invalid and boundary cases.
5. Calculate at least one total and one statistic by hand.
6. Run the full test suite and inspect the first failure.
7. Prepare the evidence bundle and explain each policy choice.

## 10. Independent challenge

Given a broken ledger implementation, find the logic, precision and statistics defects and fix them.

Acceptance criteria:
- All stated business rules are represented in code.
- Preconditions and invariants are tested.
- Money uses Decimal or integer minor units consistently; floats are not mixed into authoritative money calculations.
- Rounding and currency assumptions are explicit.
- Mean, median and variance are correct for the stated definition.
- Empty and boundary inputs have deliberate behaviour.
- The learner can explain and defend the implementation without copying a solution.

## 11. Testing and debugging

Run the full test suite from a clean checkout and confirm the gate checklist. Remove the rounding policy in a disposable copy and show which gate check fails.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-020/tests -v
```

The helper in this package checks for required evidence files. It does not grade the correctness of the complete finance application; that requires the independent A-002 rubric and assessor review.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Passing only the happy path. | It does not prove edge-case behaviour. | This makes behaviour harder to predict, reproduce or verify. | Include invalid and boundary tests. |
| Using float for money. | Decimal fractions may be approximated. | This makes behaviour harder to predict, reproduce or verify. | Use Decimal or integer minor units and a written policy. |
| Reporting mean without context. | Skew can make it misleading. | This makes behaviour harder to predict, reproduce or verify. | Compare mean and median and describe the sample. |
| Treating a green test suite as full competence. | Tests cover only the cases they contain. | This makes behaviour harder to predict, reproduce or verify. | Defend assumptions and solve an unseen task. |

## 13. Retrieval and explain-back

1. Which four checks does this gate run?
2. How do you prove money precision?
3. What is the first sign of a logic defect?

Explain how you would find the earliest incorrect value in a multi-function pipeline.

## 14. Completion criteria

- [ ] I completed the unseen task without following a step-by-step solution.
- [ ] I tested invariants, invalid inputs and boundaries.
- [ ] I defended the money and rounding policy.
- [ ] I checked statistics against hand calculations.
- [ ] I ran the complete suite from a clean checkout.
- [ ] I diagnosed and fixed the planted defect.
- [ ] I submitted every required evidence item.

## 15. Assessment evidence

A-002: submit the CLI finance logic, full tests, invariant table, pseudocode/trace, money and rounding policy, hand calculations, statistics report and debugging note. The assessment rubric sets the pass rule. This package is a draft and has not been human-approved.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Completes P-001:M-01 (CLI finance logic with decimal money and summary math).
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md and the primary references from DAY-009 through DAY-019. Technical and pedagogical review of the complete M02 sequence is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Completes P-001:M-01 (CLI finance logic with decimal money and summary math).
- **Transfer from:** Prior build: DAY-012, DAY-015, DAY-017, DAY-019
- **Transfer concept:** correctness
- **Transfer reason:** P-001:M-02 packages the certified logic and must keep these correctness properties.
- **Transfer to:** P-001:M-02 - Validated, tested, packaged Python module
- **Recall prompts:** Which four checks does this gate run? | How do you prove money precision? | What is the first sign of a logic defect?
- **Integration checkpoint:** Commit the P-001:M-01 deliverable; M03 packages it.
- **Failure experiment:** Remove the rounding policy and show which gate check fails.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-020 M02 module gate. Include source, tests, policy notes and assessment evidence. Do not mark the gate passed until an assessor has applied the rubric.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-020"`.
## 20. Instructor solution

The assessment reference is A-002. The gate helper in solution/module_gate.py checks only whether evidence files are present; it cannot certify the quality of the learner's code or explanations.
