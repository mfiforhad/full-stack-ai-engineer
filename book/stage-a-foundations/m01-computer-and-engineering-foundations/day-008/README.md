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

Ask someone who has not watched you work to follow your setup instructions from a clean copy. Record every missing step they encounter and repair the instructions. This tests whether your process is reproducible for another person, not only familiar to you.

## Transfer to the next build

Commit the gate evidence. The next module begins programming logic and uses this safe, reproducible environment as its foundation.

**Review state:** drafted; assessment and human review still required.
