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
