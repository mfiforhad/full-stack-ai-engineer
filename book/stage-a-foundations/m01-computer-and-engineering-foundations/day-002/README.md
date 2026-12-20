---
day_id: DAY-002
title: "Files, paths and permissions"
stage: A
module: 1
mandatory_disciplines: []
prerequisites: ["DAY-001"]
lesson_type: practice
related_projects: []
practical_exercises: [LAB-002]
assessment_ids: [A-001]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Keeps P-001 ledger files discoverable and protected as the project tree grows."
transfer_from: "Prior build: DAY-001"
transfer_to: "DAY-004 - Editors, environments and reproducible setup"
recall_prompts:
  - "Why can a relative path point somewhere else after `cd`?"
  - "What is the difference between a file path and an open file handle?"
  - "Why does a directory need execute/search permission on POSIX systems?"
integration_checkpoint: "Commit the repaired tree and a command/working-directory/result table. DAY-004 uses the same project-relative path discipline for environments and lockfiles."
failure_experiment: "Remove the execute/search permission bit from a directory on a POSIX system (or simulate the missing-access case in the exercise), observe the access failure, and restore the original permissions."
---

# DAY-002 — Files, paths and permissions

## 1. Context — the problem

Keeps P-001 ledger files discoverable and protected as the project tree grows. This day turns an abstract computer or engineering idea into something you can observe, run and explain. The lesson is designed for a first-time learner: follow the commands in order, change one thing at a time, and keep a record of what happened.

## 2. Measurable learning outcomes

- Resolve absolute and relative paths and explain why relative paths break when the working directory changes.
- Read and change file permissions deliberately.
- Find hidden files and explain why a tool may not see them.

## 3. Prerequisites

- **DAY-001** — complete its lesson and keep the output it asks you to save.

- Python 3 and a shell. On Windows, use PowerShell for general commands; for the Bash-specific exercise use Git Bash or WSL.
- Create a working folder for this lesson. Do not use a folder containing private files or real credentials.

## 4. Key vocabulary

| Term | Plain-language meaning | Technical meaning |
|---|---|---|
| absolute path | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| relative path | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| working directory | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| permission bits | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| hidden file | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |

## 5. First-principles explanation

A path is a name that tells the operating system where to find a file. An absolute path starts from the filesystem root (or a drive root); a relative path is interpreted from the process's current working directory. That is why `data/ledger.csv` can work from one folder and fail from another. A robust project uses a known project root or a path anchored to the script, rather than relying on whichever folder happened to launch it. On POSIX systems, permission bits describe read, write and execute/search access for owner, group and others. Windows uses a different security model, so do not treat POSIX mode bits as a complete cross-platform permission system. Hidden-file conventions also differ: on Unix-like systems a leading dot is conventional; Windows commonly uses an attribute.

Start with a prediction, then run the smallest possible example. If the result differs from your prediction, write down the exact input and output before changing anything. That habit makes debugging a process of testing explanations rather than guessing.

The current working directory belongs to the process, not to the source file. Two terminals can launch the same script with different working directories and therefore resolve the same relative path differently. A project-root strategy makes that dependency explicit. Permission bits are only one part of access control: ownership, group membership, ACLs, mount options and platform rules can also affect access. A hidden-file naming convention is not a security boundary. Test paths with temporary directories so examples do not depend on a learner's home folder.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

```mermaid
flowchart TD
    A[Program starts] --> B[Determine project root]
    B --> C[Join root with relative data path]
    C --> D{Target exists?}
    D -->|Yes| E[Check file type and access]
    D -->|No| F[Report a clear missing-path error]
    E --> G[Read the intended file]
```

Read the model from the first node to the final outcome. Each arrow means “the next step depends on the previous step”; it does not mean that the computer has only these internal steps. In plain text:     A[Program starts] --> B[Determine project root];     B --> C[Join root with relative data path];     C --> D{Target exists?};     D -->|Yes| E[Check file type and access];     D -->|No| F[Report a clear missing-path error];     E --> G[Read the intended file].

## 7. Small example

In a terminal, run `pwd` (or `Get-Location` in PowerShell), list files, change into a child directory, and list again. Compare `data/ledger.csv` with an absolute path. Create a hidden test file named `.sample` on a Unix-like system and use `ls -la` to see it.



Run this tiny Python example:

```python
from pathlib import Path
print(Path("data/ledger.csv").name)
```

Expected output:

```text
ledger.csv
```
## 8. Five-hour learning plan

| Time | Activity | Evidence to save |
|---|---|---|
| 45 min | Read the context, vocabulary and explanation; run the small example. | A short prediction and observation note. |
| 90 min | Complete the guided build in section 9. | Working starter implementation and a command log. |
| 75 min | Attempt the independent challenge without copying the solution. | Your own implementation and acceptance checklist. |
| 45 min | Run tests, debug one failure and repeat the checks. | Test output and a brief cause/fix note. |
| 30 min | Answer the recall prompts from memory and explain the model aloud. | Three answers and a short explain-back. |
| 15 min | Review the diff and make a meaningful Git checkpoint. | A commit with only the intended files. |

The five hours are a planning budget, not a reason to rush. If you need longer, record which idea needs another example.

