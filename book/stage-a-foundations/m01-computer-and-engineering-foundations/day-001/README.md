---
day_id: DAY-001
title: "How a computer runs a program"
stage: A
module: 1
mandatory_disciplines: []
prerequisites: []
lesson_type: introduction
related_projects: []
practical_exercises: ["LAB-001"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file."
transfer_from: "Entry point: no earlier build; establishes the baseline the rest of the curriculum carries forward."
transfer_to: "DAY-007 - Debugging routines and safe secret handling"
recall_prompts:
  - "Name the four resources a running process owns."
  - "Where does the operating system sit between a script and the CPU?"
  - "Which layer fails when a file is missing?"
integration_checkpoint: "Commit trace.md and the failure table; the file, path and permission vocabulary returns tomorrow."
failure_experiment: "Rename the data file while the process is running and explain why the already-open handle still works but a fresh open fails."
---

# DAY-001 — How a computer runs a program

## Why this matters

A program is not magic. A Python file is stored on disk; when you run it, the operating system starts a process; that process uses memory; and the CPU executes instructions. This small model helps you ask the right question when something fails: is the file missing, did the process start, did the program read the right data, or did the program calculate the wrong result?

## What you will be able to do

By the end, you can:
- Trace `python hello.py` from a saved file to visible output.
- Explain the different jobs of storage, RAM, the CPU, a process and the operating system.
- Predict and then observe what changes when an input file is missing.

## The five ideas

| Idea | In everyday words | What it does |
|---|---|---|
| Storage | A shelf that keeps things when power is off | Keeps the source file and saved data. |
| RAM (memory) | A work table | Holds the program's current instructions and data while it runs. |
| CPU | The worker following instructions | Executes machine instructions. It does not directly execute Python text. |
| Process | One running instance of a program | Has its own protected address space and operating-system-managed resources. |
| Operating system (OS) | The manager of the computer | Starts processes and controls access to files, memory and devices. |

A process is not the same thing as a file. One file can be started more than once, creating separate processes. The OS and processor enforce memory protection; one ordinary process cannot simply read another process's private memory.

## Follow one program

Create `hello.py`:

```python
print("Hello from Python")
```

Run `python hello.py` (on some systems use `python3 hello.py`). The shell asks the OS to start the Python interpreter. The interpreter reads the file, prepares the program to run, and the CPU executes the instructions. The output appears in your terminal.

```mermaid
flowchart TD
    A["hello.py saved on storage"] --> B["Shell asks the OS to start Python"]
    B --> C["OS creates a process"]
    C --> D["Python reads source and creates objects in memory"]
    D --> E["CPU executes machine instructions"]
    E --> F["Program writes output"]
```

This is a teaching model, not every internal step. Real systems also use caches, libraries, system calls, scheduling and other layers.

## Guided investigation

1. Save the file and note its location. That is the storage copy.
2. Run it once. Record the exact command and output.
3. Run it again. The same file can start a new process.
4. Change the file name to `hello-moved.py`; run the old command again. Predict the result before running it.
5. Restore the name and run it again.

Record: command, expected result, actual result, and what the result tells you. Do not write “the computer is broken”; name the layer that failed.

## Independent challenge

Write a short `trace.md` for a script that reads `transactions.csv` and prints a total. Predict the likely failure layer for:
- The file does not exist.
- The file exists but contains no rows.
- The file is much larger than the available memory.

Do not guess the exact error message. Explain the distinction between a storage/path problem, an input/content problem and a resource problem.

## Check your understanding

- Why can the same Python file create two separate processes?
- Which component enforces the boundary between ordinary processes?
- Does the CPU execute the text `print("hello")` directly?

## Failure experiment and debugging note

Rename a data file after a program has opened it. An already-open file handle may continue to refer to the opened file object even if its directory name changes; a new attempt to open the old path can fail. Filesystem details differ by operating system. Record what your own system does—do not assume every OS behaves identically.

## Deliverable and transfer

Complete LAB-001 in this folder. Save your trace and failure table. DAY-007 will use the same process-and-memory model when you inspect a running program with a debugger.

## Official references

- [Python command-line usage](https://docs.python.org/3/using/cmdline.html)
- [Python tutorial: input and output](https://docs.python.org/3/tutorial/inputoutput.html)
- [Python `os` module](https://docs.python.org/3/library/os.html)

**Review state:** drafted; technical and pedagogical review still required.
