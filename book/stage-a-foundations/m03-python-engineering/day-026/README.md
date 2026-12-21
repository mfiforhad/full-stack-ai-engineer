---
day_id: DAY-026
title: "Functions, arguments and scope"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-025]
lesson_type: introduction
related_projects: [P-001:M-02]
practical_exercises: [LAB-026]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Python engineering; module M03; milestone P-001:M-02."
project_application: "Extends the P-001 validated Python module with functions, arguments and scope."
transfer_from: "Prior build: DAY-025"
transfer_to: "P-001:M-02"
recall_prompts:
  - "What is the main contract or behaviour introduced in this lesson?"
  - "Which failure case did your tests cover, and how did you diagnose it?"
  - "How does this day's work improve the P-001 Python module?"
integration_checkpoint: "Commit the DAY-026 implementation and tests; keep the public interface stable for DAY-027."
failure_experiment: "Introduce one deliberate defect described in the lesson, observe the failing test or runtime behaviour, then restore the correct implementation."
---

# DAY-026 — Functions, arguments and scope

## 1. Context — the problem

The finance report from DAY-025 works, but its logic is still difficult to reuse. If every caller repeats the same formatting and filtering steps, a small change must be copied into several places. A function gives one named operation a clear input and output contract. A good interface also prevents mistakes: an account identifier should not accidentally be passed where an amount belongs, and an omitted note should have a predictable default.

Today you will take repeated ledger operations and turn them into small functions. You will learn the difference between a parameter in a definition and an argument in a call, practise positional and keyword arguments, and see how local names behave during a function call. The final closure keeps one category selection without relying on a global variable. This is the first step from a working script toward a maintainable Python module.

## 2. Measurable learning outcomes

- Define a function with required positional parameters and a deliberate default argument.
- Choose positional and keyword calls so that values cannot be confused.
- Explain local scope and use a closure to create a reusable category-specific report function.

## 3. Prerequisites

- **DAY-025** — complete the referenced earlier lesson before starting this work.
- Python 3.13, a terminal and the repository's working environment.
- You do not need a web framework, database or advanced object-oriented Python for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|---|---|---|
| `function` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `parameter` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `argument` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `positional argument` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `keyword argument` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `default argument` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `return value` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `local scope` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `global scope` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `closure` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |

## 5. First-principles explanation

A function is a named block of code that can receive input, perform a task and return a result. The definition describes parameters; the call supplies arguments. In `def add(a, b)`, `a` and `b` are parameters. In `add(2, 3)`, the values `2` and `3` are arguments. Python assigns positional arguments by their order. Keyword arguments name the parameter explicitly, which makes a call easier to review when several values have similar types.

A default argument supplies a value when the caller omits that argument. A default should represent a safe, unsurprising choice. In this lesson, an omitted transaction note becomes an empty string. Defaults are evaluated when the function is defined, so avoid mutable objects such as lists as defaults. A function can return a value to its caller. Printing is different: it sends text to the screen and returns `None` unless a return statement is used.

Each function call creates a local scope. Parameters and names assigned inside the function are local unless declared otherwise. A local variable disappears from ordinary access when the call finishes. A global variable belongs to the module and can make behaviour depend on hidden state; prefer passing data explicitly. A closure is a function that remembers a value from the enclosing function even after that outer call has returned. The category reporter uses this to remember which category it should total.

Small functions should have one clear job, meaningful names and predictable results. They should not unexpectedly change the caller's list. Returning a new filtered list makes the boundary visible. Before writing a helper, state its input types, output shape, invalid cases and whether it changes any input. Those details form its contract and make tests much easier to write.

## 6. Visual model

```mermaid
flowchart TD
    A["Call make_category_reporter('Food')"] --> B["Outer function validates category"]
    B --> C["Create selected = 'Food'"]
    C --> D["Return inner report function"]
    D --> E["Later call report(rows)"]
    E --> F["Closure reads remembered category"]
    F --> G["category_total(rows, 'Food')"]
    G --> H["Return total to caller"]
```

