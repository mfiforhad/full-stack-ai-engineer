---
day_id: DAY-008
title: "Module gate - foundations"
stage: A
module: 1
mandatory_disciplines: ["D-012"]
prerequisites: ["DAY-004","DAY-005","DAY-007"]
lesson_type: assessment
related_projects: []
practical_exercises: ["LAB-008"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Certifies the environment, version-control and secret baseline P-001 needs."
transfer_from: "Prior build: DAY-004, DAY-005, DAY-007"
transfer_to: "P-001:M-01 - CLI finance logic with decimal money and summary math"
recall_prompts:
  - "Which four foundations does this gate check?"
  - "How do you prove reproducibility?"
  - "What is the first thing to check when setup fails?"
integration_checkpoint: "Commit the gate evidence; M02 begins with variables and types."
failure_experiment: "Remove one foundation (for example the lockfile) and show which later step breaks."
---

# DAY-008 — Module gate - foundations

## 1. Context — the problem

Before programming logic begins, you need to prove that your working environment, version-control habits, debugging routine and secret hygiene work together. Certifies the environment, version-control and secret baseline P-001 needs.

## 2. Measurable learning outcomes

- Demonstrate a reproducible setup, version-control habit, debugging routine and secret hygiene in one project.
- Explain each foundation choice and its failure mode.
- Pass the module gate without assistance.

## 3. Prerequisites

- DAY-004: complete the lesson and keep its evidence.
- DAY-005: complete the lesson and keep its evidence.
- DAY-007: complete the lesson and keep its evidence.
- A working Python 3 installation, editor and terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| reproducibility | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| version control | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| debugging | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| secret hygiene | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| gate evidence | A basic word for one part of the task; use it precisely in your explanation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A gate is not a reading quiz. It asks you to perform the work without step-by-step instructions and show evidence. This gate checks four foundations: rebuild the environment, show a meaningful Git history, diagnose a planted bug and produce a clean secret-scan result. Each check has a pass condition. A checklist helps you remember the evidence, but it does not do the work for you. If one check fails, record the failure, fix the cause and repeat the entire affected check from a clean state.

Work from observable behaviour. Predict what the program should do, run it, compare the result, and explain any difference before editing.

A module gate checks the ability to reproduce work without relying on yesterday's shell session or a memorized command sequence. Each evidence item should be independently inspectable: setup log, commit history, debugging note and scan result. Presence checks are only structural checks; they cannot tell whether a learner's explanation is correct or whether a secret scanner is effective. An assessor must inspect the work and use the rubric. If a critical criterion fails, remediation should target that skill and a new task should be used for retesting.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

~~~mermaid
flowchart TD
    A[Start from a clean checkout] --> B[Rebuild the environment]
    B --> C[Inspect Git history and diff]
    C --> D[Debug a planted defect]
    D --> E[Run secret scan]
    E --> F{All evidence passes?}
    F -->|Yes| G[Submit gate evidence]
    F -->|No| H[Record gap and remediate]
    H --> B
~~~

Text equivalent: Start clean, prove setup, Git, debugging and secret hygiene. If any check fails, fix it and repeat the affected checks before submission.

## 7. Small example

Create a folder containing setup instructions, a lock snapshot, a Git log, a short debug note and a scan result. From a fresh clone, rebuild the environment and verify each artifact rather than trusting yesterday's terminal session.



Run this tiny Python example:

```python
checks = [True, True, True, True]
print(all(checks))
```

Expected output:

```text
True
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the explanation and run the small example. | Prediction and observation. |
| 90 min | Complete the guided implementation. | Working code and command log. |
| 75 min | Attempt the independent challenge. | Your own solution and acceptance checks. |
| 45 min | Test normal, invalid and boundary cases. | Test output and defect note. |
| 30 min | Recall and explain the model without notes. | Written answers. |
| 15 min | Review and commit. | Focused Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

~~~bash
python -m unittest discover -s tests -v
~~~

Run the gate checklist against the P-001 starter: rebuild the environment, show the commit graph, debug one planted bug and clear the secret scan.

1. Read the starter and describe its inputs and outputs.
2. Implement the smallest function first.
3. Run one normal case, then one edge case.
4. Run the full test suite and fix the first failing assertion.
5. Compare with the reference solution only after your attempt.


## 10. Independent challenge

Given a broken starter, find and fix setup, permission, Git and secret problems without a checklist. Write down the order you used and why.

Acceptance criteria:
- The expected normal case works.
- Edge cases are handled deliberately.
- At least one new test is added by you.
- You can explain why the result is correct without reading the solution.

## 11. Testing and debugging

Verify the gate checklist end to end from a clean checkout. Remove one foundation, such as the lock snapshot, and confirm the correct check fails instead of reporting a false pass.

Run:
~~~bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-008/tests -v
~~~

When a test fails, reproduce the smallest case, inspect the input and output, state a hypothesis, change one thing and rerun the complete suite.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Better approach |
| --- | --- | --- | --- |
| Skipping an edge case. | A normal example does not prove the boundary behaviour. | This makes behaviour harder to predict, reproduce or verify. | Test empty, one-item and boundary inputs. |
| Relying on a vague result. | Another person cannot independently verify it. | This makes behaviour harder to predict, reproduce or verify. | Use observable outcomes and explicit assertions. |
| Fixing only the visible symptom. | The same defect may remain in another path. | This makes behaviour harder to predict, reproduce or verify. | Add a regression test and rerun the full suite. |

## 13. Retrieval and explain-back

1. Which four foundations does this gate check?
2. How do you prove reproducibility?
3. What is the first thing to check when setup fails?

Explain the diagram to a beginner. Give one example that would cause the process to take a different branch.

## 14. Completion criteria

- [ ] I can explain the outcomes in my own words.
- [ ] I completed the guided work.
- [ ] I attempted the independent challenge.
- [ ] I ran normal, invalid and boundary tests.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed the evidence.

## 15. Assessment evidence

A-001: submit the code, tests, observed results and explain-back. Daily work is preparation, not a human-approved gate pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Certifies the environment, version-control and secret baseline P-001 needs.
No project milestone is assigned to this day in the current day map.

## 17. References and verification

See resources.md. Confirm version-specific behaviour against your installed Python version. Independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Certifies the environment, version-control and secret baseline P-001 needs.
- **Transfer from:** Prior build: DAY-004, DAY-005, DAY-007
- **Transfer concept:** reproducibility
- **Transfer reason:** The gate certifies the reproducible baseline P-001:M-01 builds on.
- **Transfer to:** P-001:M-01 - CLI finance logic with decimal money and summary math
- **Recall prompts:** Which four foundations does this gate check? | How do you prove reproducibility? | What is the first thing to check when setup fails?
- **Integration checkpoint:** Commit the gate evidence; M02 begins with variables and types.
- **Failure experiment:** Remove one foundation (for example the lockfile) and show which later step breaks.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-008 module gate - foundations. Commit source, tests and evidence; exclude local environment files and credentials.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-008"`.
## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one approach; explain any alternative that also meets the acceptance criteria.
