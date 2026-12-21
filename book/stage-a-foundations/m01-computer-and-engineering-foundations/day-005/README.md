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

## 1. Context — the problem

A program changes every time you fix a bug, add a feature or update setup instructions. Without a record of those changes, it is hard to know what changed, why it changed or how to return to a working version. Git records snapshots of a project so you can review work, isolate experiments and recover from mistakes. This lesson puts the DAY-004 environment setup under version control before the Personal Finance Manager gains business logic.

## 2. Measurable learning outcomes

- Create a repository and commit a coherent change with a clear message.
- Use diffs and branches to keep experiments separate.
- Merge a branch and resolve a simple conflict.

## 3. Prerequisites

- DAY-004: a project folder, setup instructions and a virtual environment.
- Git installed and available from the terminal.
- A disposable practice repository. Do not experiment with real secrets or an important repository.

## 4. Key vocabulary

| Term | Plain-language meaning | Technical meaning |
|---|---|---|
| Repository | A project folder whose history Git records. | A database of objects and references describing tracked content and history. |
| Working tree | The files you are currently editing. | The checked-out representation of project files. |
| Staging area | The exact changes you propose to save next. | The index used to construct the next commit. |
| Commit | A named snapshot of tracked content. | An immutable object referencing a tree, parent commit(s), author and message. |
| Branch | A movable name for a line of work. | A reference to a commit, commonly advanced as new commits are made. |
| Merge | Bring two lines of work together. | A resulting history that combines parent histories. |
| Diff | A comparison showing which lines changed. | A textual comparison between two repository states. |

## 5. First-principles explanation

Git does not automatically save every file on your computer. It records content that you add to the repository and stage for a commit. The working tree is where you edit. The staging area is where you select the changes that belong together. A commit stores that snapshot and points to its parent commit. A branch is a lightweight name that points to a commit; it lets you experiment without immediately changing the main line. When histories diverge, a merge combines them. If both branches edit the same lines, Git may ask you to resolve the conflict.

Git history is not a secret manager. If a credential is committed, deleting it in a later commit does not remove the earlier object from history or copies already made by others. Revoke or rotate a real exposed credential immediately; never use a real credential in this exercise. A .gitignore file helps prevent common local files from being staged, but it does not untrack a file that is already tracked.

A commit is a snapshot, not a live backup of every file on the computer. Only tracked and staged content enters the commit. A branch is a reference to a commit, so switching branches changes which snapshot is checked out. A merge may combine independent changes or require a human to choose how overlapping edits should be reconciled. Ignore rules affect untracked files; they do not erase previously committed data. Repository history can be copied or cached, so a leaked credential must be revoked rather than merely deleted.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Edit working tree] --> B[Inspect diff]
    B --> C[Stage intended files]
    C --> D[Commit snapshot]
    D --> E[Create or switch branch]
    E --> F[Make isolated change]
    F --> G[Merge and resolve conflicts]
    G --> H[Verify final tree]
