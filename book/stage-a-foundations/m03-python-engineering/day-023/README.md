---
day_id: DAY-023
title: "Lists, tuples and comprehensions"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-013]
lesson_type: practice
related_projects: [P-001:M-02]
practical_exercises: [LAB-023]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Gives P-001 a mutable transaction collection and a stable category order for later summaries."
transfer_from: "Prior build: DAY-013"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "When should you use a tuple instead of a list?"
  - "What does a slice copy, and what does it not copy?"
  - "Why is a list comprehension easier to review than a loop with append?"
integration_checkpoint: "Commit transactions.py and the list-versus-tuple note; DAY-024 indexes the same rows by category."
failure_experiment: "Assign copy = rows instead of copy = list(rows), mutate the copy and observe the original change; explain aliasing and fix the copy."
---

# DAY-023 — Lists, tuples and comprehensions

## 1. Context — the problem

A ledger is an ordered collection. New transactions arrive at the end, a report reads the most recent rows, and a filter selects only the rows that matter. Python's list is the natural container for that order. But not every part of a transaction should be mutable: once a record is accepted, its description and amount should not be edited in place by an unrelated function.

This lesson separates the container from the record. You will store records as tuples inside a list, copy safe slices, add and remove entries without accidental aliasing, and build derived collections with comprehensions. A zero-value adjustment is kept in the ledger but excluded from the positive summary. The result is a small ledger toolkit that DAY-024 can extend with dictionary lookup.

The work contributes to P-001:M-02. The functions are deliberately pure: they return a new list instead of mutating a shared one. That choice makes the later pytest and packaging work much easier to reason about.

## 2. Measurable learning outcomes

- Index and slice a transaction list while explaining what is copied.
- Append and remove records without mutating an unexpected alias.
- Build a filtered list of transaction amounts with a list comprehension.

## 3. Prerequisites

- **DAY-013 — Introduction to Python.** You should be able to use a list, a loop and a function.
- **DAY-021 and DAY-022.** You should have a validated integer-cent amount and a cleaned text description.
- A Python 3.13 environment and the ability to run unit tests.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|------|------------------------|---------------------------|
| List | An ordered, changeable collection. | A mutable sequence of references to objects. |
| Tuple | A small fixed record. | An immutable, ordered sequence, often used for heterogeneous fields. |
| Index | A zero-based position in an ordered sequence. | A zero-based offset used for lookup. |
| Slice | A copied range of a sequence. | A new list produced by `items[start:stop:step]`. |
| Append | Add one item at the end. | Mutate a list with `list.append(item)`. |
| Comprehension | A compact way to build a collection. | A list/set/dict display with an expression and optional filter. |
| Alias | A second name for the same object. | Two references whose `id()` values are equal. |
| Shallow copy | A new outer container with the same inner references. | A list copy that does not recursively copy nested objects. |

## 5. First-principles explanation

A Python list is a mutable sequence of references. The list itself has an identity, an order and a length. `ledger[0]` returns the object at index zero; `ledger[-1]` returns the last object. A slice such as `ledger[1:4]` creates a new list containing references to the same records. Changing the outer slice, for example by appending to it, does not change the original list. Changing a mutable object inside the slice would be visible through both lists because the inner object is shared. This is the difference between copying the container and copying everything inside it.

A tuple is immutable. Once created, its sequence of references cannot be changed. That makes a tuple a good fit for a transaction record such as `("Coffee", 450)`: the record should be replaced, not edited in place. Tuple immutability is shallow. If a tuple contains a list, that list can still be changed. Use tuples for small records and do not treat immutability as a deep freeze.

`append()` mutates a list in place and returns `None`. `remove()` removes the first matching value and also mutates in place. `pop()` removes and returns an item by index. If two names refer to the same list, an append through either name is visible through both. This aliasing is a common source of surprising test results. A pure function that returns `ledger + [transaction]` avoids the problem by creating a new outer list.

A list comprehension builds a new list from an iterable: `[amount for _, amount in ledger if amount > 0]`. The part before `for` is the output expression; the `for` clause supplies records; the optional `if` filters them. A comprehension is not automatically better than a loop. It is clearer when the operation is a simple transformation and the result is a new list. A loop is clearer when you need complex branching, logging or side effects.

Nested collections let you group records without a database. A list of lists can represent categories, but the shape must be explained and tested. Prefer a small, explicit structure over deeply nested anonymous lists.

## 6. Visual model

