---
day_id: DAY-030
title: "Iterators and generators"
stage: A
module: 3
mandatory_disciplines: []
prerequisites: [DAY-023, DAY-029]
lesson_type: practice
related_projects: [P-001:M-02]
practical_exercises: [LAB-030]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Prepares P-001 to process larger transaction imports without keeping every intermediate collection in memory."
transfer_from: "Prior build: DAY-023 and DAY-029"
transfer_to: "DAY-031 - Review and integration - Python structure"
recall_prompts:
  - "What does next() return when an iterator is exhausted?"
  - "When does a generator function execute its body?"
  - "Why can a one-pass iterator not be restarted?"
integration_checkpoint: "Commit the streaming helpers and tests; DAY-031 integrates functions, modules, errors, files and iteration into the Python structure review."
failure_experiment: "Replace yield with a list-building implementation and observe the eager allocation; then make take consume one extra item, observe the extra source read and restore the stopping boundary."
---

# DAY-030 — Iterators and generators

## 1. Context — the problem

The finance importer currently reads all rows into a list before it filters or totals them. That is simple for a tiny practice file, but a large statement can use much more memory than necessary. If a report only needs to inspect each record once, the program should be able to process a row, produce a result and move on without retaining the entire input.

Python's iterator protocol provides this behaviour. A generator function uses `yield` to produce values gradually. You will build a stream of valid transactions, calculate category totals as rows arrive and write a helper that consumes only the first requested number of values. This introduces the foundation for efficient file pipelines and later data engineering.

## 2. Measurable learning outcomes

- Explain the iterable and iterator protocols and recognize iterator exhaustion
- Write a generator that yields valid transaction rows without building a second list
- Use lazy iteration to calculate running totals and limit how much input is consumed

## 3. Prerequisites

- **DAY-023** — complete the referenced earlier lesson before starting this work.
- **DAY-029** — complete the referenced earlier lesson before starting this work.
- Python 3.13, a terminal and the repository's working environment.
- You do not need a web framework, database or advanced object-oriented Python for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|---|---|---|
| `iterable` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `iterator` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `generator` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `lazy evaluation` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `yield` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `StopIteration` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |
| `generator expression` | The named idea used in today's work. | A Python language or runtime concept that affects how this code is defined, called or executed. |

## 5. First-principles explanation

An iterable is an object that can provide an iterator. A list is iterable because `iter(list_value)` returns an iterator over its items. An iterator remembers its current position and implements `__next__`. Each call to `next(iterator)` returns the next item; when there are no more items, it raises `StopIteration`. A for loop handles this protocol automatically.

A generator function is a convenient way to create an iterator. Calling a function that contains `yield` does not run its body to completion; it returns a generator object. Each `next` call resumes execution until the next `yield`, then pauses while preserving local variables and the current position. When the function returns, iteration ends. A generator is usually one-pass: after it is exhausted, calling `next` again raises `StopIteration`.

Lazy evaluation means producing values only when a consumer asks for them. A list comprehension builds all results immediately. A generator expression or generator function can produce one result at a time. This can reduce peak memory use when processing a large input, although it does not automatically make every algorithm faster. If the consumer stores every yielded value in a list, the total memory use will grow again.

Use `yield from` to delegate iteration to another iterable. A generator can also keep small state, such as a dictionary of category totals, and yield an updated summary after each record. The input may itself be a one-pass iterator, so do not assume you can loop over it twice. If a second pass is required, decide deliberately whether to materialize the values or reopen the source.

Laziness changes when errors occur: a generator's body runs as it is consumed, not necessarily when it is created. Tests should therefore call `next` or convert the generator to a list when they need to observe its behaviour. A helper such as `take` should stop consuming the source as soon as it has enough values.

## 6. Visual model

```mermaid
flowchart TD
    A["One-pass source iterator"] --> B["Request next row"]
    B --> C{"Valid transaction?"}
    C -->|No| D["Skip row and request next"]
    C -->|Yes| E["Yield row to consumer"]
    E --> F["Update small running state"]
    F --> G["Yield current category total"]
    D --> B
    G --> B
    B --> H["StopIteration when source ends"]
```

