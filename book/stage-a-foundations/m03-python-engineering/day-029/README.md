---
day_id: DAY-029
title: "Context managers and resources"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-028]
lesson_type: practice
related_projects: [P-001:M-02]
practical_exercises: [LAB-029]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Ensures P-001 ledger and report files are closed reliably and their encoding is explicit."
transfer_from: "Prior build: DAY-028"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "When does __exit__ run?"
  - "Why should a file encoding be explicit?"
  - "Why is a missing file different from an empty file?"
integration_checkpoint: "Commit file helpers and tests; DAY-030 streams records without materializing a complete input list."
failure_experiment: "Remove the with block, observe the file remains open after an early return, then restore the context manager and verify the handle is released."
---

# DAY-029 — Context managers and resources

## 1. Context — the problem

The transaction importer now handles invalid rows, but it also reads files. A file is an operating-system resource. If code opens a file and exits early after an exception without closing it, the process can retain a handle longer than intended. Repeating that mistake can exhaust available resources or prevent another program from replacing the file.

A context manager gives a resource a clear lifetime. The `with` block marks where the program needs the file; Python calls the cleanup protocol when the block exits, including when an exception is raised. You will use this for UTF-8 text files, then test both normal and failing paths. The same pattern later applies to database transactions, locks and network resources.

## 2. Measurable learning outcomes

- Use a context manager and explicit encoding to open text files
- Explain how the with statement guarantees cleanup when an exception occurs
- Implement reliable read and write helpers without swallowing file errors

## 3. Prerequisites

- **DAY-028** — complete the referenced earlier lesson before starting this work.
- Python 3.13, a terminal and the repository's working environment.
- You do not need a web framework, database or advanced object-oriented Python for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|---|---|---|
| `context manager` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `with statement` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `resource leak` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `__enter__` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `__exit__` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `file handle` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `cleanup` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |

## 5. First-principles explanation

Opening a file creates a file object that represents an operating-system resource. The object provides methods such as `read`, `write` and `close`. Closing it releases the handle and flushes buffered output as appropriate. Calling `close` manually is easy to forget when a function has several return statements or when an exception interrupts the work.

A context manager implements the resource setup and cleanup protocol. The `with expression as name:` statement evaluates the expression, calls its `__enter__` method and binds the returned value to the name. When the block exits, Python calls `__exit__`. This happens on normal completion and while an exception is propagating. The context manager may suppress an exception by returning true from `__exit__`, but file objects do not normally suppress file errors.

The built-in file object is already a context manager, so use `with path.open(...)` rather than creating a custom class for ordinary file access. Choose the encoding explicitly. UTF-8 is the expected encoding for the lesson's transaction files. The `newline` parameter controls newline translation; when reading CSV data, the CSV module's documentation recommends opening with `newline=""`.

Resource lifetime should be short and visible. Do not return an open file handle from a helper unless the API deliberately transfers ownership to the caller. Prefer returning parsed data or writing a complete report within the context block. A missing file should usually remain a `FileNotFoundError`; returning an empty list would confuse “file is missing” with “file exists but contains no rows”.

The same structure will appear in later engineering work. A database session, lock or temporary resource has a start and an end. Context managers make the end reliable and keep cleanup next to the code that acquires the resource.

## 6. Visual model

```mermaid
flowchart TD
    A["Enter with block"] --> B["Open file and bind handle"]
    B --> C["Read or write inside block"]
    C --> D{"Normal exit or exception?"}
    D -->|Normal| E["Call __exit__"]
    D -->|Exception| F["Call __exit__ while unwinding"]
    E --> G["Close file handle"]
    F --> G
    G --> H["Continue or propagate exception"]
```

The arrows describe the order of work and the boundary between caller and implementation. The diagram is a map, not a replacement for reading the code and tracing one concrete input.

## 7. Small example

```python
from pathlib import Path

path = Path("transactions.txt")
with path.open("w", encoding="utf-8") as handle:
    handle.write("Food,450,A1\n")

with path.open("r", encoding="utf-8") as handle:
    print(handle.read(), end="")
```

Expected output: `Food,450,A1`. Both handles are closed when their blocks finish.


