---
day_id: DAY-024
title: "Dictionaries and sets"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: []
lesson_type: practice
related_projects: [P-001:M-02]
practical_exercises: [LAB-024]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Lets P-001 group spending by category and find account-level summaries without repeated full scans."
transfer_from: "Prior build: DAY-023"
transfer_to: "DAY-045 - Sets and uniqueness"
recall_prompts:
  - "When is a dictionary a better choice than a list of rows?"
  - "What does a set guarantee that a list does not?"
  - "Why must a dictionary key be hashable?"
integration_checkpoint: "Commit indexes.py and the structure-selection note; DAY-025 combines lists, dictionaries and sets in one report."
failure_experiment: "Use a list as a dictionary key and observe TypeError; replace it with a tuple and explain why hashable keys matter without depending on implementation details."
---

# DAY-024 — Dictionaries and sets

## 1. Context — the problem

A list of transactions answers “what happened, in order?” It does not answer “how much did food cost?” or “which accounts appear in this file?” efficiently. Those questions need lookup by key and uniqueness by identity. A category total should not require scanning the entire ledger once for every category, and a duplicate account id should not appear five times in a summary.

This lesson introduces two structures that solve those problems: the dictionary for keyed lookup and the set for membership and uniqueness. You will index transactions by category, total them, collect account ids, and choose the right structure for a membership question. The habit is more important than memorizing methods: choose the structure that matches the question.

The work contributes to P-001:M-02. Later lessons will package this module, but the indexing design here is already a real part of the finance application.

## 2. Measurable learning outcomes

- Index transactions by category and account id with dictionaries.
- Look up a missing key safely and explain the difference between `get()` and square brackets.
- Deduplicate account identifiers with a set and test membership.

## 3. Prerequisites

- **DAY-023 — Lists, tuples and comprehensions.** You should be able to build a list of tuples, slice it and filter it without mutating the caller's list.
- **DAY-021 — Python data types and truthiness.** You should be able to validate integer-cent amounts.
- Python 3.13 and the ability to run tests.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|------|------------------------|---------------------------|
| Dictionary | A lookup table from keys to values. | A mutable mapping of hashable keys to values, preserving insertion order. |
| Key | The label used for lookup. | A hashable object whose equality determines the mapping slot. |
| Value | The object stored for a dictionary key. | The object stored for a key in a mapping. |
| `get()` | A forgiving dictionary lookup. | A mapping method returning a default when the key is absent. |
| Set | A collection of unique items. | A mutable, unordered collection of hashable elements with membership tests. |
| Hashable | Safe to use as a dictionary key or set element. | An object with a stable hash and equality behavior for its lifetime. |
| Membership | Whether an item is present. | The `in` operation, average O(1) for a hash-based set or dictionary. |
| Tuple key | A key made from several fields. | A hashable composite key such as `(account_id, category)`. |

## 5. First-principles explanation

A dictionary stores values under keys. The key is hashed to find a bucket, and equality decides whether two keys are the same. That is why lookup is usually described as average constant time: the structure does not scan every row in the way a list search does. The guarantee depends on good hashing and on keys that do not change while they are in the dictionary.

Square brackets are strict: `totals["Food"]` raises `KeyError` when the category is absent. `get()` is forgiving: `totals.get("Food", 0)` returns zero. Neither behavior is universally better. A required category should raise a clear domain-specific error; an optional report line may reasonably default to zero. The important skill is choosing deliberately and testing the missing-key case.

A set answers membership and uniqueness. `account_ids = {account for _, _, account in transactions}` creates one element per distinct account. A set does not preserve a meaningful order, so sort it before displaying it if order matters to a reader. Membership with `in` is average O(1), while `in` on a list scans until it finds a match. For a one-off check on three items, that difference is irrelevant. For repeated checks across thousands of rows, it matters.

Hashability is the contract that makes both structures work. Integers, strings, tuples of hashable values, `None` and booleans are hashable. Lists, dictionaries and sets are not hashable because they can change. A tuple containing a list is not hashable either. Do not depend on the exact hash value or bucket order; depend on the documented rule that equal hashable keys address the same entry.

Dictionaries preserve insertion order in modern Python. That is useful for stable reports, but it is not the same as sorting. If the report must be alphabetical, sort the keys explicitly.

## 6. Visual model

