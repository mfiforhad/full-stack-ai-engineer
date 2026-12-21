---
day_id: DAY-003
title: "Terminal and shell fundamentals"
stage: A
module: 1
mandatory_disciplines: []
prerequisites: ["DAY-002"]
lesson_type: practice
related_projects: []
practical_exercises: ["LAB-003"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Gives P-001 a repeatable way to export and inspect ledger summaries."
transfer_from: "Prior build: DAY-002"
transfer_to: "DAY-004 - Editors, environments and reproducible setup"
recall_prompts:
  - "What is the difference between a command and its arguments?"
  - "What does exit code 0 mean?"
  - "How do pipes move data between commands?"
integration_checkpoint: "Commit report.sh; the next day wraps it in a reproducible environment."
failure_experiment: "Drop the pipe and watch a downstream command read the wrong stream; explain the difference between stdout and stderr."
---

# DAY-003 — Terminal and shell fundamentals

## 1. Context — the problem

Gives P-001 a repeatable way to export and inspect ledger summaries. This day turns an abstract computer or engineering idea into something you can observe, run and explain. The lesson is designed for a first-time learner: follow the commands in order, change one thing at a time, and keep a record of what happened.

## 2. Measurable learning outcomes

- Compose commands with pipes and redirection.
- Read exit codes and branch on them deliberately.
- Separate a command from its arguments.

## 3. Prerequisites

- **DAY-002** — complete its lesson and keep the output it asks you to save.

- Python 3 and a shell. On Windows, use PowerShell for general commands; for the Bash-specific exercise use Git Bash or WSL.
- Create a working folder for this lesson. Do not use a folder containing private files or real credentials.

## 4. Key vocabulary

| Term | Plain-language meaning | Technical meaning |
|---|---|---|
| shell | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| command | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| argument | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| standard input | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| standard output | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| standard error | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| exit code | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| pipe | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| redirection | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |

## 5. First-principles explanation

A shell reads a command line, separates the command from its arguments, starts the requested program and reports its exit status. Programs commonly use standard input, standard output and standard error as three separate streams. A pipe connects one program's standard output to another program's standard input. Redirection sends a stream to or from a file. Exit status zero conventionally means success; a non-zero value signals that something went wrong or that a search had a particular negative result. Shell syntax differs between Bash, POSIX shells and PowerShell. This lesson uses Bash-compatible commands; on Windows use Git Bash or WSL, and learn PowerShell equivalents separately rather than pasting Bash syntax into PowerShell.

Start with a prediction, then run the smallest possible example. If the result differs from your prediction, write down the exact input and output before changing anything. That habit makes debugging a process of testing explanations rather than guessing.

A shell command is not the same thing as a shell builtin or a program installed on the machine. Quoting affects how arguments are grouped, and glob expansion may happen before a program starts. Standard output is normally used for results; standard error is normally used for diagnostics. A pipe carries bytes between processes, while redirection changes where a stream goes. Pipeline exit status can be subtle when several commands run, so use explicit shell settings and test the no-match case separately from a genuine command failure.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart LR
    A[log file] --> B[grep filters matching lines]
    B -->|stdout stream| C[sort orders lines]
    C -->|stdout stream| D[report file via redirection]
    D --> E[wc counts report rows]
    B -. exit status .-> F[Shell decides whether the pipeline succeeded]
```

Read the model from the first node to the final outcome. Each arrow means “the next step depends on the previous step”; it does not mean that the computer has only these internal steps. In plain text:     A[log file] --> B[grep filters matching lines];     B -->|stdout stream| C[sort orders lines];     C -->|stdout stream| D[report file via redirection];     D --> E[wc counts report rows].

## 7. Small example

Create transactions.csv with header id,amount,status and rows a,25,paid; b,10,pending; c,5,paid. Run bash solution/report.sh transactions.csv. The report retains the header and writes paid rows sorted by numeric amount: c,5,paid then a,25,paid. Inspect report.csv and the command's exit status.



Run this tiny Python example:

```python
lines = ["INFO ready", "ERROR timeout"]
print(sum("ERROR" in line for line in lines))
```

Expected output:

```text
1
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

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```

**Goal:** Write a shell pipeline that keeps the CSV header, filters rows whose status is paid, sorts those rows by numeric amount and writes report.csv. Missing files and unexpected headers must return a non-zero status.

1. Open the files in `starter/` and read every function or command before editing.
2. Write down the expected input, output and error behaviour for each starter command. Use the measurable outcomes above as your checklist.
3. Implement one small step at a time. Run the smallest example after each step.
4. Compare the result with the expected behaviour in the tests. If it fails, reproduce the issue with the smallest input.
5. Move your completed work into a separate copy of the solution area only after you have attempted the exercise. The `solution/` directory is the reference answer, not the starting point.

**Guided activity:** Run the Bash script against the sample CSV. Inspect how `tail`, `awk`, `sort`, output redirection and the exit status work together. Try a valid file, a header-only file, a file with no paid rows and an unexpected header.


## 10. Independent challenge

Extend the CSV report so it rejects a malformed header, preserves the header row, handles no matching rows successfully and reports the number of output rows.

**Acceptance criteria**

- The program or command works for the normal case.
- Missing, invalid and boundary cases produce a deliberate result rather than an unexplained crash.
- You can explain the result without reading the solution.
- Your change does not rely on a personal absolute path, secret or undocumented local setting.
- Add at least one test for a case not shown in the guided example.

## 11. Testing and debugging

Run with valid CSV, malformed header, no paid rows and a missing file. Record stdout, stderr, exit status and the exact contents of report.csv.

Run the lesson tests from the repository root:

```bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-003/tests -v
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

1. What is a command and what are its arguments?
2. What does exit status zero normally mean?
3. What does a pipe connect?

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

Gives P-001 a repeatable way to export and inspect ledger summaries.
No project milestone is assigned to this day in the current day map.

## 17. References and verification

See [resources.md](resources.md). The references are official documentation. Version-specific commands must be checked against the learner's installed Python and shell. This lesson is authored but has not yet received independent technical or pedagogical review.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Gives P-001 a repeatable way to export and inspect ledger summaries.
- **Transfer from:** Prior build: DAY-002
- **Transfer concept:** shell
- **Transfer reason:** DAY-004 drives virtual-environment setup from the same shell and exit-code discipline.
- **Transfer to:** DAY-004 - Editors, environments and reproducible setup
- **Recall prompts:** What is the difference between a command and its arguments? | What does exit code 0 mean? | How do pipes move data between commands?
- **Integration checkpoint:** Commit report.sh; the next day wraps it in a reproducible environment.
- **Failure experiment:** Drop the pipe and watch a downstream command read the wrong stream; explain the difference between stdout and stderr.

## 19. Git checkpoint

Suggested commit: `learn: complete DAY-003 terminal and shell fundamentals`. Include your completed starter copy, test evidence and learning note; do not commit credentials or local virtual environments.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-003"`.
## 20. Instructor solution

The complete reference implementation is in `solution/`. It demonstrates one acceptable approach, not the only possible approach. Read it after making your own attempt, compare the reasoning and add a regression test for any mistake you made.
