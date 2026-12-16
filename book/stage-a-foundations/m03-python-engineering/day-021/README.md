---
day_id: DAY-021
title: "Python data types and truthiness"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-020]
lesson_type: introduction
related_projects: [P-001:M-02]
practical_exercises: [LAB-021]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Defines the validation rules P-001 needs before a transaction amount or description enters the ledger."
transfer_from: "Prior build: DAY-020"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "Why is None different from zero and from an empty string?"
  - "Which values are falsy in Python and why can that surprise a validator?"
  - "When should a numeric string be converted, and what can go wrong?"
integration_checkpoint: "Commit validate_amount_cents.py and the truthiness table; DAY-022 formats the accepted values as text."
failure_experiment: "Replace the explicit None check with if not value: and observe that zero and empty text fail for different reasons; restore the explicit checks."
---

# DAY-021 — Python data types and truthiness

## 1. Context — the problem

The Personal Finance Manager will eventually accept transactions from a command line, a file and an import. Every one of those inputs can contain a value that looks reasonable but is wrong for a financial record: a missing amount, the text `"12"` instead of the number `12`, the word `"abc"` where a number belongs, or a boolean that accidentally arrived from a configuration file.

This lesson builds the first line of defence. You will learn what a Python value is, how to inspect its type, and how to decide whether a value is present, empty, zero or invalid. That distinction matters because `0` is a valid transaction amount in a correction or a zero-value adjustment, while `None` means that no amount was supplied at all.

The day belongs to P-001:M-02, the milestone that turns a collection of small scripts into a validated, tested Python module. The work here is deliberately small, but it defines the input rules that every later P-001 function will reuse.

## 2. Measurable learning outcomes

- Classify transaction values as `int`, `float`, `str`, `bool` or `None`, and explain the type each value carries.
- Predict whether a value is truthy or falsy before running a condition.
- Validate a transaction amount with explicit `None`, zero and empty-string checks.

## 3. Prerequisites

- **DAY-020 — Module gate: programming logic and mathematics.** You should already be able to write conditions, read a traceback and explain why money is stored with an explicit precision policy.
- A working Python 3.13 environment from DAY-004.
- A terminal or editor where you can create and run a `.py` file.

You do not need to know classes, exceptions, databases or web frameworks for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|------|------------------------|---------------------------|
| Value | A piece of data that a program can store or use. | An object with an identity, a type and a value. |
| Type | The kind of value, such as a whole number or text. | The object's class, which determines supported operations. |
| `int` | A whole number such as `1250`. | An immutable integer object with unlimited precision (subject to memory). |
| `float` | A number with a decimal point such as `12.5`. | An IEEE-754 binary floating-point value; unsuitable for exact money. |
| `str` | Text such as `"Coffee"`. | An immutable sequence of Unicode code points. |
| `bool` | A truth value: `True` or `False`. | A subclass of `int` whose values are `1` and `0` in numeric contexts. |
| `None` | A missing value where nothing was supplied. | A singleton object of type `NoneType`, used to mean “no value supplied”. |
| Truthiness | Whether Python treats a value as true or false in a condition. | The result of `bool(value)`; some empty or zero values are falsy. |

## 5. First-principles explanation

A Python variable is a name that refers to an object. The object has a type, and the type controls what the object can do. `type(value)` reports the object's class. This is useful because Python will not silently turn `"12"` into `12` when you add or compare numbers. The string and the integer are different kinds of value.

Money is a good place to see why types matter. A whole number of cents, such as `1250`, is an `int`. The decimal-looking value `12.50` is a `float` in Python source code, and binary floats cannot represent every decimal fraction exactly. The course already introduced a decimal money policy in M02. In this lesson, use integer cents for stored transaction amounts and use `float` only as an example of a type and a conversion result. Do not use a float as the authoritative money value.

`bool` is a special case: `True` and `False` are instances of `bool`, and `bool` is a subclass of `int`. That means `isinstance(True, int)` is true. A validator that only checks `isinstance(value, int)` will accept `True` as an amount, which is almost never what a finance program wants. Check for `bool` before checking for `int`.

`None` is not zero, not an empty string and not `False`. It means “no value was supplied”. Zero means “the amount is zero”. An empty string means “text was supplied, but it contains no characters”. These three states should produce different validation messages because the learner or the next program needs to know what to fix.

Truthiness is Python's rule for converting a value to a boolean in a condition. `bool(0)`, `bool(0.0)`, `bool("")`, `bool([])` and `bool(None)` are all `False`. Almost every other value is truthy, including `-1`, `"0"`, `" "` and a non-empty list. This is convenient for “does this collection contain anything?” but dangerous for validation. `if amount_cents:` rejects a valid zero, while `if amount_cents is None:` checks only for a missing value and leaves zero alone.

Conversion is explicit. `int("12")` returns `12`, but `int("12.50")` raises `ValueError` because the text is not a whole-number literal. `float("12.50")` returns a float, which may be useful for a quick check but is not an exact money value. A good validator decides which conversion is allowed, catches the failure and returns a clear reason instead of letting the program crash.

