---
day_id: DAY-027
title: "Modules, packages and imports"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-026]
lesson_type: practice
related_projects: [P-001:M-02]
practical_exercises: [LAB-027]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Creates the first maintainable module boundary for P-001, separating ledger operations from report formatting."
transfer_from: "Prior build: DAY-026"
transfer_to: "DAY-093 - Modules and bundling concepts"
recall_prompts:
  - "What happens when Python imports a module for the first time?"
  - "Why use the __main__ guard?"
  - "How can a circular import be removed by changing dependency direction?"
integration_checkpoint: "Commit ledger.py, reporting.py and main.py; DAY-028 adds explicit domain errors at the module boundaries."
failure_experiment: "Add a top-level print to main.py and import it from a test; observe the unexpected output and move application work behind the __main__ guard."
---

# DAY-027 — Modules, packages and imports

## 1. Context — the problem

The functions from DAY-026 are easier to test, but one large file will become crowded as validation, reporting and file access grow. Python modules let you put related functions in separate files and import only what another part of the program needs. This is how a small script begins to become an application with understandable boundaries.

You will create a ledger module for data operations, a reporting module for presentation, and a main entry point that connects them. You will also learn why importing a file executes its top-level statements, how `if __name__ == "__main__"` protects the entry point, and why two modules that import each other can create a circular-import problem.

## 2. Measurable learning outcomes

- Create separate modules for finance functions with clear responsibilities
- Use a public function without triggering the program's command-line entry point
- Explain module search paths, package boundaries and how to avoid circular imports

## 3. Prerequisites

- **DAY-026** — complete the referenced earlier lesson before starting this work.
- Python 3.13, a terminal and the repository's working environment.
- You do not need a web framework, database or advanced object-oriented Python for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|---|---|---|
| `module` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `package` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `import` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `namespace` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `module search path` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `__name__` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `entry point` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `absolute import` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |

## 5. First-principles explanation

A Python module is a file that Python can import. Its filename without the `.py` suffix is normally its module name. A module has its own namespace: its functions and variables are available through that namespace. For example, `import ledger` gives access to `ledger.add_transaction`. The statement `from ledger import add_transaction` binds that function name directly in the importing module.

When Python imports a module for the first time in a process, it executes the module's top-level statements and stores the resulting module object in `sys.modules`. Later imports in that process normally reuse the cached module. This means that a print statement or database connection created at the top level can run during import. Keep top-level code focused on definitions and constants; put work that starts the application inside a function.

The special variable `__name__` is set to `"__main__"` when a file is run as the program entry point. When the same file is imported, its `__name__` is its module name. The common guard `if __name__ == "__main__": main()` lets one file support both direct execution and safe importing.

A package groups related modules under a directory. Modern Python supports namespace packages, but for this beginner exercise use a regular package with an `__init__.py` file so the boundary is visible. Python searches locations listed in `sys.path`; the current working directory or script directory often participates, depending on how the program is launched. This is why the same import can work from one folder and fail from another.

A circular import occurs when module A imports B while B is still being initialized and B imports A back. The clean fix is usually to move shared data contracts into a third module or reverse the dependency so that low-level modules do not import high-level presentation code. Keep dependency arrows pointing in one direction.

## 6. Visual model

```mermaid
flowchart TD
    A["main.py entry point"] --> B["ledger.py data operations"]
    A --> C["reporting.py presentation"]
    C --> B
    B --> D["No dependency on main.py"]
    C --> E["No dependency on main.py"]
```

The arrows describe the order of work and the boundary between caller and implementation. The diagram is a map, not a replacement for reading the code and tracing one concrete input.

## 7. Small example

```python
# ledger.py
def total_for_account(rows, account_id):
    return sum(amount for _category, amount, account in rows
               if account == account_id)

# main.py
from ledger import total_for_account

def main():
    rows = [("Food", 450, "A1")]
    print(total_for_account(rows, "A1"))

if __name__ == "__main__":
    main()
```

Run `python main.py` from the folder containing both files. Expected output: `450`. Importing `main` should define `main` without printing the report.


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

1. Create `ledger.py` with `add_transaction` and `total_for_account`.
2. Create `reporting.py` with `format_report`; import the ledger helper it needs.
3. Create `main.py` with a `main()` function and the `__name__` guard.
4. Run `main.py` from the project root. Then start Python and import `main`; confirm that importing does not print output.
5. Add an `__init__.py` file to a `finance` directory and move the two modules into it. Update imports to use the package path.
6. Draw the import dependency graph and check that no lower-level module imports `main.py`.

Use the solution folder only after you have attempted each step. First write the expected input and output in plain language. Run one small example, then add tests before extending the implementation. Do not copy the solution into the starter folder.

## 10. Independent challenge

Add a `validation.py` module and move transaction validation into it. Make both `ledger.py` and `reporting.py` depend on validation without importing each other. Add a package-level public API in `finance/__init__.py` and document which functions are intended for callers. Verify the package works when launched from the repository root.

Your challenge is independent work. Record the assumptions you made, the test cases you chose and one design alternative you rejected. The reference solution is evidence of one acceptable approach, not the only possible implementation.

**Acceptance criteria**
- The new function or module passes the documented tests for normal, invalid and boundary inputs.
- The independent implementation preserves the public interface and does not mutate caller-owned data unexpectedly.

## 11. Testing and debugging

Test normal imports, valid ledger updates, invalid transaction inputs, boundary amounts, stable report output and the entry point's import behaviour. Reproduce the failure from the documented project root. State a hypothesis about sys.path or top-level execution, then debug the import graph and rerun the tests.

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

Submit the three-module application, its dependency diagram, tests for imports and entry-point behavior, and a short note explaining the module search path. The program must run from the documented project root and importing its modules must not unexpectedly start the report.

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
- Project application: Creates the first maintainable module boundary for P-001, separating ledger operations from report formatting.
- Transfer from: Prior build: DAY-026
- Transfer to: DAY-093 - Modules and bundling concepts
- Recall prompts: What happens when Python imports a module for the first time? | Why use the __main__ guard? | How can a circular import be removed by changing dependency direction?
- Integration checkpoint: Commit ledger.py, reporting.py and main.py; DAY-028 adds explicit domain errors at the module boundaries.
- Failure experiment: Add a top-level print to main.py and import it from a test; observe the unexpected output and move application work behind the __main__ guard.

## 19. Git checkpoint

Commit the lesson code, tests and evidence with a message such as:

```bash
git add book/stage-a-foundations/m03-python-engineering/day-027
git commit -m "feat: complete DAY-027 modules, packages and imports"
```

Review `git diff --cached` before committing. Do not include virtual environments, generated caches, credentials or unrelated files.
