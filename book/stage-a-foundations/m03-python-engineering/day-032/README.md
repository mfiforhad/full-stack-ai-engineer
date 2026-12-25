---
day_id: DAY-032
title: "Decorators and higher-order functions"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-031]
lesson_type: introduction
related_projects: [P-001:M-02]
practical_exercises: [LAB-032]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Stage A foundations stage; module M03; milestone P-001:M-02"
project_application: "Adds reusable audit and validation behaviour to P-001 transaction processing without mixing cross-cutting concerns into the core parsing and reporting functions."
transfer_from: "DAY-031"
transfer_to: "DAY-033 - Dataclasses and typing"
recall_prompts:
  - "What makes a function higher-order?"
  - "Where does a closure keep its remembered value?"
  - "Why should a decorator use functools.wraps?"
integration_checkpoint: "Apply the audit decorator to one pipeline function; existing callers receive the same return value and errors, and inspect.signature or __name__ exposes the wrapped function metadata."
failure_experiment: "Remove functools.wraps and inspect the decorated function's name and docstring; then restore it and prove that exceptions still propagate unchanged."
---

# DAY-032 — Decorators and higher-order functions

## 1. Context — the problem

Your transaction pipeline now has clear functions for reading, validating and reporting. Soon, several functions may need the same extra behaviour: record that a function was called, measure how long it took, check a permission or validate an input. Copying the same code into every function creates repetition. Changing the behaviour later means editing many places.

A decorator lets you wrap a function with another function. This wrapping step replaces the name used by callers with the returned wrapper while retaining the original callable for delegation. The wrapper can add behaviour before or after the original call while keeping the original function responsible for its main job. A closure lets the wrapper remember configuration, such as an audit label, without using a global variable.

Decorators are powerful, but they can also hide what a function does. Today you will build small, transparent examples and test that the wrapper preserves arguments, return values, metadata and exceptions.

## 2. Measurable learning outcomes

By the end, you can:
- Explain that functions are objects that can be passed to and returned from other functions.
- Write a higher-order function and a closure that remembers a value from an enclosing scope.
- Write a decorator that supports positional and keyword arguments.
- Use `functools.wraps` to preserve the wrapped function's name, documentation and metadata.
- Test normal returns and raised exceptions without accidentally hiding failures.

## 3. Prerequisites

Complete DAY-031. You should be comfortable defining functions, importing modules, reading tracebacks and writing basic tests. No third-party package is needed.

## 4. Key vocabulary

| Term | Plain-language meaning | Technical meaning |
|---|---|---|
| First-class function | A function can be handled like a value. | A callable can be assigned, passed as an argument and returned. |
| Higher-order function | A function that works with other functions. | A function that accepts a callable, returns one, or both. |
| Closure | A function that remembers values from where it was created. | A function together with references to variables in its enclosing lexical scope. |
| Decorator | A wrapper that adds behaviour to a callable. | A callable that accepts a callable and returns a replacement callable. |
| Wrapper | The function that surrounds another function's call. | A callable that delegates to the wrapped callable, often adding pre/post behaviour. |
| Metadata | Information describing a function. | Attributes such as `__name__`, `__doc__` and annotations. |
| `functools.wraps` | A helper that keeps the original function's identity information visible. | A decorator that updates wrapper metadata and sets `__wrapped__`. |

## 5. First-principles explanation

A function is an object. You can store it in a variable, pass it to another function and return it from a function. That is why this works:

```python
def shout(message):
    return message.upper()

def apply_twice(function, value):
    return function(function(value))

print(apply_twice(shout, "hello"))
```

Expected output:

```text
HELLO
```

The function `apply_twice` is higher-order because it accepts another function.

A closure is created when an inner function uses a value from an enclosing function after the enclosing function has returned. It keeps that value available for later calls. For example:

