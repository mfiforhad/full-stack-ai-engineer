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

**Acceptance criteria**

- Acceptance criteria: the trace names storage, OS, process, memory and CPU; the failure table distinguishes missing, empty and oversized input.
- The learner records expected and actual results for all three cases.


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


## Context — the problem

**Canonical day-map title:** How a computer runs a program

Follow one Python script from its saved source to its visible output. The goal is to name which part of the computer is responsible at each step. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Trace one Python script from source file to running process, naming CPU, memory, storage and the operating-system boundary
- Explain why two processes cannot read each other's memory without the operating system
- Predict which layer fails when a data file is missing, empty or too large

## Prerequisites

- No earlier lesson is required. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| CPU | The processor that carries out instructions. | The hardware unit that executes machine instructions. |
| RAM | Fast working memory used while programs run. | Volatile memory where active code and data are held. |
| storage | A place where files remain saved. | Persistent devices or services that store bytes. |
| process | A program while it is running. | An operating-system-managed execution instance with memory and resources. |
| operating system | The manager that controls computer resources. | System software that schedules processes and mediates access to hardware. |

## First-principles explanation

When a person runs a Python script, several different parts of the computer cooperate. The source file is stored as bytes on a persistent device. The shell asks the operating system to start the Python interpreter as a process. The interpreter reads the source and creates runtime objects in memory. The CPU executes machine instructions produced by the interpreter and runtime; it does not directly understand Python text. The operating system schedules the process and controls access to memory, files and devices. A process has its own virtual address space and protected resources. This is why one ordinary process cannot simply read another process's private memory. The model is intentionally simplified: caches, libraries, system calls, scheduling and storage hardware add more layers. Use it to locate a failure, not to claim that execution is only five steps.


A real execution also involves a scheduler choosing which process gets CPU time, a kernel mediating privileged operations, and system calls requesting services. Virtual addresses are translated through page tables; registers hold immediate working values; stacks hold call frames; heaps hold dynamically created objects. Caches keep recently used instructions and data close to the processor. File descriptors identify open streams, while buffers reduce repeated device access. A context switch saves one process's execution state and restores another's. These mechanisms explain why the five-part diagram is a useful map but not a literal hardware trace.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Source on storage"] --> B["OS starts interpreter process"]
    B --> C["Python creates runtime objects in memory"]
    C --> D["CPU executes instructions"]
    D --> E["Output or file operation"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
from pathlib import Path
print(Path("hello.py").name)
# Expected output: hello.py
```

**Expected output**

```text
hello.py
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

1. Create hello.py and run it from the terminal.
2. Record the file path, command and output.
3. Rename the file, predict the failure, run it and restore the name.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: the trace names storage, OS, process, memory and CPU; the failure table distinguishes missing, empty and oversized input.
- The learner records expected and actual results for all three cases.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- Which resources does a process use?
- What does the operating system control?
- Why is a Python source file not the same thing as a process?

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

This foundation supports P-001 (Personal Finance Manager): Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file.

**transfer_from:** Entry point: no earlier build; establishes the baseline the rest of the curriculum carries forward.

**transfer_to:** DAY-007 - Debugging routines and safe secret handling

**recall_prompts:**
- Name the four resources a running process owns.
- Where does the operating system sit between a script and the CPU?
- Which layer fails when a file is missing?

**integration_checkpoint:** Commit trace.md and the failure table; the file, path and permission vocabulary returns tomorrow.

**failure_experiment:** Rename the data file while the process is running and explain why the already-open handle still works but a fresh open fails.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-001 practice"
```
