---
day_id: DAY-001
title: "How a computer runs a program"
stage: A
module: 1
mandatory_disciplines: []
prerequisites: []
lesson_type: introduction
related_projects: []
practical_exercises: [LAB-001]
assessment_ids: [A-001]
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
  - "Name the four resources involved when a program runs."
  - "What does the operating system do between a program and the hardware?"
  - "Why is an open file handle different from a path?"
integration_checkpoint: "Commit `trace.md`, the diagnostic program and the three-case prediction table. DAY-002 reuses the file and path vocabulary."
failure_experiment: "Open a file, rename it while the program is running, then compare reading through the already-open handle with opening the old path again. Explain why an open handle and a path name are different things."
---

# DAY-001 — How a computer runs a program

## 1. Context — the problem

Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file. This day turns an abstract computer or engineering idea into something you can observe, run and explain. The lesson is designed for a first-time learner: follow the commands in order, change one thing at a time, and keep a record of what happened.

## 2. Measurable learning outcomes

- Trace a Python script from source file to running process, naming CPU, memory, storage and the operating-system boundary.
- Explain why two processes cannot read each other's memory without the operating system.
- Predict which layer fails when a data file is missing, empty or too large.

## 3. Prerequisites

- No earlier lesson is required. You need a computer, a text editor and access to a terminal.

- Python 3 and a shell. On Windows, use PowerShell for general commands; for the Bash-specific exercise use Git Bash or WSL.
- Create a working folder for this lesson. Do not use a folder containing private files or real credentials.

## 4. Key vocabulary

| Term | Plain-language meaning | Technical meaning |
|---|---|---|
| CPU | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| RAM | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| storage | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| process | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |
| operating system | A word used to describe one part of the process you are learning. | Use the definition in the explanation and official references; do not treat the term as a synonym for the whole system. |

## 5. First-principles explanation

A Python file is stored as bytes on a storage device. When you run `python hello.py`, the shell asks the operating system to start a process for the Python interpreter. The interpreter reads the source file, creates objects and asks the operating system for resources such as memory and file access. The CPU executes machine instructions; it does not directly understand Python source code. A process is a running program with its own virtual address space and operating-system-managed resources. Two ordinary processes cannot simply read each other's private memory: the operating system and processor memory-protection mechanisms enforce the boundary. The four-box model is a teaching simplification: real execution also involves caches, libraries, system calls, scheduling and many other layers.

Start with a prediction, then run the smallest possible example. If the result differs from your prediction, write down the exact input and output before changing anything. That habit makes debugging a process of testing explanations rather than guessing.

A process is more than a file name: it has an identifier, memory mappings, open handles and an execution state managed by the operating system. The interpreter translates source into operations the runtime can perform, while the processor executes machine instructions. A file that exists on disk may still be unreadable because of path resolution, permissions or concurrent changes. Keep the model deliberately small, but remember that caches, libraries, system calls and scheduling add further layers.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

```mermaid
flowchart TD
    A[Source file on storage] --> B[Python interpreter reads source]
    B --> C[Operating system starts and manages a process]
    C --> D[Process uses memory for code and objects]
    D --> E[CPU executes instructions]
    E --> F[Output or file operation]
```

Read the model from the first node to the final outcome. Each arrow means “the next step depends on the previous step”; it does not mean that the computer has only these internal steps. In plain text:     A[Source file on storage] --> B[Python interpreter reads source];     B --> C[Operating system starts and manages a process];     C --> D[Process uses memory for code and objects];     D --> E[CPU executes instructions];     E --> F[Output or file operation].

## 7. Small example

Create `hello.py` with `print("Hello from a process")`. Run `python hello.py`. Then run `python -c "print('same interpreter, new process')"`. The text is simple; the important observation is that each command asks the operating system to start a process.



Run this tiny Python example:

```python
print("Hello from a process")
```

Expected output:

```text
Hello from a process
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

**Goal:** Create a four-stage execution trace and a small diagnostic program that distinguishes a missing file, an empty file, and a file that exceeds a chosen size limit.

1. Open the files in `starter/` and read every function or command before editing.
2. Write down what each TODO is expected to return or do. Use the measurable outcomes above as your checklist.
3. Implement one small step at a time. Run the smallest example after each step.
4. Compare the result with the expected behaviour in the tests. If it fails, reproduce the issue with the smallest input.
5. Move your completed work into a separate copy of the solution area only after you have attempted the exercise. The `solution/` directory is the reference answer, not the starting point.

**Guided activity:** Read the small `hello.py` program, run it from the terminal, and narrate when the operating system locates the file, starts the Python process, loads program data into memory, and the CPU executes instructions.

## 10. Independent challenge

Given a CSV-summing script, predict the failing layer for a missing file, an empty file and a file larger than the configured limit before running it.

**Acceptance criteria**

- The program or command works for the normal case.
- Missing, invalid and boundary cases produce a deliberate result rather than an unexplained crash.
- You can explain the result without reading the solution.
- Your change does not rely on a personal absolute path, secret or undocumented local setting.
- Add at least one test for a case not shown in the guided example.

## 11. Testing and debugging

Run all three cases in a temporary directory. Compare the observed result with your prediction and identify whether the failure is in storage/path access, input contents or an explicit application limit.

Run the lesson tests from the repository root:

```bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-001/tests -v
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

1. Name the four resources involved when a program runs.?
2. What does the operating system do between a program and the hardware?
3. Why is an open file handle different from a path?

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

Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file. This day establishes a reusable foundation. No project milestone is formally assigned in the day map yet; do not claim that a project milestone is complete.

## 17. References and verification

See [resources.md](resources.md). The references are official documentation. Version-specific commands must be checked against the learner's installed Python and shell. This lesson is authored but has not yet received independent technical or pedagogical review.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file.

- **Transfer from:** Entry point: no earlier build; establishes the baseline the rest of the curriculum carries forward.
- **Transfer to:** DAY-007 - Debugging routines and safe secret handling
- **Recall prompts:** Name the four resources involved when a program runs. | What does the operating system do between a program and the hardware? | Why is an open file handle different from a path?
- **Integration checkpoint:** Commit `trace.md`, the diagnostic program and the three-case prediction table. DAY-002 reuses the file and path vocabulary.
- **Failure experiment:** Open a file, rename it while the program is running, then compare reading through the already-open handle with opening the old path again. Explain why an open handle and a path name are different things.

## 19. Git checkpoint

Suggested commit: `learn: complete DAY-001 how a computer runs a program`. Include your completed starter copy, test evidence and learning note; do not commit credentials or local virtual environments.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-001"`.
## 20. Instructor solution

The complete reference implementation is in `solution/`. It demonstrates one acceptable approach, not the only possible approach. Read it after making your own attempt, compare the reasoning and add a regression test for any mistake you made.
