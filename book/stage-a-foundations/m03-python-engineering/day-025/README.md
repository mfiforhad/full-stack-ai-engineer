---
day_id: DAY-025
title: "Review and integration - Python basics"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: []
lesson_type: review
related_projects: [P-001:M-02]
practical_exercises: [LAB-025]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Produces the first coherent P-001 Python basics slice: validated transactions, category totals and a readable summary."
transfer_from: "Prior build: DAY-021, DAY-022, DAY-023, DAY-024"
transfer_to: "P-001:M-02 - Validated, tested, packaged Python module"
recall_prompts:
  - "Which data structure holds the ledger, and which one indexes it?"
  - "How do you prove that a copy is independent from the original list?"
  - "What makes a transaction invalid instead of merely empty?"
integration_checkpoint: "Commit finance_basics.py with passing tests; P-001:M-02 packages this module and DAY-026 decomposes it into functions with clearer arguments."
failure_experiment: "Copy the transaction list with copy = rows, append an invalid row and observe the original report change; replace the alias with an explicit list copy and rerun every test."
---

# DAY-025 — Review and integration - Python basics

## 1. Context — the problem

The previous four days produced small pieces: typed values, formatted text, ordered records and keyed indexes. A learner can pass each lesson and still struggle when the pieces must work together. The integration problem is always the same: does the data keep its meaning as it moves from input to validation, from validation to storage, from storage to summary?

Today you build a small but coherent finance report. It accepts a transaction record, validates it, formats it, stores it in a list, totals categories in a dictionary and lists unique accounts in a set. You will also test the boundary where a copy stops being independent: aliasing. The goal is not a large application; it is a trustworthy slice that P-001:M-02 can package.

This is a review lesson. Use the recall prompts before looking at notes. When a function fails, identify the concept from an earlier day rather than guessing at a new trick.

## 2. Measurable learning outcomes

- Rebuild a validated transaction ledger from a blank file.
- Explain mutation, aliasing and immutability with a reproducible example.
- Produce a deterministic category and account summary for the P-001 finance slice.

## 3. Prerequisites

- **DAY-021 — data types and truthiness.** You need explicit missing-value checks.
- **DAY-022 — strings, Unicode and formatting.** You need a readable receipt line.
- **DAY-023 — lists, tuples and comprehensions.** You need an ordered ledger and pure list operations.
- **DAY-024 — dictionaries and sets.** You need category totals and account uniqueness.

If any prerequisite feels uncertain, revisit its retrieval section first. This day assumes the vocabulary, not a perfect memory of every line.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|------|------------------------|---------------------------|
| Integration | Making separate parts work as one. | Verifying that data contracts hold across function boundaries. |
| Mutation | Changing an object in place. | A state change that is visible through every reference to the object. |
| Alias | Another name for the same object. | Two references with the same identity; mutating one is visible through the other. |
| Immutability | Unable to change after creation. | A property of objects such as strings and tuples whose value cannot be mutated. |
| Copy | A separate outer container. | A new list whose elements are shallowly shared unless copied explicitly. |
| Regression | A defect that returns after appearing fixed. | A previously passing behavior that a change breaks; protect it with a test. |
| Deterministic | Same input, same output. | A result whose order and value do not depend on incidental hash or set order. |
| Evidence | Proof that the behavior was observed. | Test output, a recorded command and a short explanation tied to the requirement. |

## 5. First-principles explanation

A finance report is a chain of contracts. The validator promises that a stored record has a non-empty category, a non-negative integer amount and a non-empty account id. The formatter promises that the record becomes readable text without changing its value. The ledger promises order. The dictionary promises lookup by category. The set promises uniqueness. If any function breaks its contract, a later function may still appear to work while producing a misleading total.

Mutation and aliasing explain many integration failures. A list is mutable. Two names can refer to the same list, and an append through one name is visible through the other. A tuple record is immutable, but a tuple containing a mutable object is only shallowly immutable. A slice or `list(rows)` copies the outer list; it does not deep-copy every nested object. For this finance slice, the records are tuples of immutable fields, so copying the outer list is enough to keep reports independent.

Immutability is a design choice, not a moral rule. You still need to add transactions, so the ledger must be replaceable. The useful discipline is to return a new ledger from an operation instead of editing a shared one behind the caller's back. That makes tests independent and makes the report reproducible.

A deterministic report sorts category keys and account ids before display. A dictionary preserves insertion order, which is useful, but it is not a guarantee that the order is the one a reader expects. A set has no meaningful display order at all. Sorting converts an internal structure into a stable user-facing result.

Finally, integration evidence is stronger than “it ran.” A passing test suite, a command that reproduces the report, and a short explanation of the data contract together show that the slice works for the stated cases and fails for the stated invalid cases.

