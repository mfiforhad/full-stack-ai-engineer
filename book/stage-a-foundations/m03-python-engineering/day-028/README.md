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
build_context: "P-001 - Python engineering; module M03; milestone P-001:M-02."
project_application: "Extends the P-001 validated Python module with exceptions and error handling."
transfer_from: "Prior build: DAY-026, DAY-027"
transfer_to: "P-001:M-02"
recall_prompts:
  - "What is the main contract or behaviour introduced in this lesson?"
  - "Which failure case did your tests cover, and how did you diagnose it?"
  - "How does this day's work improve the P-001 Python module?"
integration_checkpoint: "Commit the DAY-028 implementation and tests; keep the public interface stable for DAY-029."
failure_experiment: "Introduce one deliberate defect described in the lesson, observe the failing test or runtime behaviour, then restore the correct implementation."
---

# DAY-028 — Exceptions and error handling

## 1. Context — the problem

A CSV import can contain a malformed line, a missing amount or a negative value. If the program crashes with an unclear conversion error, the learner or user cannot tell which record needs attention. If the program catches every error and silently skips the row, the report may be wrong without anyone noticing. Error handling must make failure visible and useful.

Today you will create a clear input boundary. A parser raises a custom exception when a record violates the finance data contract. A strict loader stops at the first bad row. A safe loader records the line number and reason while continuing with valid rows. The distinction teaches you to handle expected bad input without hiding programming defects.

## 2. Measurable learning outcomes

- Raise a specific exception when transaction input violates its contract.
- Catch only expected failures and preserve useful error context with exception chaining.
- Choose between fail-fast loading and collecting rejected input records.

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

## 11. Testing and debugging

Test valid input, missing fields, extra fields, empty category, non-integer amount, negative amount and a non-string argument. Assert the exact custom exception type. For a non-integer amount, assert that `exception.__cause__` is a `ValueError`. Verify strict loading stops and safe loading reports line numbers while retaining later valid rows. Check that an unexpected `KeyError` is not swallowed.

Run:

```bash
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-028/tests -v
```

When a test fails, read the assertion and traceback, reproduce the smallest failing case, inspect the value at the function boundary and change one thing at a time. Never weaken a test simply to make the suite green.

## 12. Common mistakes

- Writing a broad `except Exception` that hides programming defects.
- Catching an error only to print it and then returning a fake valid value.
- Raising a generic exception with no useful context.
- Losing the original conversion failure instead of chaining it.
- Catching an exception at a low level when only the caller knows the recovery policy.
- Returning partial results without telling the caller that some records were rejected.

## 13. Retrieval and explain-back

1. Explain the central concept without reading the lesson.
2. Trace one concrete input through the visual model.
3. Name one incorrect approach and explain why it fails.
4. Describe how this day's implementation is used by P-001.

## 14. Completion criteria

- [ ] I can explain each learning outcome in my own words.
- [ ] The guided implementation runs from the documented command.
- [ ] I completed the independent challenge without copying the solution.
- [ ] Tests cover normal, invalid and boundary inputs.
- [ ] I can explain one failure experiment and its correction.
- [ ] I can connect the code to the P-001 milestone.

## 15. Assessment evidence

Submit the parser, strict loader, safe loader, custom exception, tests for expected and unexpected failures, and a short decision note comparing fail-fast with collect-errors. The note must state when partial import is safe and how a user discovers rejected rows.

## 16. Project connection

The work contributes to **P-001 Personal Finance Manager, milestone P-001:M-02 — Validated, tested, packaged Python module**. Keep the interface small and testable; later project work will reuse these functions rather than rewriting the same behaviour.

## 17. References and verification

See `resources.md` for official Python documentation.

## 18. Transfer to the Next Build

The parser now reports failures precisely. DAY-029 introduces context managers so file resources used by the loader are closed reliably even when these exceptions interrupt processing.

## 19. Git checkpoint

Commit the lesson code, tests and evidence with a message such as:

```bash
git add book/stage-a-foundations/m03-python-engineering/day-028
git commit -m "feat: complete DAY-028 exceptions and error handling"
```

Review `git diff --cached` before committing. Do not include virtual environments, generated caches, credentials or unrelated files.