```
transactions
  ("Food",   450, "A1")
  ("Rent", 95000, "A2")
  ("Food",   300, "A1")
  ("Travel", 1200, "A3")
        |
        v
index_by_category            category_totals
  "Food"   -> [450, 300]       "Food"   -> 750
  "Rent"   -> [95000]          "Rent"   -> 95000
  "Travel" -> [1200]           "Travel" -> 1200

account_ids = {"A1", "A2", "A3"}   uniqueness, not order
```

The dictionary groups values under keys. The set keeps one copy of each account id.

## 7. Small example

Create `starter/index_demo.py` and run it.

```python
transactions = [
    ("Food", 450, "A1"),
    ("Rent", 95000, "A2"),
    ("Food", 300, "A1"),
    ("Travel", 1200, "A3"),
]

by_category = {}
for category, amount, _ in transactions:
    by_category.setdefault(category, []).append(amount)
print(by_category)

totals = {category: sum(amounts) for category, amounts in by_category.items()}
print(totals)
print(sorted({account for _, _, account in transactions}))
print(totals.get("Travel", 0))
```

Expected output:

```text
{'Food': [450, 300], 'Rent': [95000], 'Travel': [1200]}
{'Food': 750, 'Rent': 95000, 'Travel': 1200}
['A1', 'A2', 'A3']
0
```

The last line shows a safe lookup for a category that is not present. It does not create a new key in `totals`.

## 8. Five-hour learning plan

| Time | Activity | What you produce |
|------|----------|------------------|
| 45 minutes | Read the explanation and vocabulary; run the small example. | A dictionary-versus-list decision table. |
| 90 minutes | Guided implementation of `index_by_category`, `category_totals`, `account_ids` and `require_category`. | A working `indexes.py`. |
| 75 minutes | Independent challenge: tuple keys and a membership choice. | A tested function and a short structure note. |
| 45 minutes | Testing and debugging: empty, missing, duplicate and unhashable cases. | A test log with observed results. |
| 30 minutes | Notes and active recall without looking at the code. | Answers to the recall prompts. |
| 15 minutes | Git checkpoint. | A reviewable commit. |

## 9. Guided implementation

1. Use the record shape `(category, amount_cents, account_id)`. Write a validator for non-empty category text, a non-negative integer amount that is not a boolean, and non-empty account text.
2. Implement `index_by_category(transactions)` returning a dictionary from category to a list of amounts. Use `setdefault()` or an explicit membership check; explain which you chose.
3. Implement `category_totals(transactions)` returning a dictionary from category to the summed amount. Do not call `sum()` on the whole ledger once per category if you can accumulate in one pass.
4. Implement `account_ids(transactions)` returning a set of account ids. Sort a copy only when you need to display it.
5. Implement `require_category(totals, category)`. Raise `KeyError` with a clear message when absent. Compare it with `safe_category(totals, category)` that returns zero through `get()`.
6. Implement `tuple_key_totals(transactions)` keyed by `(account_id, category)`. Explain why a tuple works as a key and a list does not.
7. Run the demonstration and tests.

```bash
python book/stage-a-foundations/m03-python-engineering/day-024/starter/index_demo.py
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-024/tests -v
```

The tests import the completed module from `solution/`.

## 10. Independent challenge

Add `has_account(transactions, account_id)` and decide whether a set or a list is the better structure for repeated checks. Then add `category_report(totals)` that returns a list of `(category, total)` pairs sorted by category, and explain why the dictionary's insertion order alone is not enough.

**Acceptance criteria**

- An empty ledger returns an empty dictionary, an empty set and no exception.
- Duplicate account ids appear once in `account_ids`.
- A missing required category raises `KeyError`; a safe lookup returns zero.
- A tuple key distinguishes two accounts with the same category.
- A list used as a dictionary key raises `TypeError`, with an explanation of why.
- The sorted report is deterministic across runs.

Attempt the task before opening the solution.

## 11. Testing and debugging

| Case type | Input | Expected result |
|-----------|-------|-----------------|
| Normal | several categories | totals grouped per category |
| Normal | duplicate account ids | one set element per account |
| Invalid | missing required category | `KeyError` |
| Invalid | list used as a key | `TypeError` |
| Boundary | empty ledger | empty dictionary and set |
| Boundary | one category, one row | one entry and correct total |
| Composite | same category, two accounts | distinct tuple keys |

Debugging routine:

1. Reproduce with the smallest transaction list.
2. Print the keys and the record that produced the failure.
3. Check whether the key is hashable and whether equality is what you expect.
4. State a hypothesis about a missing key, a duplicate or a wrong key shape.
5. Change one lookup or accumulation step.
6. Re-run normal, invalid, boundary and duplicate cases.
7. Add a regression test for the exact input.