## 6. Visual model

```
raw record
  (category, amount_cents, account_id)
        |
        v
  validate  --- invalid ---> clear error or rejection
        |
        v
  append to ordered ledger (new list)
        |
        +--> format receipt line
        |
        +--> category totals (dict)
        |
        +--> account ids (set)
        |
        v
  deterministic report (sorted keys and ids)
```

The report reads the same validated records through three views. It does not re-parse raw text in three different ways.

## 7. Small example

Create `starter/finance_demo.py` and run it.

```python
ledger = [
    ("Food", 450, "A1"),
    ("Rent", 95000, "A2"),
    ("Food", 300, "A1"),
]

total = sum(amount for _, amount, _ in ledger)
by_category = {}
for category, amount, _ in ledger:
    by_category[category] = by_category.get(category, 0) + amount
accounts = sorted({account for _, _, account in ledger})
print(f"Total: {total} cents")
print(sorted(by_category.items()))
print(accounts)
```

Expected output:

```text
Total: 95750 cents
[('Food', 750), ('Rent', 95000)]
['A1', 'A2']
```

Run the report twice. The sorted output should be identical. Then change the last record to `("Travel", 300, "A3")` and observe that the total is unchanged, while the category breakdown changes and `A3` appears in the account list.

## 8. Five-hour learning plan

| Time | Activity | What you produce |
|------|----------|------------------|
| 45 minutes | Retrieval warm-up: answer the three recall prompts from memory. | A short written baseline, then notes checked. |
| 90 minutes | Guided integration of validation, formatting, ledger, totals and account set. | A working `finance_basics.py`. |
| 75 minutes | Independent challenge: deterministic report and copy isolation. | A tested report function and an aliasing note. |
| 45 minutes | Test and debug the full slice: normal, invalid, boundary and regression cases. | A test log with commands and output. |
| 30 minutes | Explain-back: trace one record from raw input to report line. | A concept map or two-minute explanation. |
| 15 minutes | Git checkpoint. | A reviewable commit. |

## 9. Guided implementation

1. Create `starter/finance_basics.py`. Define the record shape `(category, amount_cents, account_id)`.
2. Implement `validate_record(record)` returning a normalized tuple or raising `TypeError`/`ValueError`. Reuse the rules from DAY-021 and DAY-024: no `None`, no boolean amount, no negative amount, no empty text.
3. Implement `add_record(ledger, record)` returning a new list with the validated record appended.
4. Implement `format_record(record)` with an f-string. Use integer cents and two digits. Keep Unicode intact.
5. Implement `summarize(ledger)` returning `(total_cents, totals_by_category, account_ids)`. Totals and ids should be new objects.
6. Implement `render_report(ledger)` with a header, one line per sorted category and a final total. Do not depend on set order.
7. Implement `copy_ledger(ledger)` as `list(ledger)`. Write a test that appends to the copy and proves the original length is unchanged.
8. Run the full test suite and the demo.

```bash
python book/stage-a-foundations/m03-python-engineering/day-025/starter/finance_demo.py
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-025/tests -v
```

The tests import the completed module from `solution/`.

## 10. Independent challenge

Add `report_for_account(ledger, account_id)` returning a deterministic report of that account's records and total. Then add an invalid record through a copied ledger and prove the original report is unchanged.

**Acceptance criteria**

- An empty ledger produces a report with total zero and no category lines.
- An invalid record raises a specific exception and is not appended to the original.
- A copied ledger can be changed without changing the original.
- Category lines are sorted; account ids are sorted before display.
- A record with Unicode text formats without an encoding error.
- The report total equals the sum of category totals.
- At least one regression test covers a defect found during the session.

Attempt the challenge before opening `solution/finance_basics.py`. The explanation of copy isolation is part of the evidence.

## 11. Testing and debugging

| Case type | Input | Expected result |
|-----------|-------|-----------------|
| Normal | Food, Rent and Travel records | sorted categories, correct total |
| Normal | duplicate account | account id appears once |
| Invalid | empty category or account | `ValueError` |
| Invalid | boolean or negative amount | `TypeError` or `ValueError` |
| Boundary | empty ledger | total zero, no category rows |
| Boundary | zero amount | valid record, no effect on total |
| Aliasing | append to `copy_ledger(rows)` | original length unchanged |
| Regression | previously failing record | remains covered by a test |

Debugging routine:

1. Reproduce with the smallest ledger that shows the defect.
2. Print the record, the function boundary and the resulting structure.
3. Compare identity with `id()` when you suspect aliasing.
4. State a hypothesis about the contract that was broken.
5. Change one function and re-run the full normal, invalid, boundary and regression set.
6. Record the cause, the fix and the test that now protects it.

