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
