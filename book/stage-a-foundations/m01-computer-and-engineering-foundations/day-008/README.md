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

# DAY-008 — Module gate: computer and engineering foundations

## Purpose

This is an individual practical checkpoint. It checks whether you can set up a small project, inspect and change files safely, use Git, and debug a failure. Do not treat the gate as a race. Clear evidence matters more than speed.

## Outcomes

You must demonstrate:
- A correct high-level model of a running program.
- Project-relative path handling and basic permission awareness.
- A reproducible Python environment.
- A clean Git history with a branch and merge.
- A repeatable debugging routine and safe handling of configuration.

## Gate sequence

```mermaid
flowchart TD
    A["Start from a clean project copy"] --> B["Explain process and file model"]
    B --> C["Repair a project-relative path"]
    C --> D["Rebuild the environment"]
    D --> E["Inspect Git history and merge a branch"]
    E --> F["Debug a planted defect"]
    F --> G["Run a fake-secret scan"]
    G --> H["Submit evidence and self-review"]
```

## Candidate task

Starting from a clean copy of your work:
1. Draw the source → process → memory → CPU → output model and explain its limits.
2. Repair a file path that fails when the current working directory changes.
3. Recreate the virtual environment from the committed setup instructions.
4. Create a branch, make one coherent change, merge it, and show the commit graph.
5. Debug a planted defect. Record reproduction steps, hypothesis, correction and regression test.
6. Use a fake secret marker only; demonstrate that your scan detects it and that the marker is not left in the final repository.

## Evidence checklist

- [ ] Exact commands and observed outputs.
- [ ] Path table showing working directory, requested path and resolved path.
- [ ] Python version and clean environment rebuild record.
- [ ] Git graph and merge diff.
- [ ] Debugging note with a regression test.
- [ ] Fake-secret scan result and clean Git status.

## Assessment rules

The module assessment A-001 defines the detailed rubric and pass threshold. A screenshot alone is not enough: the assessor must be able to repeat the commands or inspect the submitted files. Never submit real credentials. If a critical area fails, complete targeted practice and retake with a different defect or input set.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: setup, Git, debugging and secret-scan evidence are all present and pass their commands.
- The learner removes one item and demonstrates that the gate fails closed.


Ask someone who has not watched you work to follow your setup instructions from a clean copy. Record every missing step they encounter and repair the instructions. This tests whether your process is reproducible for another person, not only familiar to you.

## Transfer to the next build

Commit the gate evidence. The next module begins programming logic and uses this safe, reproducible environment as its foundation.

**Review state:** drafted; assessment and human review still required.


## Context — the problem

**Canonical day-map title:** Module gate - foundations

Demonstrate that the M01 foundations work together in a clean, independently repeatable task. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Demonstrate a reproducible setup, version-control habit, debugging routine and secret hygiene in one project
- Explain each foundation choice and its failure mode
- Pass the module gate without assistance

## Prerequisites

- Complete DAY-004, DAY-005, DAY-007 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| reproducibility | The ability to repeat setup and get comparable results. | The property that documented inputs and environment recreate a build or experiment. |
| version control | A way to record and compare changes over time. | A system that stores revisions and supports branching, merging and recovery. |
| debugging | A method for finding the cause of wrong behaviour. | A disciplined process of reproducing, observing, hypothesizing and verifying a defect. |
| secret hygiene | Habits that keep credentials private. | Practices for storing, accessing, rotating and preventing disclosure of secrets. |

## First-principles explanation

A module gate is a practical check that several earlier skills work together. A checklist can show whether required evidence is present, but a checkbox alone does not prove competence. A clean environment rebuild demonstrates reproducibility; a Git graph demonstrates version-control activity; a debugging note shows a defect was reproduced and diagnosed; and a scan result shows how a fake credential pattern is detected. Each item needs an observable artifact or repeatable command. A gate should fail closed: if required evidence is missing or explicitly false, the result must not be reported as a pass. The assessor should inspect the work, vary an input and ask the learner to explain the choices. Automated checks can confirm structure and test results, while human review is still needed to judge understanding and independent problem solving.


A rubric defines criteria, weights and the evidence required for a pass. A gate should fail closed: missing evidence or a critical failed criterion cannot be silently counted as success. A clean checkout and repeatable command make setup evidence reproducible. A separate assessor checks whether the learner can explain the work and adapt it to an unseen input. If a criterion fails, targeted remediation identifies the missing skill; a retest uses a different case to check transfer rather than memorization. This distinguishes artifact presence, automated test success and demonstrated competence. Record the candidate's artifacts, test output, assessor decision and any retest result so the gate remains auditable.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Collect required evidence"] --> B["Check every required item"]
    B --> C{"All items present and true?"}
    C -->|Yes| D["Ready for assessor review"]
    C -->|No| E["Targeted remediation"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
required = {"setup", "git"}
checks = {"setup": True, "git": True}
print(all(checks.get(item) is True for item in required))
# Expected output:
# True
```

**Expected output**

```text
True
```

## Learning plan

| Time | Activity | Evidence |
|---|---|---|
| 30 min | Recall prerequisites and read the lesson | Three written predictions |
| 60 min | Work through the small example | Command and observed output |
| 90 min | Complete the guided implementation | Working code or documented workflow |
| 90 min | Attempt the independent challenge | Tests and acceptance evidence |
| 30 min | Review mistakes and explain the result | Short learning note |

## Guided implementation

1. Start from a clean copy of the foundations project.
2. Collect each required artifact and run its command.
3. Mark evidence present only after inspecting the output.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: setup, Git, debugging and secret-scan evidence are all present and pass their commands.
- The learner removes one item and demonstrates that the gate fails closed.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- Which evidence proves a clean setup?
- What is the difference between an automated check and an assessor decision?
- What happens when a required gate item is missing?

## Completion criteria

- [ ] I can explain the main idea without reading the lesson aloud.
- [ ] I completed the guided implementation and ran its command.
- [ ] I attempted the independent challenge and met its acceptance criteria.
- [ ] I tested normal, invalid and boundary cases.
- [ ] I recorded one failure, my hypothesis, the correction and the regression result.

## Assessment evidence

**Assessment package:** A-001


**Pass rule:** the learner must provide observable artifacts for every listed outcome, and all required tests for normal, invalid and boundary cases must pass. A screenshot or a copied solution alone is not sufficient. The assessor may change the input and ask the learner to explain the result.

## Project connection

This foundation supports P-001 (Personal Finance Manager): Certifies the environment, version-control and secret baseline P-001 needs. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Certifies the environment, version-control and secret baseline P-001 needs.

**transfer_from:** Prior build: DAY-004, DAY-005, DAY-007

**transfer_to:** P-001:M-01 - CLI finance logic with decimal money and summary math

**recall_prompts:**
- Which four foundations does this gate check?
- How do you prove reproducibility?
- What is the first thing to check when setup fails?

**integration_checkpoint:** Commit the gate evidence; M02 begins with variables and types.

**failure_experiment:** Remove one foundation (for example the lockfile) and show which later step breaks.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-008 practice"
```