```

The sequence is: edit, inspect, select, commit, branch, change, merge and verify. A commit records a chosen project state; a branch gives an experiment its own line of history.

## 7. Small example

In a disposable folder, run git init, create README.md, then run git status, git diff, git add README.md and git commit -m "docs: add project readme". Run git log --oneline --graph --decorate --all to see the commit. The staging step selects what enters the snapshot.



Run this tiny Python example:

```python
steps = ["edit", "stage", "commit"]
print(" -> ".join(steps))
```

Expected output:

```text
edit -> stage -> commit
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Learn the working tree, index, commit and branch model. | A labelled Git state diagram. |
| 90 min | Initialize a repo, stage, commit and inspect diffs. | First commit and command log. |
| 75 min | Branch, change a file, merge and resolve a conflict. | Commit graph and conflict note. |
| 45 min | Recover a deleted file and inspect ignored files. | Recovery commands and .gitignore. |
| 30 min | Answer recall prompts and explain secret-history risk. | Explain-back note. |
| 15 min | Review and commit the lesson evidence. | Focused checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```

1. Create a disposable repository and copy the DAY-004 setup files into it.
2. Create a .gitignore containing .venv/, .env, __pycache__/ and *.pyc.
3. Run git status and inspect the untracked files.
4. Stage only the intended setup files. Run git diff --cached before committing.
5. Commit with a message that describes the change, not merely “update”.
6. Create a branch named experiment/readme, change one file and commit.
7. Switch back to the main branch and merge the experiment branch.
8. Create a second branch that changes the same line differently. Merge it and resolve the conflict.
9. Delete a tracked file and restore it from the last commit. Confirm the final working tree is clean.


## 10. Independent challenge

Recover a file deleted in an earlier commit without resetting the whole branch. Then explain the difference between restoring a file and resetting a branch.

**Acceptance criteria**
- The deleted file is restored from a prior commit without resetting the branch.
- A branch and merge are visible in the commit graph.
- The merge conflict is resolved and the final tests pass.
- The .gitignore excludes the virtual environment and local secrets.

## 11. Testing and debugging

Run the lesson checks:

```bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-005/tests -v
```

Also run git status --short, git diff, git diff --cached and git log --oneline --graph --all. A clean status does not prove that the right files were committed; inspect the commit diff.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Symptom | Cause | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| A file is missing from the commit. | It was not staged. | This makes behaviour harder to predict, reproduce or verify. | Inspect status and stage the intended path. |
| A secret still appears in history. | A later deletion does not erase earlier commits. | This makes behaviour harder to predict, reproduce or verify. | Revoke or rotate the credential; follow a reviewed history-removal process if required. |
| A virtual environment appears in Git. | It was tracked before .gitignore was added or the ignore rule is wrong. | This makes behaviour harder to predict, reproduce or verify. | Remove it from the index and keep it ignored. |
| A merge loses a change. | Conflict resolution was not checked. | This makes behaviour harder to predict, reproduce or verify. | Inspect the merged file and run the tests. |

## 13. Retrieval and explain-back

1. What does a commit capture?
2. How does a branch isolate an experiment?
3. Why does deleting a committed secret not erase its history?

Explain the difference between the working tree, staging area and commit using one file you changed today.

## 14. Completion criteria

- [ ] I can describe the working tree, staging area and commit.
- [ ] I inspected a diff before committing.
- [ ] I created and merged a branch.
- [ ] I resolved a deliberate conflict and verified the result.
- [ ] I recovered a deleted file without resetting the branch.
- [ ] I explained why .gitignore is not a secret-removal tool.
- [ ] I committed the evidence.

## 15. Assessment evidence

A-001: submit the commit graph, conflict-resolution diff, recovery note, .gitignore and a short explanation of secret exposure in Git history. This evidence prepares for the module gate; it is not a human-approved pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Makes P-001 changes reviewable and reversible before the finance logic lands.
No project milestone is assigned to this day in the current day map.

## 17. References and verification

See resources.md. Git command behaviour should be checked against the installed Git version. Independent technical and pedagogical review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Makes P-001 changes reviewable and reversible before the finance logic lands.
- **Transfer from:** Prior build: DAY-004
- **Transfer concept:** commit
- **Transfer reason:** DAY-006 uses commit history as the record of scope and acceptance decisions.
- **Transfer to:** DAY-006 - Lightweight problem framing and acceptance criteria
- **Recall prompts:** What does a commit capture? | How does a branch isolate an experiment? | Why is deleting a committed secret insufficient?
- **Integration checkpoint:** Commit the repository with .gitignore and a merge; DAY-006 treats commits as scope records.
- **Failure experiment:** Commit a fake secret, show it in history, then remove it and explain why rotation, not just deletion, is required.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-005 git safety net. Include the .gitignore, conflict-resolution evidence and recovery note. Do not commit .venv/, .env or any real credentials.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-005"`.
## 20. Instructor solution

The reference helper in solution/repo_safety.py checks for the minimum ignore patterns. It does not replace a real secret scanner or a review of Git history.
