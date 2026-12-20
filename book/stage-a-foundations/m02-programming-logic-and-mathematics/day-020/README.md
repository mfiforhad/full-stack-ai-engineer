---
day_id: DAY-020
title: "Module gate - programming logic and mathematics"
stage: A
module: 2
mandatory_disciplines: [D-003, D-016]
prerequisites: [DAY-012, DAY-015, DAY-017, DAY-019]
lesson_type: assessment
related_projects: [P-001:M-01]
practical_exercises: [LAB-020]
assessment_ids: [A-002]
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

# DAY-020 — Module gate: programming logic and mathematics

## 1. Context — the problem

You have practised types, conditions, loops, functions, invariants, collections, algorithms, rates, decimal money and statistics. The gate asks you to use those skills independently on a finance task you have not memorized. It is not enough for the code to run once: you must defend the rules, test the boundaries and explain why the numbers are correct.

## 2. Measurable learning outcomes

- Demonstrate correct logic, edge cases, precision and statistics without assistance.
- Defend every numeric policy choice.
- Pass the M02 gate.

## 3. Prerequisites

- DAY-012: preconditions, postconditions and invariants.
- DAY-015: pseudocode, algorithm tracing and boundary behaviour.
- DAY-017: Decimal money and rounding.
- DAY-019: integrated numeric review and regression diagnosis.

## 4. Key vocabulary

| Term | Meaning |
|---|---|
| Gate assessment | A practical demonstration of independent competence. |
| Evidence | A file, test result, trace or explanation that another person can inspect. |
| Remediation | Focused practice on a failed criterion before a retest. |
| Retest | A new task that checks the same skill without reusing the original answer. |

## 5. First-principles explanation

A module gate checks whether you can transfer the ideas to a new problem. You should be able to read an unfamiliar input, identify its types, trace the logic, state invariants, choose an algorithm, calculate money under an explicit policy and summarize data without misleading the reader. Each claim needs evidence. A test result supports one behaviour; a hand calculation independently checks a numeric result; an explain-back shows that you understand why the implementation works. If a critical criterion fails, the correct outcome is remediation and a fresh retest, not a softened rubric.

## 6. Visual model

~~~mermaid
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
~~~

Text equivalent: model the task, implement it, apply numeric rules, verify with tests and hand calculations, then either submit evidence or remediate and retest.

## 7. Small example

For a ledger with 1,000, 2,500 and 500 cents, calculate the total (4,000 cents) and mean (1,333.333… cents) by hand. State how the mean will be displayed and rounded. Then compare the program's result with your independent calculation.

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
~~~bash
python -m unittest discover -s book/stage-a-foundations/m02-programming-logic-and-mathematics/day-020/tests -v
~~~

The helper in this package checks for required evidence files. It does not grade the correctness of the complete finance application; that requires the independent A-002 rubric and assessor review.

## 12. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Passing only the happy path. | It does not prove edge-case behaviour. | Include invalid and boundary tests. |
| Using float for money. | Decimal fractions may be approximated. | Use Decimal or integer minor units and a written policy. |
| Reporting mean without context. | Skew can make it misleading. | Compare mean and median and describe the sample. |
| Treating a green test suite as full competence. | Tests cover only the cases they contain. | Defend assumptions and solve an unseen task. |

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

## 16. Project connection

Completes P-001:M-01 (CLI finance logic with decimal money and summary math). The next milestone packages the validated logic into a reusable Python module.

## 17. References and verification

See resources.md and the primary references from DAY-009 through DAY-019. Technical and pedagogical review of the complete M02 sequence is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-012, DAY-015, DAY-017, DAY-019
- **Transfer to:** P-001:M-02 - Validated, tested, packaged Python module
- **Recall prompts:** Which four checks does this gate run? How do you prove money precision? What is the first sign of a logic defect?
- **Integration checkpoint:** Commit the P-001:M-01 deliverable; M03 packages it.
- **Failure experiment:** Remove the rounding policy and show which gate check fails.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-020 M02 module gate. Include source, tests, policy notes and assessment evidence. Do not mark the gate passed until an assessor has applied the rubric.

## 20. Instructor solution

The assessment reference is A-002. The gate helper in solution/module_gate.py checks only whether evidence files are present; it cannot certify the quality of the learner's code or explanations.
