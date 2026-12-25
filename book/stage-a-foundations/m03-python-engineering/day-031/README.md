---
day_id: DAY-031
title: "Review and integration - Python structure"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-026, DAY-027, DAY-028, DAY-029, DAY-030]
lesson_type: review
related_projects: [P-001:M-02]
practical_exercises: [LAB-031]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Stage A foundations stage; module M03; milestone P-001:M-02"
project_application: "Integrates the reusable transaction and reporting foundation for P-001 Personal Finance Manager before the next lessons add decorators, typed records and interfaces."
transfer_from: "Prior build: DAY-026, DAY-027, DAY-028, DAY-029 and DAY-030"
transfer_to: "DAY-032 - Decorators and higher-order functions"
recall_prompts:
  - "Why should importing a module not start the application?"
  - "What does a context manager guarantee when an exception occurs?"
  - "Why should a one-pass iterator not be consumed twice?"
integration_checkpoint: "Run the lesson and LAB-031 tests from the repository root; show that importing modules has no output or file-system side effects and that the pipeline produces the same totals on repeated runs."
failure_experiment: "Move file opening to module import time and observe tests fail or resources remain open; move it into a function using with, then rerun the full suite."
---

# DAY-031 — Review and integration: Python structure

## 1. Context — the problem

You have learned to write functions, divide code into modules, raise useful errors, release resources with context managers and process records lazily. Each skill is useful alone. Real programs need all of them to cooperate.

Imagine the Personal Finance Manager importing a CSV statement. The file can be missing, a row can be malformed, an amount can be invalid, or a report can receive thousands of records. If file reading, validation and reporting are mixed into one large function, each change becomes risky. If modules import each other in a circle, the program becomes difficult to load and test.

Today is **Review and integration - Python structure**: you will connect the pieces into a small pipeline. The file-reading boundary owns the file. The parsing boundary turns text into validated records. The reporting boundary calculates totals. The command-line entry point coordinates them. Each part has one job and can be tested independently.

## 2. Measurable learning outcomes

By the end, you can:
- Explain the responsibility of each module and draw its import direction.
- Trace a CSV row from text to a validated transaction and a category total.
- **Distinguish** a missing file, malformed row and invalid amount without hiding the original cause.
- Use a context manager and a generator so file and iteration lifetimes are clear.
- **Run** tests for normal, invalid, empty and failure cases.

## 3. Prerequisites

Complete DAY-026 through DAY-030. You should already know functions and arguments, imports, exceptions, `with`, and generators. Use the Python version specified by the repository environment; the examples use only the standard library.

## 4. Key vocabulary

| Term | Plain-language meaning | Technical meaning |
|---|---|---|
| Module boundary | A clear job assigned to one Python file. | A module exposes a deliberate interface and hides implementation details. |
| Dependency direction | Which part is allowed to use another part. | An import relationship; lower-level modules should not import the application entry point. |
| Parsing | Turning text into meaningful values. | Converting serialized input into typed application data while validating its shape. |
| Domain error | A failure described in the language of the problem. | An application-specific exception such as `InvalidTransactionError`. |
| Resource lifetime | How long a file or other resource stays open. | The interval between acquisition and deterministic release. |
| Integration test | A test of cooperating parts. | A test that exercises multiple modules across a real boundary. |

## 5. First-principles explanation

A module is a Python file that can be imported. Importing a module executes its top-level statements once in that process. Therefore, top-level code should define functions, classes and constants—not open user files, print reports or start the application. Put actions inside functions and call the application from a guarded entry point.

A useful dependency direction is one-way: parsing depends on the transaction model and its error type; reporting depends on the transaction shape; the file adapter uses parsing; the entry point coordinates the adapter and report. If two modules need each other, first look for a small shared concept that belongs in a lower-level module.

Input arrives as text, not as trusted business data. Parse each row, check its fields and convert the amount deliberately. Raise a specific error when a row is invalid. Do not catch every exception and silently skip it: doing so can turn a broken import into a misleadingly successful report. When adding context to a lower-level error, use exception chaining with `raise ... from exc`.

A closure is a function that retains access to a name from its enclosing scope after the outer function has returned. You met closures when learning function scope on DAY-026. For example, a configured threshold checker can remember its limit without a global variable:\n\n```python\ndef make_threshold_checker(limit):\n    def is_over_limit(amount):\n        return amount > limit\n    return is_over_limit\n\nlarge_purchase = make_threshold_checker(10_000)\nprint(large_purchase(12_500))\n```\n\nExpected output:\n\n```text\nTrue\n```\n\nThe returned function remembers `limit`; this is a **closure**. DAY-032 will use the same idea to configure a decorator.\n\nA context manager defines a resource lifetime. In `with path.open(...) as file`, the file is closed when the block exits, including when an exception occurs. A generator can yield one parsed record at a time while the file is open. The consumer must finish or close that generator so the context manager can exit; a `for` loop that consumes it fully does so naturally. Avoid keeping a generator around indefinitely when it owns a file.

## 6. Visual model

```mermaid
flowchart TD
    A["main.py: coordinate the run"] --> B["csv_reader.py: own file lifetime"]
    B --> C["transactions.py: parse and validate"]
    C --> D["reporting.py: calculate totals"]
    D --> E["Report returned to caller"]
    C --> F["InvalidTransactionError"]
    B --> G["OSError for file failures"]
```

Read the arrows as “calls or depends on.” The entry point coordinates; the reader owns file access; the transaction module validates; reporting calculates. The text equivalent is: open the file, parse each row, validate it, update totals, then return or display the report. Errors travel back to the caller instead of being hidden.