```python
def make_threshold_checker(limit):
    def is_over_limit(amount):
        return amount > limit
    return is_over_limit

small_limit = make_threshold_checker(100)
large_limit = make_threshold_checker(500)
print(small_limit(150))
print(large_limit(150))
```

Expected output:

```text
True
False
```

Each returned function remembers its own limit. The two threshold checkers do not share configuration.

A decorator is commonly written with an outer function that receives the original function, an inner wrapper that accepts `*args` and `**kwargs`, and a return statement that returns the wrapper. The wrapper calls the original function and returns its result. `*args` collects positional arguments; `**kwargs` collects named arguments. Passing both through means the wrapper can support many function signatures.

Without `functools.wraps`, the decorated function's visible name and documentation usually become those of the wrapper. Use `@wraps(function)` directly above the wrapper definition. It copies important metadata and records the original callable in `__wrapped__`; it does not magically preserve every possible behaviour or make a bad wrapper correct.

A decorator should not silently change the function's contract. Unless its purpose explicitly says otherwise, it should preserve the arguments, return value and exceptions. Do not catch every exception just to make logging convenient. Logging a failure and re-raising it can be appropriate; swallowing it makes callers believe the operation succeeded.

## 6. Visual model

```mermaid
flowchart TD
    A["Original function"] --> B["Decorator receives function"]
    B --> C["Decorator returns wrapper"]
    C --> D["Caller invokes decorated function"]
    D --> E["Wrapper receives args and kwargs"]
    E --> F["Optional before behaviour"]
    F --> G["Original function is called"]
    G --> H["Original result or exception"]
    H --> I["Optional after behaviour"]
    I --> J["Return result or propagate exception"]
```

The caller uses the decorated name. That name refers to the wrapper, which delegates to the original function. A closure can supply configuration to the wrapper. If the original function raises an exception, the wrapper should normally let it propagate.

## 7. Small example

```python
from functools import wraps

def announce(label):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            print(f"Starting: {label}")
            return function(*args, **kwargs)
        return wrapper
    return decorate

@announce("category total")
def total(amount, *, fee=0):
    """Return amount plus fee."""
    return amount + fee

print(total(100, fee=5))
print(total.__name__)
```

Expected output:

```text
Starting: category total
105
total
```

The outer `announce` function stores the label. The decorator receives `total`; the wrapper accepts both positional and keyword arguments. `wraps` keeps the public function name as `total`.

## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the problem and run the small examples; predict each output first. | Notes explaining function values and closures. |
| 90 min | Build the configurable audit decorator step by step. | Working decorator and call trace. |
| 75 min | Complete the independent validation-decorator challenge. | New implementation and acceptance checklist. |
| 45 min | Test metadata, arguments, return values and failures. | Passing tests and one repaired failure. |
| 30 min | Answer retrieval questions and explain when not to decorate. | Explain-back notes. |
| 15 min | Commit the tested work. | Focused Git commit. |

## 9. Guided implementation

Use the starter files and build in this order:

1. Write `make_threshold_checker(limit)`. It returns a function that checks whether an amount is above the remembered limit. Create two checkers with different limits and prove they do not share configuration.
2. Write `audit(label)`. It returns a decorator; the decorator receives a function and returns a wrapper.
3. Give the wrapper `*args` and `**kwargs`. Call the original function with both and return the exact result.
4. Add `@wraps(function)` to the wrapper. Check `__name__` and `__doc__`.
5. Record a successful call in the supplied in-memory event list. Do not record a success when the wrapped function raises.
6. Write tests for positional arguments, keyword-only arguments, metadata and exception propagation.

Run:

```bash
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-032/tests -v
python -m unittest discover -s labs/lab-032 -v
```

## 10. Independent challenge

Create a decorator factory called `count_calls(counter)` that increments a caller-supplied counter each time the decorated function is entered. Apply it to a new function that validates an account code.

Acceptance criteria:
- Positional and keyword arguments work.
- The original return value is unchanged.
- The counter increments once per call, including calls that raise.
- The original exception is not swallowed or replaced.
- `__name__` and `__doc__` remain available.
- Two decorated functions can use separate counters.

