---
day_id: DAY-005
title: "Git as a safety net"
stage: A
module: 1
mandatory_disciplines: ["D-012"]
prerequisites: ["DAY-004"]
lesson_type: introduction
related_projects: []
practical_exercises: ["LAB-005"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Makes P-001 changes reviewable and reversible before the finance logic lands."
transfer_from: "Prior build: DAY-004"
transfer_to: "DAY-006 - Lightweight problem framing and acceptance criteria"
recall_prompts:
  - "What does a commit capture?"
  - "How does a branch isolate an experiment?"
  - "Why is deleting a committed secret insufficient?"
integration_checkpoint: "Commit the repository with .gitignore and a merge; DAY-006 treats commits as scope records."
failure_experiment: "Commit a fake secret, show it in history, then remove it and explain why rotation, not just deletion, is required."
---

# DAY-005 — Git as a safety net

## Why this matters

When code changes, you need a reliable way to see what changed, keep experiments separate and return to a known version. Git records snapshots called commits. A branch gives you a separate line of work. A diff shows the changes between versions.

Git does not automatically make a change correct, and a commit is not a backup of every file on your computer. It is a history of the files you chose to track.

## Learning outcomes

You will be able to:
- Initialize a repository and create a meaningful commit.
- Read a diff before committing.
- Create a branch, make a change and merge it.
- Recover a deleted tracked file.
- Keep virtual environments and secrets out of version control.

## The safe-change loop

```mermaid
flowchart TD
    A["Edit a small set of files"] --> B["Inspect git status"]
    B --> C["Review git diff"]
    C --> D{"Does the diff contain only intended changes?"}
    D -->|No| A
    D -->|Yes| E["Stage selected files"]
    E --> F["Commit with a clear message"]
    F --> G["Verify the repository state"]
```

## Guided build

In your project folder:

```bash
git init
git status
git add README.md
git diff --cached
git commit -m "docs: add project overview"
git switch -c experiment/update-overview
```

Edit the README, inspect `git diff`, then commit the change. Switch back to the main branch and merge your experiment:

```bash
git switch main
git merge experiment/update-overview
git log --oneline --graph --decorate
```

If your initial branch is named `master`, use that name instead of `main`.

## Ignore generated and private files

Create `.gitignore`:

```gitignore
.venv/
__pycache__/
*.py[cod]
.env
.env.*
!.env.example
```

A `.gitignore` rule prevents untracked matching files from being added by ordinary `git add`. It does not remove a file that Git already tracks.

## Secret safety

Never use a real password or API key in this exercise. Use only an obviously fake marker such as `DEMO_API_KEY=not-a-real-secret`. The starter scanner is a teaching aid: it looks for common assignment patterns, but it can miss secrets and can report harmless examples. It is not a replacement for a dedicated secret scanner.

If a real credential is committed, deleting the latest copy is not enough: the credential may remain in history or copies. Revoke or rotate it first, then follow the repository's incident process.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: commit graph shows the branch and merge; deleted file is recovered; ignore rules exclude local environment and fake secrets are not committed.
- The learner explains why deleting a committed secret does not erase history.


Delete a tracked file and recover it from the previous commit. Then create a deliberate text conflict on two branches and resolve it. After merging, run the project tests and inspect the final diff.

## Failure experiment

Add the fake marker to a tracked file, commit it, then remove it in a later commit. Inspect the earlier commit to prove the value remains in history. Do not put any real credential in Git history.

## Deliverable and transfer

Complete LAB-005: commit the environment setup, add a suitable `.gitignore`, create and merge a branch, recover a deleted file, and write a short note explaining the fake-secret experiment. DAY-006 uses commit history as a record of scope and acceptance decisions.

## Official references

- [Pro Git: Getting Started](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
- [Pro Git: Recording Changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [GitHub: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Git as a safety net

Use Git to make changes reviewable, reversible and safe to share. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Create a repository and commit a coherent change with a clear message
- Use diffs and branches to keep experiments separate
- Merge a branch and resolve a simple conflict

## Prerequisites

- Complete DAY-004 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| repository | A project folder tracked by Git. | A Git database and working tree recording versioned content and history. |
| commit | A saved snapshot in Git history. | An immutable Git object identifying a project tree and its parents. |
| branch | A named line of development. | A movable Git reference to a commit. |
| merge | Combining changes from different branches. | A Git operation that integrates histories and may create a merge commit. |
| diff | A view of changes between versions. | A line-oriented representation of differences between file contents or trees. |

## First-principles explanation

Git stores project history as a sequence of commits. A commit points to a snapshot of tracked files and records metadata such as its parent commit and message. A branch is a movable name pointing to a commit; it lets you develop a change without moving the main line forward immediately. A diff shows how content differs between versions, which makes it possible to review the exact change before saving it. A merge combines histories and may require a person to resolve conflicting edits. Git tracks only the files you add; a .gitignore rule does not remove a file already tracked. A committed credential can remain in earlier history and in clones, so deleting the latest copy is not sufficient. Use fake values in exercises, prevent secrets from being committed, and rotate any real credential that is exposed.


Git's working tree contains your current files; the staging area records the exact changes prepared for the next commit. Git stores content as objects: blobs represent file contents, trees represent directories, and commits point to trees and parent commits. HEAD identifies the current checkout. A branch is a reference that moves as new commits are created. Merge uses shared history to combine branches; conflicts occur when Git cannot safely choose between edits. Restore, revert, reset, rebase and cherry-pick have different history effects. The reflog can help locate recently moved references. Review the staged diff, not only the working-tree diff, before committing.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Edit files"] --> B["Review diff"]
    B --> C{"Only intended changes?"}
    C -->|Yes| D["Commit"]
    C -->|No| A
    D --> E["Branch and merge safely"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
values = [1, 2, 3]
print(sum(values))
# Expected output: 6
```

**Expected output**

```text
6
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

1. Initialize a disposable Git repository.
2. Commit one coherent change and inspect its diff.
3. Create a branch, merge it and inspect the resulting history.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: commit graph shows the branch and merge; deleted file is recovered; ignore rules exclude local environment and fake secrets are not committed.
- The learner explains why deleting a committed secret does not erase history.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- What does a commit capture?
- How does a branch isolate an experiment?
- Why does deleting a committed secret not erase it from history?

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

This foundation supports P-001 (Personal Finance Manager): Makes P-001 changes reviewable and reversible before the finance logic lands. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Makes P-001 changes reviewable and reversible before the finance logic lands.

**transfer_from:** Prior build: DAY-004

**transfer_to:** DAY-006 - Lightweight problem framing and acceptance criteria

**recall_prompts:**
- What does a commit capture?
- How does a branch isolate an experiment?
- Why is deleting a committed secret insufficient?

**integration_checkpoint:** Commit the repository with .gitignore and a merge; DAY-006 treats commits as scope records.

**failure_experiment:** Commit a fake secret, show it in history, then remove it and explain why rotation, not just deletion, is required.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-005 practice"
```