## 6. Visual model

```
raw input
   |
   v
+------------------+       yes      +------------------+
| value is None?   | ---------------> | missing amount   |
+------------------+                  +------------------+
   | no
   v
+------------------+       yes      +------------------+
| value is bool?   | ---------------> | reject boolean   |
+------------------+                  +------------------+
   | no
   v
+------------------+       yes      +------------------+
| value is int?    | ---------------> | check >= 0       |
+------------------+                  +------------------+
   | no
   v
+------------------+       yes      +------------------+
| value is text?   | ---------------> | parse whole text |
+------------------+                  +------------------+
   | no
   v
reject unsupported type
```

The order matters. Check `None`, then `bool`, then the numeric type you accept, then text. A later check should not hide an earlier, more specific reason.

## 7. Small example

Create `starter/amounts_demo.py` with the following code, or type it into the interpreter.

```python
values = [1250, 12.5, "Coffee", True, None, 0, "", "0"]
for value in values:
    print(repr(value), type(value).__name__, bool(value))
```

Expected output:

```text
1250 int True
12.5 float True
'Coffee' str True
True bool True
None NoneType False
0 int False
'' str False
'0' str True
```

Read the output line by line. `repr()` shows that `"0"` is text, not the number zero. `bool("0")` is `True` because the string contains one character. That is why a condition alone cannot tell you whether an amount is valid.

## 8. Five-hour learning plan

| Time | Activity | What you produce |
|------|----------|------------------|
| 45 minutes | Read the problem, explanation and vocabulary; run the small example. | A type-and-truthiness table for the eight values. |
| 90 minutes | Guided implementation of `classify`, `validate_amount_cents` and `describe_transaction`. | A working `amounts.py` with clear return values. |
| 75 minutes | Independent challenge: reject negative and non-integer text while accepting zero. | An extended validator and a short explanation. |
| 45 minutes | Testing and debugging: normal, invalid and boundary cases; run the failure experiment. | A test log with observed results. |
| 30 minutes | Notes, active recall and explain-back without looking at the code. | Three answers in your learning log. |
| 15 minutes | Git checkpoint: commit the module and the table. | A reviewable commit. |

If a step takes longer, record why. Do not pad the session to reach five hours; the goal is understanding and evidence.

## 9. Guided implementation

1. Create `starter/amounts.py`. Write `classify(value)` so it returns one of `"missing"`, `"boolean"`, `"integer"`, `"float"`, `"text"` or `"other"`. Check `None` and `bool` before `int`.
2. Write `validate_amount_cents(value)` that returns a pair `(is_valid, reason)`. A valid amount is an `int` that is not a `bool` and is greater than or equal to zero. `None` must return `(False, "amount is missing")`. A boolean must return a rejection reason.
3. Add a text branch to `validate_amount_cents`. Strip surrounding spaces, reject empty text, accept only digits with an optional leading sign for whole cents, and reject text such as `"12.50"` in this integer-cents function. Explain why the decimal form should be handled by a dedicated parser rather than a loose `float()` call.
4. Write `describe_transaction(amount_cents, note)` that returns a short sentence such as `"1250 cents: Coffee"`. Reject an empty note with a clear reason instead of producing a misleading description.
5. Run the module in the interpreter and compare every result with your table. Do not change a function until you can state which input and which branch produced the result.

```bash
python starter/amounts_demo.py
python -m unittest discover -s tests -v
```

The tests in `tests/` import the completed module from `solution/`. Run them after you finish the guided steps; if you want to test your own starter, copy it into `solution/amounts.py` only after you have attempted the work.

## 10. Independent challenge

A transaction import contains amounts in several forms. Extend the validator so it can also accept whole-number text such as `"1250"` and `"0"`, while rejecting `"12.50"`, `"-5"`, an empty string, `None`, `True` and `12.5`.

**Acceptance criteria**

- The function returns `True` for the integer `0` and a reason that says the amount is valid.
- The function returns `False` for `None`, `True`, `12.5`, `"-5"`, `""`, `"abc"` and `"12.50"`.
- The function never raises an exception for those inputs.
- A short note explains why `if amount_cents:` is not a correct validation check.
- At least one test covers the boundary value zero.

Do not copy the solution. Write your version first, then compare behaviour and reasons.

## 11. Testing and debugging

Use a table with three kinds of case.

| Case type | Input | Expected result |
|-----------|-------|-----------------|
| Normal | `1250` | valid integer amount |
| Normal | `"1250"` | valid whole-number text |
| Invalid | `None` | missing amount |
| Invalid | `True` | boolean rejected |
| Invalid | `12.5` | float rejected for stored cents |
| Invalid | `"12.50"` | decimal text rejected by this integer-cents validator |
| Boundary | `0` | valid; zero is not missing |

Run the tests with `python -m unittest discover -s tests -v`. Read the first failing assertion, not the last line of output. Reproduce the failure in the interpreter with the smallest input. Form a hypothesis about the branch that produced the result. Inspect the value with `type()` and `repr()`. Change one thing. Re-run the test. Add a regression case for the defect you found.