## 9. Guided implementation

**Goal:** Build a project tree, move a sample file using both absolute and relative paths, and write a path helper that resolves a project data file without depending on the shell's current directory.

1. Open the files in `starter/` and read every function or command before editing.
2. Write down what each TODO is expected to return or do. Use the measurable outcomes above as your checklist.
3. Implement one small step at a time. Run the smallest example after each step.
4. Compare the result with the expected behaviour in the tests. If it fails, reproduce the issue with the smallest input.
5. Move your completed work into a separate copy of the solution area only after you have attempted the exercise. The `solution/` directory is the reference answer, not the starting point.

**Guided activity:** Walk through a small project tree. Resolve the same data file from two different working directories using a project-root-based path, then inspect its permission bits.

## 10. Independent challenge

Repair a dataset script that fails only when launched from a different directory. Keep the fix portable; do not hard-code your personal absolute path.

**Acceptance criteria**

- The program or command works for the normal case.
- Missing, invalid and boundary cases produce a deliberate result rather than an unexplained crash.
- You can explain the result without reading the solution.
- Your change does not rely on a personal absolute path, secret or undocumented local setting.
- Add at least one test for a case not shown in the guided example.

## 11. Testing and debugging

Run the helper from two working directories, test a hidden filename, and inspect permission bits on a temporary file. Record platform differences rather than assuming every operating system enforces permissions identically.

Run the lesson tests from the repository root:

```bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-002/tests -v
```

For the Bash pipeline lesson, run the test suite in Git Bash, WSL or another Bash environment. If Bash is not installed, run the commands manually in the shell specified by your course setup and record the equivalent exit-status behaviour.

Debugging loop:

1. Reproduce the issue with the smallest input.
2. Read the complete error message and identify the command or line that failed.
3. State one explanation that could be disproved.
4. Inspect the relevant path, value, stream, environment or Git state.
5. Change one thing, rerun the failing case, then rerun the full test suite.
6. Save the cause and fix in your learning log.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Symptom | Likely cause | This makes behaviour harder to predict, reproduce or verify. | Better response |
| --- | --- | --- | --- |
| A command works only from one folder. | It relies on the current working directory. | This makes behaviour harder to predict, reproduce or verify. | Anchor paths to a known project root and test from another folder. |
| A pipeline hides the useful error. | Standard error and standard output are being confused. | This makes behaviour harder to predict, reproduce or verify. | Capture each stream separately and inspect the exit status. |
| A setup works only on one computer. | Interpreter or dependency assumptions are undocumented. | This makes behaviour harder to predict, reproduce or verify. | Rebuild from a clean environment and record exact versions. |
| A change is hard to undo. | It was made without a small commit or branch. | This makes behaviour harder to predict, reproduce or verify. | Inspect diffs, stage intentionally and commit coherent changes. |

## 13. Retrieval and explain-back

1. Why can a relative path point somewhere else after `cd`?
2. What is the difference between a file path and an open file handle?
3. Why does a directory need execute/search permission on POSIX systems?

Explain the diagram to someone who has not read the lesson. Use one concrete example and name one limitation of the model.

## 14. Completion criteria

- [ ] I can explain each learning outcome in my own words.
- [ ] I completed the guided build without copying the solution.
- [ ] I attempted the independent challenge and checked every acceptance criterion.
- [ ] I ran the normal, invalid and boundary tests.
- [ ] I completed the failure experiment and recorded what changed.
- [ ] I answered the recall prompts without looking.
- [ ] I made a focused Git checkpoint.

## 15. Assessment evidence

**Assessment:** A-001. Submit the runnable code or command log, tests, prediction/observation table and explain-back. The module gate decides final competence; this daily evidence is preparation and is not itself a human-approved pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Keeps P-001 ledger files discoverable and protected as the project tree grows. This day establishes a reusable foundation. No project milestone is formally assigned in the day map yet; do not claim that a project milestone is complete.

## 17. References and verification

See [resources.md](resources.md). The references are official documentation. Version-specific commands must be checked against the learner's installed Python and shell. This lesson is authored but has not yet received independent technical or pedagogical review.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Keeps P-001 ledger files discoverable and protected as the project tree grows.

- **Transfer from:** Prior build: DAY-001
- **Transfer to:** DAY-004 - Editors, environments and reproducible setup
- **Recall prompts:** Why can a relative path point somewhere else after `cd`? | What is the difference between a file path and an open file handle? | Why does a directory need execute/search permission on POSIX systems?
- **Integration checkpoint:** Commit the repaired tree and a command/working-directory/result table. DAY-004 uses the same project-relative path discipline for environments and lockfiles.
- **Failure experiment:** Remove the execute/search permission bit from a directory on a POSIX system (or simulate the missing-access case in the exercise), observe the access failure, and restore the original permissions.

## 19. Git checkpoint

Suggested commit: `learn: complete DAY-002 files, paths and permissions`. Include your completed starter copy, test evidence and learning note; do not commit credentials or local virtual environments.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-002"`.
## 20. Instructor solution

The complete reference implementation is in `solution/`. It demonstrates one acceptable approach, not the only possible approach. Read it after making your own attempt, compare the reasoning and add a regression test for any mistake you made.