```
ledger = [
    ("Coffee",   450),
    ("Rent",   95000),
    ("Adjustment", 0),
]

index:      0          1          2
slice:  ledger[0:2] -> [("Coffee", 450), ("Rent", 95000)]
last:   ledger[-1]  -> ("Adjustment", 0)
filter: [amount for _, amount in ledger if amount > 0]
        -> [450, 95000]
```

A slice copies the outer list. The tuple records inside are shared references, but because the tuples are immutable, that sharing is safe for this lesson.

## 7. Small example

Create `starter/ledger_demo.py` and run it.

```python
ledger = [("Coffee", 450), ("Rent", 95000), ("Adjustment", 0)]
print(len(ledger))
print(ledger[0])
print(ledger[-1])
print(ledger[1:3])
positive = [amount for _, amount in ledger if amount > 0]
print(positive)
print(sum(positive))
```

Expected output:

```text
3
('Coffee', 450)
('Adjustment', 0)
[('Rent', 95000), ('Adjustment', 0)]
[450, 95000]
95450
```

The underscore in `for _, amount in ledger` is a convention that says the description is available but intentionally unused in that expression. The zero-value adjustment demonstrates the boundary between positive and non-positive amounts.

## 8. Five-hour learning plan

| Time | Activity | What you produce |
|------|----------|------------------|
| 45 minutes | Read the explanation and vocabulary; run the small example. | A sketch of ledger, record and slice. |
| 90 minutes | Guided implementation of add, remove, recent slice, filtered amounts and running total. | A working `ledger_tools.py`. |
| 75 minutes | Independent challenge: group descriptions and handle empty records. | A tested function and a short design note. |
| 45 minutes | Testing and debugging: aliasing, invalid index, empty list and tuple immutability. | A test log with observed results. |
| 30 minutes | Notes and active recall without looking at the code. | Answers to the recall prompts. |
| 15 minutes | Git checkpoint. | A reviewable commit. |

## 9. Guided implementation

1. Create `starter/ledger_tools.py`. Represent a transaction as a two-item tuple `(description, amount_cents)`.
2. Implement `add_transaction(ledger, transaction)`. Validate that the ledger is a list and the transaction is a tuple with a non-empty string and a non-negative integer amount. Return a new list; do not mutate the input.
3. Implement `remove_transaction(ledger, index)`. Return a new list with the selected record removed. Raise `IndexError` for a missing index and `TypeError` for a non-integer index.
4. Implement `recent_transactions(ledger, count)` as a negative-index slice. For `count=0`, return an empty list.
5. Implement `positive_amounts(ledger)` as a list comprehension. Return a new list of integer amounts strictly greater than zero.
6. Implement `running_total(ledger)` returning a list of cumulative sums. Use a loop and explain why a comprehension alone is not the clearest tool for this stateful calculation.
7. Add a nested example that groups two short lists of transactions and prints their lengths. Explain the outer and inner shapes.
8. Run the tests and the demo.

```bash
python book/stage-a-foundations/m03-python-engineering/day-023/starter/ledger_demo.py
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-023/tests -v
```

The tests import the completed module from `solution/`.

## 10. Independent challenge

Add `descriptions_longer_than(ledger, minimum_length)` that returns a new list of descriptions whose cleaned length is greater than the minimum. Then add a nested summary: group the ledger into two lists, one for positive amounts and one for non-positive amounts, and return their lengths as a tuple.

**Acceptance criteria**

- The original ledger is unchanged after every function call.
- An empty ledger returns empty results without an exception.
- A non-positive amount remains in the ledger but is excluded from the positive summary.
- An invalid index raises a specific exception instead of removing the wrong item.
- A tuple record cannot be edited with `record[1] = 100`.
- The nested result has a documented shape and a test.

Attempt the challenge before comparing with `solution/ledger_tools.py`.

## 11. Testing and debugging

| Case type | Input | Expected result |
|-----------|-------|-----------------|
| Normal | three mixed transactions | original order preserved |
| Normal | `recent_transactions(ledger, 2)` | new list with last two records |
| Invalid | `remove_transaction(ledger, 99)` | `IndexError` |
| Invalid | a list record instead of a tuple | `TypeError` |
| Boundary | empty ledger | empty results, no exception |
| Boundary | `count=0` | empty list |
| Aliasing | append to a second name | both names see the mutation |

Debugging routine:

1. Reproduce the failure with the smallest ledger.
2. Print `id(ledger)`, `len(ledger)` and the failing record.
3. Check whether the function returned a new list or mutated the input.
4. State a hypothesis about aliasing, index or type.
5. Change one line and re-run the normal, invalid and boundary cases.
6. Add a regression test for the exact failure.