Debugging routine:

1. Reproduce the failure with the smallest input.
2. Read the full error or assertion message.
3. Identify the branch that returned the wrong result.
4. Inspect `type(value)`, `repr(value)` and `bool(value)`.
5. State a hypothesis before changing code.
6. Change one condition or conversion.
7. Re-run all cases, not only the failing one.
8. Record the cause and the fix in your learning log.

## 12. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---------|-------|-----------|-----|
| Zero is reported as missing. | `if not amount_cents:` treats `0` as false. | Print `bool(0)` and `amount_cents is None` for the failing row. | Check `is None` explicitly; do not use truthiness to mean presence. |
| `True` is accepted as an amount. | `bool` is a subclass of `int`, so an integer check passes. | Print `isinstance(True, int)` and `type(True).__name__`. | Reject `bool` before accepting `int`. |
| `"12.50"` crashes the program. | `int("12.50")` raises `ValueError`. | Reproduce with the exact string and read the exception. | Reject decimal text in the integer-cents parser or route it to a decimal parser. |
| `"0"` is treated as an amount of zero without conversion. | The string is truthy and is not an `int`. | Print `type("0")` and `bool("0")`. | Convert deliberately and validate the converted value. |
| The reason says “invalid” for every failure. | The function collapses distinct states into one branch. | Compare `None`, `0`, `""` and `"abc"` results. | Return a specific reason for each state. |

## 13. Retrieval and explain-back

Answer without looking at the code:

1. Why is `None` different from zero and from an empty string?
2. Which values are falsy in Python and why can that surprise a validator?
3. When should a numeric string be converted, and what can go wrong?
4. What does `type(value)` tell you that `bool(value)` does not?
5. Why is `True` dangerous in a validator that checks for integers?

Then explain to a partner, in two minutes, why a finance program should store integer cents rather than a float. Name one input that would expose the difference.

## 14. Completion criteria

- [ ] I can classify `int`, `float`, `str`, `bool` and `None` values correctly.
- [ ] I can explain the difference between `None`, `0` and `""` with examples.
- [ ] My validator accepts zero and rejects booleans and unsupported values.
- [ ] I ran the normal, invalid and boundary cases and recorded the results.
- [ ] I completed the failure experiment and restored the explicit checks.
- [ ] I can explain why truthiness is not presence.
- [ ] I committed the module and the truthiness table.

## 15. Assessment evidence

Observable evidence for A-003:

- A type-and-truthiness table covering at least eight values, including `None`, `0`, `""`, `"0"` and `True`.
- A passing test run for `validate_amount_cents` and `describe_transaction`.
- A short written explanation of why zero is valid but `None` is missing.

**Pass rule:** the table is correct, the tests pass from a clean checkout, and the explanation distinguishes presence, zero and emptiness. A learner who only submits code without the explanation has not met the standard.

## 16. Project connection

P-001 needs a trustworthy boundary between raw input and a ledger row. This lesson defines that boundary for amounts and descriptions: missing data is rejected, zero is allowed, booleans are not amounts, and text must be converted deliberately. The work contributes to **P-001:M-02 — Validated, tested, packaged Python module**. Keep the functions small so the packaging and pytest work later in M03 can test them directly.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
| [Python built-in types](https://docs.python.org/3/library/stdtypes.html) | Python 3.13.7, checked 2026-12-16 | Truth-value testing and numeric types. |
| [Python built-in functions: type and bool](https://docs.python.org/3/library/functions.html) | Python 3.13.7, checked 2026-12-16 | `type()`, `bool()` and conversion behavior. |
| [Python tutorial: numbers](https://docs.python.org/3/tutorial/introduction.html#numbers) | Python 3.13.7, checked 2026-12-16 | Integer and floating-point examples. |

The examples were run with Python 3.13.7. The claims about truthiness and `bool` being a subclass of `int` are stable language behavior, not version-specific tricks.

## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02.
- **Project application:** Defines the validation rules P-001 needs before a transaction amount or description enters the ledger.
- **Transfer from:** Prior build: DAY-020. You already have conditions, traces and a money precision policy.
- **Transfer to:** P-001:M-02 - Validated, tested, packaged Python module.
- **Recall prompts:** Why is None different from zero and from an empty string? Which values are falsy in Python and why can that surprise a validator? When should a numeric string be converted, and what can go wrong?
- **Integration checkpoint:** Commit validate_amount_cents.py and the truthiness table; DAY-022 formats the accepted values as text.
- **Failure experiment:** Replace the explicit None check with if not value: and observe that zero and empty text fail for different reasons; restore the explicit checks.

This build unlocks DAY-022, where the accepted values become readable text, and it feeds the validated module that P-001:M-02 will package.

## 19. Git checkpoint

```bash
git add book/stage-a-foundations/m03-python-engineering/day-021 starter solution tests
git commit -m "learn: complete DAY-021 Python data types and truthiness"
```

Your commit should include the type-and-truthiness table and the test results. The instructor solution is in `solution/amounts.py`; keep it separate from the starter while you work.