If `KeyError` appears, decide whether the category was required or optional before adding a default. If `TypeError: unhashable type` appears, inspect the key expression; a list or dictionary is not a valid key.

## 12. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---------|-------|-----------|-----|
| `KeyError` stops a report. | Square brackets were used for an optional category. | Print the missing key and the lookup line. | Use `get()` with a documented default, or raise a domain error deliberately. |
| A default lookup creates an unexpected entry. | The learner confused `get()` with `setdefault()`. | Compare the dictionary before and after the lookup. | Use `get()` for read-only lookup; use `setdefault()` only when insertion is intended. |
| Duplicate account ids remain. | A list was used for collection. | Check `len(list)` against `len(set)`. | Build a set from the account field. |
| `TypeError: unhashable type: 'list'`. | A list was used as a key. | Print `type(key)` and the key expression. | Convert the key to a tuple of hashable fields. |
| A set display changes order. | Sets are not ordered. | Run the same output twice. | Sort before display; do not rely on set order. |

## 13. Retrieval and explain-back

Answer without looking at the code:

1. When is a dictionary a better choice than a list of rows?
2. What does a set guarantee that a list does not?
3. Why must a dictionary key be hashable?
4. What is the difference between `totals[key]` and `totals.get(key, 0)`?
5. Why does a tuple work as a composite key while a list does not?

Then explain to a partner why a category index is a better fit than a list scan for a monthly report, and name one case where a list would still be appropriate.

## 14. Completion criteria

- [ ] I can index transactions by category with a dictionary.
- [ ] I can compute category totals in one pass.
- [ ] I can deduplicate account ids with a set.
- [ ] I can explain required versus safe lookup.
- [ ] I tested empty, missing, duplicate and unhashable cases.
- [ ] I completed the failure experiment and restored a tuple key.
- [ ] I committed the module and the structure note.

## 15. Assessment evidence

Observable evidence for A-003:

- A category index and a category-total table for the sample ledger.
- A deduplicated account set and a membership test.
- Tests for an empty ledger, a missing category, duplicate account ids and a tuple key.

**Pass rule:** the index and totals are correct, the missing-key behavior is intentional, duplicate accounts are removed, and the learner can explain why the chosen key is hashable. A report that only works when every key is present does not pass the missing-key requirement.

## 16. Project connection

P-001 needs to answer category and account questions without scanning the ledger repeatedly. This lesson turns the ordered rows from DAY-023 into keyed indexes and a uniqueness set. The work contributes to **P-001:M-02 — Validated, tested, packaged Python module**, and DAY-025 combines the structures into one coherent report.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
| [Python tutorial: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) | Python 3.13.7, checked 2026-12-16 | Keyed lookup, insertion order and `get()`. |
| [Python tutorial: sets](https://docs.python.org/3/tutorial/datastructures.html#sets) | Python 3.13.7, checked 2026-12-16 | Unique elements and membership tests. |
| [Python glossary: hashable](https://docs.python.org/3/glossary.html#term-hashable) | Python 3.13.7, checked 2026-12-16 | Hashability requirements for keys and set elements. |
| [Mapping types: dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict) | Python 3.13.7, checked 2026-12-16 | `get()`, `setdefault()` and mapping operations. |

Examples were executed with Python 3.13.7. The average O(1) lookup claim is a general hash-table property, not a guarantee about every possible collision.

## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02.
- **Project application:** Lets P-001 group spending by category and find account-level summaries without repeated full scans.
- **Transfer from:** Prior build: DAY-023.
- **Transfer to:** DAY-045 - Sets and uniqueness.
- **Recall prompts:** When is a dictionary a better choice than a list of rows? What does a set guarantee that a list does not? Why must a dictionary key be hashable?
- **Integration checkpoint:** Commit indexes.py and the structure-selection note; DAY-025 combines lists, dictionaries and sets in one report.
- **Failure experiment:** Use a list as a dictionary key and observe TypeError; replace it with a tuple and explain why hashable keys matter without depending on implementation details.

DAY-045 revisits sets and uniqueness in more depth. This lesson already gives the next build the index and membership vocabulary it needs.

## 19. Git checkpoint

```bash
git add book/stage-a-foundations/m03-python-engineering/day-024 labs/lab-024
git commit -m "learn: complete DAY-024 dictionaries and sets"
```

Include the category index, totals, account set, missing-key tests and the structure-selection note. The complete implementation is in `solution/indexes.py`.