If a tuple assignment raises `TypeError`, that is expected: replace the record instead of editing it. If a test sees an unexpected extra record, look for an alias and an in-place `append()`.

## 12. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---------|-------|-----------|-----|
| The original ledger changes after `add_transaction`. | The function called `append()` on the input list. | Compare `id()` before and after. | Return `ledger + [transaction]` or a copy. |
| Removing the wrong record. | The index was treated as a value or the list shifted. | Print the list and index before removal. | Validate the index and remove by position on a copy. |
| A slice mutation changes the original outer list. | The learner assumed a slice is always a deep copy. | Append to the slice and inspect the original. | Remember slices copy the outer container only. |
| A record edit raises `TypeError`. | Tuples are immutable. | Read the assignment target. | Replace the tuple in a new list. |
| A comprehension returns descriptions instead of amounts. | The expression before `for` is wrong. | Read the first expression in the comprehension. | Use `amount` as the output expression. |

## 13. Retrieval and explain-back

Answer without looking at the code:

1. When should a ledger be a list, and when should each record be a tuple?
2. What does a slice copy, and what does it not copy?
3. Why can a list comprehension be clearer than a loop that appends?
4. What does `append()` return, and why is that easy to miss?
5. Why is tuple immutability shallow?

Then explain to a partner why `ledger + [record]` is safer for a testable function than `ledger.append(record)`.

## 14. Completion criteria

- [ ] I can index and slice a list and state what was copied.
- [ ] I can add and remove records without mutating the caller's list.
- [ ] I can write a filtered list comprehension.
- [ ] I tested normal, invalid, boundary and aliasing cases.
- [ ] I can explain why a transaction record is a tuple.
- [ ] I completed the failure experiment.
- [ ] I committed the module and the test log.

## 15. Assessment evidence

Observable evidence for A-003:

- A ledger module with add, remove, recent slice, positive filter and running total.
- A test log showing the original list identity and contents after each operation.
- A short explanation of shallow copy, tuple immutability and comprehension scope.

**Pass rule:** all tests pass, the original ledger is unchanged by pure operations, and the learner can explain the difference between mutating a list and rebinding a name. A solution that only produces the expected output but mutates shared state does not pass.

## 16. Project connection

P-001 needs an ordered ledger that later code can read, filter and summarize. This lesson supplies the list and tuple shapes and the pure operations that keep test results predictable. The work contributes to **P-001:M-02 — Validated, tested, packaged Python module**. DAY-024 will index those rows by category and add set-based account deduplication.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
| [Python data structures tutorial](https://docs.python.org/3/tutorial/datastructures.html) | Python 3.13.7, checked 2026-12-16 | Lists, tuples, slicing and comprehensions. |
| [Python built-in types: lists](https://docs.python.org/3/library/stdtypes.html#lists) | Python 3.13.7, checked 2026-12-16 | Mutable sequence operations and slice semantics. |
| [Python built-in types: tuples](https://docs.python.org/3/library/stdtypes.html#tuples) | Python 3.13.7, checked 2026-12-16 | Tuple immutability and sequence behavior. |
| [Python tutorial: list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions) | Python 3.13.7, checked 2026-12-16 | Comprehension expression and filter order. |

Examples were executed with Python 3.13.7.

## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02.
- **Project application:** Gives P-001 a mutable transaction collection and a stable category order for later summaries.
- **Transfer from:** Prior build: DAY-013.
- **Transfer to:** P-001:M-02 - Validated, tested, packaged Python module.
- **Recall prompts:** When should you use a tuple instead of a list? What does a slice copy, and what does it not copy? Why is a list comprehension easier to review than a loop with append?
- **Integration checkpoint:** Commit transactions.py and the list-versus-tuple note; DAY-024 indexes the same rows by category.
- **Failure experiment:** Assign copy = rows instead of copy = list(rows), mutate the copy and observe the original change; explain aliasing and fix the copy.

The next build adds keyed lookup and set membership, so the ordered record shapes from this lesson become the values stored in those structures.

## 19. Git checkpoint

```bash
git add book/stage-a-foundations/m03-python-engineering/day-023 labs/lab-023
git commit -m "learn: complete DAY-023 lists tuples and comprehensions"
```

Include the ledger demo, tests and the aliasing note. The complete implementation is in `solution/ledger_tools.py`.
