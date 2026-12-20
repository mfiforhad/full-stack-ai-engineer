---
day_id: DAY-008
title: "Module gate - foundations"
stage: A
module: 1
mandatory_disciplines: [D-012]
prerequisites: [DAY-004, DAY-005, DAY-007]
lesson_type: assessment
related_projects: []
practical_exercises: [LAB-008]
assessment_ids: [A-001]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Before programming logic begins, you need to prove that your working environment, version-control habits, debugging routine and secret hygiene work together."
project_application: "Certifies the environment, version-control and secret baseline P-001 needs."
transfer_from: "Prior build: DAY-004, DAY-005, DAY-007"
transfer_to: "P-001:M-01 - CLI finance logic with decimal money and summary math"
recall_prompts:
  - "Which four foundations does this gate check?"
  - "How do you prove reproducibility?"
  - "What is the first thing to check when setup fails?"
integration_checkpoint: "Commit the gate evidence; M02 begins with variables and types."
failure_experiment: "Remove one foundation, such as the lock snapshot, and show which gate check fails."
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

| Term | Meaning |
|---|---|
| reproducibility | A basic word for one part of the task; use it precisely in your explanation. |
| version control | A basic word for one part of the task; use it precisely in your explanation. |
| debugging | A basic word for one part of the task; use it precisely in your explanation. |
| secret hygiene | A basic word for one part of the task; use it precisely in your explanation. |
| gate evidence | A basic word for one part of the task; use it precisely in your explanation. |

## 5. First-principles explanation

A gate is not a reading quiz. It asks you to perform the work without step-by-step instructions and show evidence. This gate checks four foundations: rebuild the environment, show a meaningful Git history, diagnose a planted bug and produce a clean secret-scan result. Each check has a pass condition. A checklist helps you remember the evidence, but it does not do the work for you. If one check fails, record the failure, fix the cause and repeat the entire affected check from a clean state.

Work from observable behaviour. Predict what the program should do, run it, compare the result, and explain any difference before editing.

## 6. Visual model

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

## 12. Common mistakes

| Mistake | Why it fails | Better approach |
|---|---|---|
| Skipping an edge case. | A normal example does not prove the boundary behaviour. | Test empty, one-item and boundary inputs. |
| Relying on a vague result. | Another person cannot independently verify it. | Use observable outcomes and explicit assertions. |
| Fixing only the visible symptom. | The same defect may remain in another path. | Add a regression test and rerun the full suite. |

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

## 16. Project connection

Certifies the environment, version-control and secret baseline P-001 needs.

## 17. References and verification

See resources.md. Confirm version-specific behaviour against your installed Python version. Independent review is pending.

## 18. Transfer to the Next Build

- **Transfer from:** Prior build: DAY-004, DAY-005, DAY-007
- **Transfer to:** P-001:M-01 - CLI finance logic with decimal money and summary math
- **Recall prompts:** Which four foundations does this gate check? | How do you prove reproducibility? | What is the first thing to check when setup fails?
- **Integration checkpoint:** Commit the gate evidence; M02 begins with variables and types.
- **Failure experiment:** Remove one foundation, such as the lock snapshot, and show which gate check fails.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-008 module gate - foundations. Commit source, tests and evidence; exclude local environment files and credentials.

## 20. Instructor solution

The complete reference implementation is in solution/. It demonstrates one approach; explain any alternative that also meets the acceptance criteria.