```text
Food,450,A1
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the problem, vocabulary and explanation; run the small example. | Annotated notes and one prediction before execution. |
| 90 min | Complete the guided implementation in the starter folder. | Working functions and a trace of one normal input. |
| 60 min | Add tests for invalid and boundary inputs. | Passing tests plus one deliberately failing test. |
| 60 min | Complete the independent challenge without copying the solution. | Separate challenge implementation and acceptance checklist. |
| 45 min | Review mistakes, retrieval prompts and project transfer. | Short explain-back and Git commit. |

## 9. Guided implementation

1. Use `Path.open("r", encoding="utf-8", newline="")` inside a `with` block.
2. Implement `read_transactions(path)` to return lines without newline terminators.
3. Implement `write_report(path, lines)` and write one line per item.
4. Implement `count_lines(path)` using iteration instead of reading the entire file into memory.
5. Test a missing path and allow `FileNotFoundError` to reach the caller.
6. Add a test that raises an exception inside a with block and then confirms the file can be reopened.

Use the solution folder only after you have attempted each step. First write the expected input and output in plain language. Run one small example, then add tests before extending the implementation. Do not copy the solution into the starter folder.

## 10. Independent challenge

Write `write_report_atomically(path, lines)`: write to a temporary file in the same directory using a context manager, then replace the destination after the write succeeds. If writing fails, do not replace the old report. Explain the difference between cleanup of the temporary handle and atomic replacement of the destination; they solve different problems.

Your challenge is independent work. Record the assumptions you made, the test cases you chose and one design alternative you rejected. The reference solution is evidence of one acceptable approach, not the only possible implementation.

**Acceptance criteria**
- The new function or module passes the documented tests for normal, invalid and boundary inputs.
- The independent implementation preserves the public interface and does not mutate caller-owned data unexpectedly.

## 11. Testing and debugging

Test normal reads and writes, invalid paths, boundary cases such as an empty file and a one-line file, UTF-8 content, missing files and exceptions during writing. Reproduce a failure with a temporary directory. State a hypothesis about the resource lifetime, then debug the with-block boundary and rerun the tests.

When a test fails, reproduce the smallest failing input, state a hypothesis, debug the relevant boundary and rerun the test. Record expected and actual results.

## 12. Common mistakes

| Symptom | Likely cause | Repair | Verification |
|---|---|---|---|
| A call returns an unexpected value. | The caller supplied arguments in the wrong order or with the wrong type. | Check the function contract and prefer keyword arguments for ambiguous values. | Add a test for the exact call. |
| Importing a helper starts the application. | Work runs at module top level. | Move work into main() and use the __main__ guard. | Import the module while capturing standard output. |
| A file or iterator behaves differently on a second use. | The resource or iterator has already been consumed or closed. | Make lifetime and one-pass behaviour explicit. | Test exhaustion and reopen the source deliberately. |
| An invalid row disappears without explanation. | A broad exception handler hides the failure. | Catch only expected domain errors and report rejected rows. | Assert the exception type and rejection details. |

## 13. Retrieval and explain-back

1. What is the key contract or protocol introduced in this lesson?
2. Which normal, invalid and boundary case did your tests cover?
3. What failure did you reproduce, what was your hypothesis, and how did you debug it?
4. How does the result improve the P-001 module?

## 14. Completion criteria

- [ ] I can explain each learning outcome in my own words.
- [ ] The guided implementation runs from the documented command.
- [ ] I completed the independent challenge without copying the solution.
- [ ] Tests cover normal, invalid and boundary inputs.
- [ ] I can explain one failure experiment and its correction.
- [ ] I can connect the code to the P-001 milestone.

## 15. Assessment evidence

Submit the read/write helpers, tests for normal and exceptional exits, and a short explanation of the context-manager protocol. Your test evidence must show that errors remain visible and the helper does not leak file ownership to its caller.

This work contributes evidence to module assessment **A-003**.

**Observable pass rule:** Pass only when the implementation meets every stated acceptance criterion, all supplied tests pass, and the learner can explain one invalid-input path without reading the solution.

## 16. Project connection

The work contributes to **P-001 Personal Finance Manager, milestone P-001:M-02 — Validated, tested, packaged Python module**. Keep the interface small and testable; later project work will reuse these functions rather than rewriting the same behaviour.

## 17. References and verification

Use the official references in `resources.md` before relying on third-party tutorials.

| Source | Version or section | Why it is relevant |
|---|---|---|
| docs.python.org | Python 3.13.7 documentation | Defines the language and standard-library behaviour used in this lesson. |

Reference baseline checked: Python 3.13.7 documentation, 2026-12-16.

## 18. Transfer to the Next Build



**Canonical transfer metadata**
- Build context: P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02
- Project application: Ensures P-001 ledger and report files are closed reliably and their encoding is explicit.
- Transfer from: Prior build: DAY-028
- Transfer to: P-001:M-02 - Validated, tested, packaged Python module
- Recall prompts: When does __exit__ run? | Why should a file encoding be explicit? | Why is a missing file different from an empty file?
- Integration checkpoint: Commit file helpers and tests; DAY-030 streams records without materializing a complete input list.
- Failure experiment: Remove the with block, observe the file remains open after an early return, then restore the context manager and verify the handle is released.

## 19. Git checkpoint

Commit the lesson code, tests and evidence with a message such as:

```bash
git add book/stage-a-foundations/m03-python-engineering/day-029
git commit -m "feat: complete DAY-029 context managers and resources"
```

Review `git diff --cached` before committing. Do not include virtual environments, generated caches, credentials or unrelated files.
