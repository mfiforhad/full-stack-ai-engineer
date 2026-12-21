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

## Why this matters

A terminal lets you ask the operating system to run commands. A command has a name and may have arguments. Commands also produce output and an exit code. Once you understand those pieces, you can combine small tools instead of manually repeating work.

## Learning outcomes

You will be able to:
- Identify a command and its arguments.
- Explain standard output, standard error and an exit code.
- Use a pipeline to pass one command's output to another.
- Stop or investigate a workflow when a command fails.

## The command model

```text
command  argument-1  argument-2
```

For example, `python report.py access.log` runs the `python` command with two arguments: the script name and the input file name.

A process normally has three standard streams:
- **stdin**: input coming into the process.
- **stdout**: ordinary output.
- **stderr**: diagnostic messages.

Exit code `0` conventionally means success. A non-zero code indicates that the command did not complete successfully. The exact meaning of non-zero codes depends on the program.

```mermaid
flowchart LR
    A["Command A"] -->|"stdout"| B["Pipe"]
    B --> C["Command B"]
    C --> D["Report or next step"]
    A -->|"stderr and exit code"| E["Diagnostics and caller"]
```

A pipe sends stdout from one process to another process's stdin. It does not automatically send stderr through the pipe.

## Guided exercise: make an error report

Create a text file named `access.log`:

```text
INFO startup complete
ERROR missing configuration
INFO retrying
ERROR connection refused
WARNING slow response
```

Complete `starter/main.py` to read the file, select lines containing the word `ERROR`, write those lines to a report and return a useful status code. The solution and tests are in their matching folders.

Run:

```bash
python solution/main.py access.log errors.txt
```

Then inspect `errors.txt`. The program should not print a success message when it could not read the input.

## See a real shell pipeline

Bash / Git Bash / WSL:

```bash
grep ERROR access.log | sort > errors.txt
echo $?
```

PowerShell:

```powershell
Select-String -Path access.log -Pattern ERROR | Sort-Object Line | Set-Content errors.txt
$LASTEXITCODE
```

PowerShell cmdlets and native programs have different status conventions; inspect the command you are actually running rather than assuming every command uses identical exit-code rules.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: only paid rows are reported in numeric order; the header remains; malformed and missing input fail clearly.
- The learner records the shell, pipeline, stdout/stderr and exit status.


Modify the report so that:
1. A missing input file produces a clear diagnostic on stderr and a non-zero exit code.
2. A valid file with no errors produces an empty report and a successful exit code.
3. The original log is never modified.

## Failure experiment

Remove the pipe from the Bash example and compare the output. Then redirect stderr separately with `2> errors.log`. Explain which stream each command reads or writes.

## Deliverable and transfer

Complete LAB-003. Submit the input log, report, exact command, shell name and exit-status table for success, malformed/missing input and an unavailable command. DAY-004 will use the terminal to create a clean environment.

## Official references

- [Bash manual: pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)
- [Microsoft PowerShell: about_Redirection](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection)
- [Python `sys` module](https://docs.python.org/3/library/sys.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Terminal and shell fundamentals

Use a terminal to run commands, combine their output and detect failure without guessing. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Compose commands with pipes and redirection
- Read exit codes and branch on them deliberately
- Separate a command from its arguments

## Prerequisites

- Complete DAY-002 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| shell | A program that accepts and runs commands. | A command interpreter that parses input and launches processes. |
| command | The program or built-in action to run. | An executable or shell built-in invoked with arguments. |
| argument | An input value passed to a command. | A command-line token supplied to a process or shell operation. |
| exit code | A number reporting how a command finished. | A process status value conventionally using zero for success. |
| pipe | A connection that passes one command's output onward. | An inter-process stream connecting one process's stdout to another's stdin. |

## First-principles explanation

A shell reads a command line, separates the command from its arguments, and starts the requested program or runs a built-in operation. A process normally has standard input, standard output and standard error streams. Standard output carries ordinary results; standard error carries diagnostics. A pipeline connects the output stream of one process to the input stream of another, allowing small programs to be combined. Redirection sends a stream to or from a file. When a process finishes, it returns an exit status to its caller. Zero conventionally means success, while non-zero values indicate some kind of failure. The exact meaning depends on the command. Shells also differ: Bash and PowerShell have different syntax and sometimes different status semantics. Record which shell you use, and inspect both the output and exit status instead of assuming a command succeeded because it printed something.


Command lines have parsing rules. Quoting keeps spaces inside one argument; escaping gives special characters a literal meaning; globbing expands patterns; and the PATH environment variable controls where executable names are searched. A process receives arguments through argv and can read stdin, write stdout and report diagnostics on stderr. Redirection can overwrite or append to a file. A pipeline connects a producer to a consumer, and a shell may expose only the last command's status unless a pipeline-failure option is enabled. Signals can interrupt a process. These details matter when a script must stop safely after an earlier command fails.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart LR
    A["Command A stdout"] --> B["Pipe"]
    B --> C["Command B stdin"]
    A --> D["stderr and exit status"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
print(0 == 0)
print(1 != 1)
# Expected output:
# True
# False
```

**Expected output**

```text
True
False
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

1. Create the sample log or CSV file.
2. Run the filter/report program and inspect its output.
3. Run a missing-input case and record stderr plus exit status.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: only paid rows are reported in numeric order; the header remains; malformed and missing input fail clearly.
- The learner records the shell, pipeline, stdout/stderr and exit status.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- What does exit code zero mean?
- What stream does a pipe pass onward?
- Why should diagnostics go to stderr?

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

This foundation supports P-001 (Personal Finance Manager): Gives P-001 a repeatable way to export and inspect ledger summaries. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Gives P-001 a repeatable way to export and inspect ledger summaries.

**transfer_from:** Prior build: DAY-002

**transfer_to:** DAY-004 - Editors, environments and reproducible setup

**recall_prompts:**
- What is the difference between a command and its arguments?
- What does exit code 0 mean?
- How do pipes move data between commands?

**integration_checkpoint:** Commit report.sh; the next day wraps it in a reproducible environment.

**failure_experiment:** Drop the pipe and watch a downstream command read the wrong stream; explain the difference between stdout and stderr.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-003 practice"
```