If a total is wrong, compare the per-category totals with the raw records before changing the summation. If the original report changes after a copy is edited, inspect the copy expression and look for `copy = rows` instead of `copy = list(rows)`.

## 12. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---------|-------|-----------|-----|
| The original ledger changes after an add. | The ledger was aliased and mutated. | Compare `id()` and lengths before and after. | Return a new list from `add_record`. |
| A report order changes between runs. | Set or dictionary insertion order was used as display order. | Run twice and diff the output. | Sort keys and account ids explicitly. |
| A category total differs from the sum of its rows. | A record was validated in one path but not another. | Recompute from the raw records and compare. | Validate once at the boundary and pass records through. |
| An invalid row is silently included. | Truthiness or a missing explicit check accepted it. | Test `None`, `0`, `""` and `True`. | Use explicit type and presence checks. |
| A receipt shows one decimal digit. | Cents were formatted without `:02d`. | Print the raw cents and the formatted line. | Use `divmod()` and a two-digit format specifier. |

## 13. Retrieval and explain-back

Answer without looking at the code:

1. Which data structure holds the ledger, and which one indexes it?
2. How do you prove that a copy is independent from the original list?
3. What makes a transaction invalid instead of merely empty?
4. Why is a set useful for account ids but unsuitable for a sorted display?
5. Which earlier lesson owns each part of the report pipeline?

Then trace one record aloud from raw tuple to validated record, stored row, category total and final receipt line. Name the function and the contract at each step.

## 14. Completion criteria

- [ ] I rebuilt the validated ledger slice from a blank file.
- [ ] My report is deterministic across runs.
- [ ] My copy-isolation test proves the original is unchanged.
- [ ] I tested normal, invalid, boundary, Unicode and regression cases.
- [ ] I explained mutation, aliasing and immutability with examples.
- [ ] I completed the failure experiment and restored an explicit copy.
- [ ] I committed the module, tests and report evidence.

## 15. Assessment evidence

Observable evidence for A-003:

- A working `finance_basics.py` with validation, formatting, ledger, totals and account set.
- A test log covering the normal, invalid, boundary, Unicode and aliasing cases.
- A deterministic report output and a short explanation of the data contract.

**Pass rule:** all tests pass, the report is deterministic, invalid records are rejected, and the learner can explain why editing a copy does not change the original. A report that only works for the sample data does not meet the integration standard.

## 16. Project connection

This is the first coherent P-001 Python basics slice: a validated transaction list, category totals, unique accounts and a readable summary. The work contributes directly to **P-001:M-02 — Validated, tested, packaged Python module**. The next module packaging step can treat these functions and tests as the input, rather than rewriting the logic.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
| [Python data structures tutorial](https://docs.python.org/3/tutorial/datastructures.html) | Python 3.13.7, checked 2026-12-16 | Lists, tuples, dictionaries, sets and comprehensions. |
| [Python text sequence types](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str) | Python 3.13.7, checked 2026-12-16 | Unicode text and f-string formatting boundaries. |
| [Python glossary: hashable](https://docs.python.org/3/glossary.html#term-hashable) | Python 3.13.7, checked 2026-12-16 | Dictionary keys and set membership requirements. |
| [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html) | Python 3.13.7, checked 2026-12-16 | Raising and handling `TypeError`, `ValueError` and `KeyError`. |

Examples and tests were executed with Python 3.13.7. Report order is deterministic because the code sorts explicitly.

## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02.
- **Project application:** Produces the first coherent P-001 Python basics slice: validated transactions, category totals and a readable summary.
- **Transfer from:** Prior build: DAY-021, DAY-022, DAY-023, DAY-024.
- **Transfer to:** P-001:M-02 - Validated, tested, packaged Python module.
- **Recall prompts:** Which data structure holds the ledger, and which one indexes it? How do you prove that a copy is independent from the original list? What makes a transaction invalid instead of merely empty?
- **Integration checkpoint:** Commit finance_basics.py with passing tests; P-001:M-02 packages this module and DAY-026 decomposes it into functions with clearer arguments.
- **Failure experiment:** Copy the transaction list with copy = rows, append an invalid row and observe the original report change; replace the alias with an explicit list copy and rerun every test.

The packaged module and the DAY-026 decomposition both depend on the contracts you just verified. Keep the tests; they are the regression safety net for that refactor.

## 19. Git checkpoint

```bash
git add book/stage-a-foundations/m03-python-engineering/day-025 labs/lab-025
git commit -m "learn: complete DAY-025 Python basics integration review"
```

Include the report output, test results and the copy-isolation note. The complete implementation is in `solution/finance_basics.py`; the learner-facing starter remains incomplete on purpose.