Do not copy the solution before attempting the task.

## 11. Testing and debugging

Test normal returns, invalid inputs, boundary amounts equal to the threshold, keyword-only arguments, default arguments, raised exceptions, repeated calls and two independent threshold-checking closures. Reproduce a failure with the smallest input, state a hypothesis, then debug one layer at a time. Inspect `__name__`, `__doc__` and `__wrapped__`. If a keyword argument fails, check that the wrapper forwards `**kwargs`. If metadata changes, check the placement of `@wraps`. If an exception disappears, remove broad exception handling or re-raise it.

## 12. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---|---|---|---|
| Keyword arguments fail. | Wrapper accepts only `*args`. | Reproduce with a keyword-only parameter. | Accept and forward `**kwargs`. |
| Decorated function is named `wrapper`. | Missing `functools.wraps`. | Inspect `__name__` and `__doc__`. | Add `@wraps(function)`. |
| Return value becomes `None`. | Wrapper calls but does not return the result. | Compare original and decorated calls. | Return the wrapped call's result. |
| Errors appear to succeed. | Wrapper catches and suppresses exceptions. | Reproduce with a function that raises. | Let the exception propagate or re-raise it. |

## 13. Retrieval and explain-back

- What makes a function higher-order?
- Where does a closure keep its remembered value?
- Why should a decorator use `functools.wraps`?
- What do `*args` and `**kwargs` collect?
- When would a decorator make code harder to understand?

## 14. Completion criteria

- [ ] Explain first-class and higher-order functions in plain language.
- [ ] Build and call two independent closures.
- [ ] Build a decorator that supports positional and keyword arguments.
- [ ] Preserve metadata and return values.
- [ ] Prove that exceptions propagate.
- [ ] Complete the independent challenge before viewing the solution.
- [ ] Run lesson and lab tests and commit the work.

## 15. Assessment evidence

Assessment A-003: submit the decorator, closure examples, test output and a short explanation of the wrapper's contract. **Observable pass rule:** all required normal, invalid and boundary tests pass; the wrapper preserves arguments, return values, metadata and exceptions; and the learner can explain one trade-off of adding an abstraction.

## 16. Project connection

P-001:M-02 (P-001) uses this tested Python module work to add audit behaviour around transaction functions without embedding audit code into parsing or reporting. Adds reusable audit and validation behaviour to P-001 transaction processing without mixing cross-cutting concerns into the core parsing and reporting functions. This is a learning-stage implementation, not a claim that the full project is complete.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|---|---|---|
| docs.python.org — function definitions | Python 3.13.7; 2026-12-16 | Function values, arguments and return values. |
| docs.python.org — glossary: closure | Python 3.13.7; 2026-12-16 | Definition and scope behaviour of closures. |
| docs.python.org — functools.wraps | Python 3.13.7; 2026-12-16 | Wrapped-function metadata and `__wrapped__`. |

## 18. Transfer to the Next Build

- **Build context:** P-001 - Stage A foundations stage; module M03; milestone P-001:M-02
- **Project application:** Adds reusable audit and validation behaviour to P-001 transaction processing without mixing cross-cutting concerns into the core parsing and reporting functions.
- **Transfer from:** DAY-031.
- **Transfer to:** DAY-033 - Dataclasses and typing.
- **Recall prompts:** What makes a function higher-order? Where does a closure keep its remembered value? Why should a decorator use functools.wraps?
- **Integration checkpoint:** Apply the audit decorator to one pipeline function; existing callers receive the same return value and errors, and inspect.signature or __name__ exposes the wrapped function metadata.
- **Failure experiment:** Remove functools.wraps and inspect the decorated function name and docstring; restore it and prove that exceptions still propagate unchanged.

## 19. Git checkpoint

Commit the lesson and lab after both test suites pass. Keep the learner starter separate from the instructor solution.