The arrows describe the order of work and the boundary between caller and implementation. The diagram is a map, not a replacement for reading the code and tracing one concrete input.

## 7. Small example

```python
def squares(limit):
    for number in range(limit):
        yield number * number

stream = squares(4)
print(next(stream))
print(list(stream))
```

Expected output:

```text
0
[1, 4, 9]
```

The first call consumes one value. Converting the remaining generator to a list consumes only the values that are left.

## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the problem, vocabulary and explanation; run the small example. | Annotated notes and one prediction before execution. |
| 90 min | Complete the guided implementation in the starter folder. | Working functions and a trace of one normal input. |
| 60 min | Add tests for invalid and boundary inputs. | Passing tests plus one deliberately failing test. |
| 60 min | Complete the independent challenge without copying the solution. | Separate challenge implementation and acceptance checklist. |
| 45 min | Review mistakes, retrieval prompts and project transfer. | Short explain-back and Git commit. |

## 9. Guided implementation

1. Write `valid_rows(rows)` as a generator that yields only valid three-item transaction tuples.
2. Pass an iterator rather than a list to prove the function does not need indexing or repeated passes.
3. Write `running_category_totals(rows)`. Keep a dictionary of totals and yield the updated category total after each valid row.
4. Write `take(items, limit)` and stop as soon as the requested count is reached.
5. Use `next` to inspect one value, then consume the rest. Observe that the first value is not repeated.
6. Compare a list comprehension with a generator expression using the same input and explain when each is appropriate.

Use the solution folder only after you have attempted each step. First write the expected input and output in plain language. Run one small example, then add tests before extending the implementation. Do not copy the solution into the starter folder.

## 10. Independent challenge

Create `iter_csv_transactions(path)` that opens the file with a context manager and yields parsed records one at a time. Ensure the file remains open only while the generator is being consumed and is closed if the generator is explicitly closed. Add a consumer that stops after the first 10 valid rows. Explain the resource-lifetime consequence of abandoning a generator early.

Your challenge is independent work. Record the assumptions you made, the test cases you chose and one design alternative you rejected. The reference solution is evidence of one acceptable approach, not the only possible implementation.

**Acceptance criteria**
- The new function or module passes the documented tests for normal, invalid and boundary inputs.
- The independent implementation preserves the public interface and does not mutate caller-owned data unexpectedly.

## 11. Testing and debugging

Test normal streams, invalid rows, boundary inputs, empty and one-pass iterators, generator exhaustion, running totals and zero limits. Reproduce a lazy-consumption failure using a source that records each requested item. State a hypothesis about the first unexpected next() call, then debug the consumer and assert the exact number of source items consumed.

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

Submit the valid-row generator, running totals generator and bounded consumer, with tests proving lazy consumption and correct exhaustion. Include a short comparison of list and generator memory behaviour and identify when a generator must be closed or fully consumed to release its resources.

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
- Project application: Prepares P-001 to process larger transaction imports without keeping every intermediate collection in memory.
- Transfer from: Prior build: DAY-023 and DAY-029
- Transfer to: DAY-031 - Review and integration - Python structure
- Recall prompts: What does next() return when an iterator is exhausted? | When does a generator function execute its body? | Why can a one-pass iterator not be restarted?
- Integration checkpoint: Commit the streaming helpers and tests; DAY-031 integrates functions, modules, errors, files and iteration into the Python structure review.
- Failure experiment: Replace yield with a list-building implementation and observe the eager allocation; then make take consume one extra item, observe the extra source read and restore the stopping boundary.

## 19. Git checkpoint

Commit the lesson code, tests and evidence with a message such as:

```bash
git add book/stage-a-foundations/m03-python-engineering/day-030
git commit -m "feat: complete DAY-030 iterators and generators"
```

Review `git diff --cached` before committing. Do not include virtual environments, generated caches, credentials or unrelated files.