The arrows describe the order of work and the boundary between caller and implementation. The diagram is a map, not a replacement for reading the code and tracing one concrete input.

## 7. Small example

```python
def format_amount(amount_cents):
    whole, cents = divmod(amount_cents, 100)
    return f"USD {whole}.{cents:02d}"

def make_transaction(category, amount_cents, account_id, note=""):
    return {
        "category": category,
        "amount_cents": amount_cents,
        "account_id": account_id,
        "note": note,
    }

row = make_transaction("Food", 450, "A1")
print(format_amount(row["amount_cents"]))
print(row["note"])
```

Expected output:

```text
USD 4.50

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

1. Write `format_amount(amount_cents)` and return a formatted string; do not print from inside the function.
2. Write `make_transaction(category, amount_cents, account_id, note="")`. Validate non-empty category and account text.
3. Call it once positionally and once with keyword arguments. Compare which call is easier to read.
4. Write `category_total(rows, category)` using a generator expression inside `sum`.
5. Write `make_category_reporter(category)`. Return an inner function that receives rows and uses the selected category.
6. Call two reporters, one for Food and one for Rent, and verify that each remembers its own selection.

Use the solution folder only after you have attempted each step. First write the expected input and output in plain language. Run one small example, then add tests before extending the implementation. Do not copy the solution into the starter folder.

## 10. Independent challenge

Add `account_total(rows, account_id, *, include_pending=False)`. The asterisk makes `include_pending` keyword-only. Demonstrate that calling it positionally raises `TypeError`. Add an optional `currency_code="USD"` to a separate formatter and explain why a default currency is a product decision rather than a universal truth. Keep the original input rows unchanged.

Your challenge is independent work. Record the assumptions you made, the test cases you chose and one design alternative you rejected. The reference solution is evidence of one acceptable approach, not the only possible implementation.

## 11. Testing and debugging

Test a zero amount, a normal amount, a negative amount and a boolean passed as cents. Test missing and whitespace-only category names. Test default and explicit notes. Test the reporter with two categories and with an empty list. Add a test proving that a local variable in one call does not leak into the next call. Run the suite after changing one function signature and inspect the traceback if a caller still uses the old argument order.

Run:

```bash
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-026/tests -v
```

When a test fails, read the assertion and traceback, reproduce the smallest failing case, inspect the value at the function boundary and change one thing at a time. Never weaken a test simply to make the suite green.

## 12. Common mistakes

- Confusing a parameter (the name in a definition) with an argument (the value in a call).
- Passing several same-typed strings positionally and swapping their meaning.
- Printing a result instead of returning it, making the function hard to test.
- Using a mutable list or dictionary as a default parameter.
- Relying on a global variable instead of making required data explicit.
- Assuming a closure is the same as a global variable; the closure captures an enclosing binding.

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

Submit the function module, tests for normal and invalid inputs, two independent category reporters and a short explanation of local scope versus a closure. A reviewer should be able to call each function without reading its implementation and predict its output from the contract.

## 16. Project connection

The work contributes to **P-001 Personal Finance Manager, milestone P-001:M-02 — Validated, tested, packaged Python module**. Keep the interface small and testable; later project work will reuse these functions rather than rewriting the same behaviour.

## 17. References and verification

See `resources.md` for official Python documentation.

## 18. Transfer to the Next Build

The validated finance operations are now named functions with explicit arguments. DAY-027 moves these functions into importable modules so the application can reuse them without executing a whole script.

## 19. Git checkpoint

Commit the lesson code, tests and evidence with a message such as:

```bash
git add book/stage-a-foundations/m03-python-engineering/day-026
git commit -m "feat: complete DAY-026 functions, arguments and scope"
```

Review `git diff --cached` before committing. Do not include virtual environments, generated caches, credentials or unrelated files.