## 7. Small example

```python
from contextlib import closing

def first_two(values):
    for index, value in enumerate(values):
        if index == 2:
            return
        yield value

print(list(first_two(["rent", "food", "travel"])))
```

Expected output:

```text
['rent', 'food']
```

The function stops after two values. It does not need to build a second list of all input values.

## 8. Five-hour learning plan

| Time | Work | Evidence |
|---|---|---|
| 45 min | Review module, error, resource and iterator concepts. | A one-page concept map. |
| 90 min | Build the transaction pipeline in small steps. | Four cooperating modules. |
| 75 min | Complete the independent extension in LAB-031. | A changed input format or report filter. |
| 45 min | Run tests; break and repair a file-lifetime or validation case. | Test output and failure notes. |
| 30 min | Answer recall questions and explain dependency direction. | Explain-back notes. |
| 15 min | Commit the working integration. | A focused Git commit. |

## 9. Guided implementation

1. Keep the transaction record as a simple tuple: category, amount in cents and account identifier.
2. Put row validation in a function that accepts values and returns a validated record or raises `InvalidTransactionError`.
3. Put CSV reading in a generator. Open the file inside the generator with `with`; do not open it when the module is imported.
4. Put category totals in a separate function. It should accept an iterable and not know where the records came from.
5. Make `main.py` call the reader and report function only inside `main()`.
6. Test the parser without creating a file, then test the reader with a temporary file.

Run the companion lab tests with `python -m unittest discover -s labs/lab-031 -v`.

## 10. Independent challenge

Extend the pipeline to accept an optional note column. Keep old three-column files valid. Add a report filter that selects one account. Acceptance criteria:
- Existing three-column input still works.
- A malformed amount produces a clear domain error with row context.
- The filter does not mutate input records.
- Importing any module produces no output and opens no file.
- Tests cover Unicode category names, empty input and missing files.

Do not copy the instructor solution before making an attempt.

## 11. Testing and debugging

Test normal valid rows, blank files, malformed column counts, invalid negative amounts, non-integer amounts, Unicode text, boundary amounts and missing paths. Reproduce a failure with the smallest input, state a hypothesis about its cause, then debug one boundary at a time. If an import unexpectedly prints, inspect top-level statements. If an import unexpectedly prints, inspect top-level statements. If a file remains open, inspect where it is opened and whether the generator was fully consumed or explicitly closed. If totals differ between runs, check for hidden mutation or state stored at module level.

## 12. Common mistakes

| Symptom | Likely cause | Fix |
|---|---|---|
| Importing a module prints a report. | Application work runs at import time. | Move it into `main()` and use the main guard. |
| Every bad row disappears silently. | A broad exception handler catches all failures. | Catch only expected errors and preserve row context. |
| A file is not closed after an early stop. | A generator owning the file remains alive. | Consume it fully or close it explicitly. |
| Tests depend on execution order. | Shared mutable module state. | Pass data explicitly and reset state per test. |

## 13. Retrieval and explain-back

- Why is a one-way import graph easier to maintain than circular imports?
- Where should file opening happen, and why?
- When should an invalid row be rejected rather than silently skipped?
- Explain how a generator and context manager interact.
- Which test proves that importing a module has no side effects?

## 14. Completion criteria

- [ ] Explain the role of each module without reading the code.
- [ ] Run the guided pipeline and the lab tests.
- [ ] Attempt the independent challenge before viewing the solution.
- [ ] Demonstrate normal, invalid, empty and missing-file behaviour.
- [ ] Explain one deliberate failure and its repair.
- [ ] Commit the working code and tests.

## 15. Assessment evidence

**Assessment A-003 — observable pass rule:** submit the module dependency sketch, a test run and a short explanation of error propagation and resource lifetime. Pass when all required normal, invalid, empty and missing-file tests pass, no module performs application work during import, and the learner can trace one input row through the pipeline. The result must be reproducible from the repository root.

## 16. Project connection

This integration consolidates **P-001:M-02** in the **P-001 Personal Finance Manager** transaction-import foundation. It is a learning-stage build, not a claim that the full project specification or production implementation is complete.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|---|---|---|
| docs.python.org — modules and packages | Python 3.13.7; 2026-12-16 | Import execution and module boundaries. |
| docs.python.org — errors and exceptions | Python 3.13.7; 2026-12-16 | Exception propagation and chaining. |
| docs.python.org — context managers and CSV | Python 3.13.7; 2026-12-16 | Deterministic file cleanup and CSV parsing. |

Runtime-version verification and independent review remain outstanding for this lesson.

## 18. Transfer to the Next Build

Build context: P-001 - Stage A foundations stage; module M03; milestone P-001:M-02. The functions, module boundaries and testable pipeline from DAY-026, DAY-027, DAY-028, DAY-029 and DAY-030 are integrated here. Integrates the reusable transaction and reporting foundation for P-001 Personal Finance Manager before the next lessons add decorators, typed records and interfaces. Prior build: DAY-026, DAY-027, DAY-028, DAY-029 and DAY-030. DAY-032 - Decorators and higher-order functions. Recall: Why should importing a module not start the application? What does a context manager guarantee when an exception occurs? Why should a one-pass iterator not be consumed twice? Run the lesson and LAB-031 tests from the repository root; show that importing modules has no output or file-system side effects and that the pipeline produces the same totals on repeated runs. Move file opening to module import time and observe tests fail or resources remain open; move it into a function using with, then rerun the full suite.

## 19. Git checkpoint

Commit the lesson and lab after tests pass. Use a message that describes the integration, not simply “updates”.
