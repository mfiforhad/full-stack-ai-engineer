---
day_id: DAY-028
title: "Exceptions and error handling"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-026, DAY-027]
lesson_type: introduction
related_projects: [P-001:M-02]
practical_exercises: [LAB-028]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Makes P-001 imports report invalid transactions precisely instead of silently corrupting or discarding ledger data."
transfer_from: "Prior build: DAY-026 and DAY-027"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "When should a function raise rather than return a sentinel?"
  - "What information does exception chaining preserve?"
  - "When is collecting invalid rows safer than stopping immediately?"
integration_checkpoint: "Commit the parser and loader tests; DAY-029 uses context managers to manage the files those loaders consume."
failure_experiment: "Catch Exception around the entire loader and hide a seeded KeyError; replace the broad handler with the exact expected exception types."
---

# DAY-028 — Exceptions and error handling

## 1. Context — the problem

A CSV import can contain a malformed line, a missing amount or a negative value. If the program crashes with an unclear conversion error, the learner or user cannot tell which record needs attention. If the program catches every error and silently skips the row, the report may be wrong without anyone noticing. Error handling must make failure visible and useful.

Today you will create a clear input boundary. A parser raises a custom exception when a record violates the finance data contract. A strict loader stops at the first bad row. A safe loader records the line number and reason while continuing with valid rows. The distinction teaches you to handle expected bad input without hiding programming defects.

## 2. Measurable learning outcomes

- Handle invalid transaction input with a specific domain exception
- Explain how exception chaining preserves useful conversion context
- Choose between fail-fast loading and collecting rejected input records

## 3. Prerequisites

- **DAY-026** — complete the referenced earlier lesson before starting this work.
- **DAY-027** — complete the referenced earlier lesson before starting this work.
- Python 3.13, a terminal and the repository's working environment.
- You do not need a web framework, database or advanced object-oriented Python for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|---|---|---|
| `exception` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `try/except` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `raise` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `custom exception` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `exception chaining` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `finally` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `traceback` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |

## 5. First-principles explanation

An exception is an object that represents an error or another unusual event during program execution. When an exception is raised and no matching handler catches it, Python unwinds the call stack and prints a traceback. The traceback shows the path through the calls that led to the failure. Read it from the bottom for the exception type and message, then follow the frames upward to find the code that raised it.

Use `raise` when a function cannot meet its contract. Catch an exception with `try` and `except` only when the current layer can take a meaningful action. For example, a file-import command can catch a known invalid-record exception, report the line number and continue if the product requirement permits partial import. A lower-level parser should not decide to print a warning and continue because it does not know the user's workflow.

A custom exception gives callers a stable way to distinguish domain input errors from unrelated failures. It can subclass `ValueError` when the supplied value has the right general type but is not acceptable. Use `TypeError` when the type itself is inappropriate. Do not use exception classes as a substitute for normal branching when a condition is expected and easy to test.

When a conversion raises one exception and your function wants to expose a clearer domain-specific exception, use `raise NewError(...) from exc`. This is exception chaining: the original error remains available as `__cause__`, preserving diagnostic context. A bare `raise` inside an except block re-raises the current exception. `finally` runs during normal exit and exception unwinding, but context managers are usually the better resource-cleanup tool for files and connections.

Fail-fast and collect-errors are different policies. Fail-fast is appropriate when partial results would be dangerous or misleading. Collect-errors is useful for a batch import where users need a complete correction list. The caller should choose the policy; the parser should report the invalid row precisely.

## 6. Visual model

```mermaid
flowchart TD
    A["Read one CSV line"] --> B["Parse fields"]
    B --> C{"Valid record?"}
    C -->|Yes| D["Return normalized transaction"]
    C -->|No| E["Raise InvalidTransactionError"]
    E --> F{"Caller policy"}
    F -->|Strict| G["Stop and show line failure"]
    F -->|Safe import| H["Record line number and reason"]
    H --> I["Continue with next line"]
```

The arrows describe the order of work and the boundary between caller and implementation. The diagram is a map, not a replacement for reading the code and tracing one concrete input.

## 7. Small example

```python
class InvalidTransactionError(ValueError):
    pass

def parse_amount(text):
    try:
        amount = int(text)
    except ValueError as exc:
        raise InvalidTransactionError("amount must be whole cents") from exc
    if amount < 0:
        raise InvalidTransactionError("amount must not be negative")
    return amount

print(parse_amount("450"))
```

Expected output: `450`. Calling `parse_amount("four")` raises `InvalidTransactionError` whose cause is the original `ValueError`.


```text
450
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

1. Define `InvalidTransactionError(ValueError)`.
2. Write `parse_transaction_line(line)` and validate the number of comma-separated fields, category, amount and account.
3. Convert the amount inside a narrow try/except block. Chain the conversion error into the custom exception.
4. Write `load_transactions(lines)` that stops at the first invalid line.
5. Write `safe_load_transactions(lines)` that returns accepted rows and rejected `(line_number, message)` pairs.
6. Add a deliberate unexpected error in a test helper and verify that the safe loader does not catch every possible exception.

Use the solution folder only after you have attempted each step. First write the expected input and output in plain language. Run one small example, then add tests before extending the implementation. Do not copy the solution into the starter folder.

## 10. Independent challenge

Add a `parse_transaction_line(line, *, line_number=None)` interface that includes the line number in a domain error when supplied. Preserve the original exception cause. Add a policy that rejects the whole batch if more than two rows are invalid. Explain why this policy belongs in the loader rather than the one-line parser.

Your challenge is independent work. Record the assumptions you made, the test cases you chose and one design alternative you rejected. The reference solution is evidence of one acceptable approach, not the only possible implementation.

**Acceptance criteria**
- The new function or module passes the documented tests for normal, invalid and boundary inputs.
- The independent implementation preserves the public interface and does not mutate caller-owned data unexpectedly.

## 11. Testing and debugging

Test normal valid records, invalid field counts, empty values, non-integer and negative amounts, boundary amounts, exception causes, strict failure and safe rejection reports. Reproduce each failing input as a one-line case. State a hypothesis about the violated input contract, then debug the exception boundary without catching unexpected errors.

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

Submit the parser, strict loader, safe loader, custom exception, tests for expected and unexpected failures, and a short decision note comparing fail-fast with collect-errors. The note must state when partial import is safe and how a user discovers rejected rows.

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
- Project application: Makes P-001 imports report invalid transactions precisely instead of silently corrupting or discarding ledger data.
- Transfer from: Prior build: DAY-026 and DAY-027
- Transfer to: P-001:M-02 - Validated, tested, packaged Python module
- Recall prompts: When should a function raise rather than return a sentinel? | What information does exception chaining preserve? | When is collecting invalid rows safer than stopping immediately?
- Integration checkpoint: Commit the parser and loader tests; DAY-029 uses context managers to manage the files those loaders consume.
- Failure experiment: Catch Exception around the entire loader and hide a seeded KeyError; replace the broad handler with the exact expected exception types.

## 19. Git checkpoint

Commit the lesson code, tests and evidence with a message such as:

```bash
git add book/stage-a-foundations/m03-python-engineering/day-028
git commit -m "feat: complete DAY-028 exceptions and error handling"
```

Review `git diff --cached` before committing. Do not include virtual environments, generated caches, credentials or unrelated files.
