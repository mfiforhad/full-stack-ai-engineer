# Full-Stack AI Engineer — 330-Day Curriculum Index

> **Status:** authoritative planning index. It defines every study day's purpose,
> prerequisites, practical work, assessment evidence and project connection so that
> future agents can generate lessons without guessing. This is **not** the generated
> lesson content; lesson and project bodies remain pending by design.

Machine-readable companions: `reference/DAY-MAP.csv`, `reference/MODULE-ALLOCATION.csv`,
`reference/SOURCE-AUDIT.md`, `reference/topic-traceability.csv`,
`reference/project-traceability.csv` and `reference/requirement-traceability.csv`.

## Non-negotiable counts

| Requirement | Value |
|---|---:|
| Core study days | 300 |
| Mandatory extension days | 30 |
| Total study days | 330 |
| Focused hours | 1,650 |
| Portfolio projects | 12 |
| Mandatory disciplines | 25 |
| Focused hours per day (baseline) | 5 |

The 30-Day Mandatory Extension is mandatory: A=6, B=10, C=10, D=4.

## Five-hour daily model

| Segment | Minutes | Focus |
|---|---:|---|
| Problem and concept learning | 45 | Why the concept exists and what problem it solves |
| Guided implementation | 90 | Build a small working example |
| Independent challenge | 75 | Apply without copying |
| Testing and debugging | 45 | Edge cases, failures, fixes |
| Notes and active recall | 30 | Explain from memory |
| Git checkpoint | 15 | Commit and record the next step |
| **Total** | **300** | |

Every sixth study day is a review/integration day; module-end days are gate
assessments. Gate and review days keep the same five-hour envelope but replace new
content with consolidation, seeded-defect repair, rubric assessment and explanation.

## Module allocation

| Module | Name | Pathway | Days | Day range |
|---|---|---|---:|---|
| M01 | Computer and engineering foundations | core | 8 | DAY-001–DAY-008 |
| M02 | Programming logic and mathematics | core | 12 | DAY-009–DAY-020 |
| M03 | Python engineering | core | 21 | DAY-021–DAY-041 |
| M04 | Data structures and algorithms | core | 12 | DAY-042–DAY-053 |
| M05 | Internet, networking and developer tools | core | 8 | DAY-054–DAY-061 |
| M06 | HTML, CSS and UI foundations | core | 12 | DAY-062–DAY-073 |
| M07 | JavaScript and TypeScript | core | 18 | DAY-074–DAY-091 |
| M08 | React, Next.js and frontend engineering | core | 22 | DAY-092–DAY-113 |
| M09 | SQL and relational database design | core | 17 | DAY-114–DAY-130 |
| M10 | PostgreSQL, SQLAlchemy and FastAPI | core | 22 | DAY-131–DAY-152 |
| M11 | Software architecture and professional API engineering | core | 14 | DAY-153–DAY-166 |
| M12 | Testing, security and quality engineering | core | 14 | DAY-167–DAY-180 |
| M13 | Advanced database and performance engineering | core | 16 | DAY-181–DAY-196 |
| M14 | Async, messaging and distributed systems | core | 16 | DAY-197–DAY-212 |
| M15 | Cloud, DevOps and infrastructure engineering | core | 16 | DAY-213–DAY-228 |
| M16 | LLM and generative AI engineering | core | 16 | DAY-229–DAY-244 |
| M17 | RAG, agents and advanced AI systems | core | 20 | DAY-245–DAY-264 |
| M18 | Production AI engineering and evaluations | core | 12 | DAY-265–DAY-276 |
| M19 | Advanced system design and enterprise architecture | core | 12 | DAY-277–DAY-288 |
| M20 | Capstone and professional engineering assessment | core | 12 | DAY-289–DAY-300 |
| EXT-A | Product and business engineering | extension (A) | 6 | DAY-301–DAY-306 |
| EXT-B | Data engineering for AI | extension (B) | 10 | DAY-307–DAY-316 |
| EXT-C | Machine-learning foundations | extension (C) | 10 | DAY-317–DAY-326 |
| EXT-D | AI governance and model operations | extension (D) | 4 | DAY-327–DAY-330 |
| **Total** | | | **330** | DAY-001–DAY-330 |

Core module total = 300; extension total = 30; grand total = 330. This resolves the
C-001 arithmetic defect by adding one consolidation/gate day each to Module 3 (21)
and Module 9 (17); no other module changed and no topic was removed. See
`reference/SOURCE-DECISIONS.md`.

## Day index

### M01 — Computer and engineering foundations (core)

#### DAY-001 — How a computer runs a program

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Build a correct mental model of CPU, memory, storage and processes.
- **Specific learning outcomes:** Explain CPU in plain language and state where it is used; Apply RAM to a small, correct implementation; Complete the guided build: LAB-001: trace how a small Python script becomes a running process and record CPU and memory observations.; Diagnose failures in the testing task: Reproduce a missing-file failure and identify the error in the terminal output.
- **Prerequisites:** none
- **Mandatory disciplines:** D-012
- **Concepts introduced:** CPU, RAM, storage, process, operating system
- **Concepts revisited:** none
- **Practical implementation:** LAB-001: trace how a small Python script becomes a running process and record CPU and memory observations.
- **Independent challenge:** Explain what happens when the program opens a file that does not exist and predict the failing layer.
- **Testing/debugging:** Reproduce a missing-file failure and identify the error in the terminal output.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-002 — Files, paths and permissions

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Navigate and manipulate files safely, including permissions and hidden files.
- **Specific learning outcomes:** Explain absolute path in plain language and state where it is used; Apply relative path to a small, correct implementation; Complete the guided build: LAB-002: create, move, inspect and delete files in a sandbox directory.; Diagnose failures in the testing task: Verify behaviour on read-only, missing and hidden paths.
- **Prerequisites:** DAY-001
- **Mandatory disciplines:** D-012
- **Concepts introduced:** absolute path, relative path, file permission, hidden file
- **Concepts revisited:** CPU, RAM, storage
- **Practical implementation:** LAB-002: create, move, inspect and delete files in a sandbox directory.
- **Independent challenge:** Diagnose a permission-denied error and state the least-privilege fix.
- **Testing/debugging:** Verify behaviour on read-only, missing and hidden paths.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-003 — Terminal and shell fundamentals

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Use a shell to inspect and chain commands with predictable exit behaviour.
- **Specific learning outcomes:** Explain shell in plain language and state where it is used; Apply command to a small, correct implementation; Complete the guided build: LAB-003: list, search and chain commands to inspect a project directory.; Diagnose failures in the testing task: Use exit codes to detect a failed command in a script.
- **Prerequisites:** DAY-002
- **Mandatory disciplines:** D-012
- **Concepts introduced:** shell, command, argument, exit code, pipe
- **Concepts revisited:** CPU, RAM, storage
- **Practical implementation:** LAB-003: list, search and chain commands to inspect a project directory.
- **Independent challenge:** Write a one-line pipeline that finds the largest file and explain each stage.
- **Testing/debugging:** Use exit codes to detect a failed command in a script.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-004 — Editors, environments and reproducible setup

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Create an isolated, reproducible development environment.
- **Specific learning outcomes:** Explain editor in plain language and state where it is used; Apply virtual environment to a small, correct implementation; Complete the guided build: LAB-004: create an isolated Python environment and pin one dependency.; Diagnose failures in the testing task: Break the environment deliberately and restore it from the lock file.
- **Prerequisites:** DAY-003
- **Mandatory disciplines:** D-012
- **Concepts introduced:** editor, virtual environment, dependency, lockfile
- **Concepts revisited:** CPU, RAM, storage
- **Practical implementation:** LAB-004: create an isolated Python environment and pin one dependency.
- **Independent challenge:** Recreate the environment from the lock or requirements file on a clean path.
- **Testing/debugging:** Break the environment deliberately and restore it from the lock file.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-005 — Git as a safety net

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Use version control to make change safe and reversible.
- **Specific learning outcomes:** Explain repository in plain language and state where it is used; Apply commit to a small, correct implementation; Complete the guided build: LAB-005: initialise a repository, commit work and inspect history.; Diagnose failures in the testing task: Recover an accidentally deleted file from history.
- **Prerequisites:** DAY-004
- **Mandatory disciplines:** D-012
- **Concepts introduced:** repository, commit, branch, merge, diff
- **Concepts revisited:** CPU, RAM, storage
- **Practical implementation:** LAB-005: initialise a repository, commit work and inspect history.
- **Independent challenge:** Create a branch, make a change and merge it without losing work.
- **Testing/debugging:** Recover an accidentally deleted file from history.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-006 — Review and integration - Computer and engineering foundations

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-005
- **Mandatory disciplines:** D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** CPU, RAM, storage, process, operating system, absolute path, relative path, file permission, hidden file, shell, command, argument, exit code, pipe, editor, virtual environment, dependency, lockfile, repository, commit, branch, merge, diff
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-007 — Debugging routines and safe secret handling

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Apply a repeatable debugging routine and keep secrets out of history.
- **Specific learning outcomes:** Explain debugger in plain language and state where it is used; Apply stack trace to a small, correct implementation; Complete the guided build: LAB-006: step through a failing script with a debugger and add a secret guard.; Diagnose failures in the testing task: Add a check that rejects a committed .env file and verify it blocks the commit.
- **Prerequisites:** DAY-006
- **Mandatory disciplines:** D-012
- **Concepts introduced:** debugger, stack trace, breakpoint, secret handling
- **Concepts revisited:** CPU, RAM, storage
- **Practical implementation:** LAB-006: step through a failing script with a debugger and add a secret guard.
- **Independent challenge:** Diagnose a seeded bug with the routine and prevent committing a fake secret.
- **Testing/debugging:** Add a check that rejects a committed .env file and verify it blocks the commit.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-008 — Module gate - Computer and engineering foundations

- **Pathway:** core
- **Module:** M01 — Computer and engineering foundations
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-007
- **Mandatory disciplines:** D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** CPU, RAM, storage, process, operating system, absolute path, relative path, file permission, hidden file, shell, command, argument, exit code, pipe, editor, virtual environment, dependency, lockfile, repository, commit, branch, merge, diff, debugger, stack trace, breakpoint, secret handling
- **Practical implementation:** Complete the M01 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-001
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M02 — Programming logic and mathematics (core)

#### DAY-009 — Variables, types and expressions

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Use variables and expressions safely across common data types.
- **Specific learning outcomes:** Explain variable in plain language and state where it is used; Apply type to a small, correct implementation; Complete the guided build: LAB-007: compute and print results for a small pricing problem.; Diagnose failures in the testing task: Test boundary and invalid-type inputs.
- **Prerequisites:** DAY-008
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** variable, type, expression, assignment
- **Concepts revisited:** none
- **Practical implementation:** LAB-007: compute and print results for a small pricing problem.
- **Independent challenge:** Fix type-mixing bugs and explain each correction.
- **Testing/debugging:** Test boundary and invalid-type inputs.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-010 — Conditions and loops

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Express decisions and repetition with clear termination conditions.
- **Specific learning outcomes:** Explain boolean in plain language and state where it is used; Apply conditional to a small, correct implementation; Complete the guided build: LAB-008: filter and total a list of transactions.; Diagnose failures in the testing task: Test off-by-one, empty-list and single-item cases.
- **Prerequisites:** DAY-009
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** boolean, conditional, loop, accumulator
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-008: filter and total a list of transactions.
- **Independent challenge:** Handle empty and invalid input without crashing.
- **Testing/debugging:** Test off-by-one, empty-list and single-item cases.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-011 — Functions and decomposition

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Break a problem into small, testable functions.
- **Specific learning outcomes:** Explain function in plain language and state where it is used; Apply parameter to a small, correct implementation; Complete the guided build: LAB-009: refactor a script into small functions with clear contracts.; Diagnose failures in the testing task: Unit-test each function including invalid input.
- **Prerequisites:** DAY-010
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** function, parameter, return value, pure function
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-009: refactor a script into small functions with clear contracts.
- **Independent challenge:** Add a new rule without breaking existing behaviour.
- **Testing/debugging:** Unit-test each function including invalid input.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-012 — Review and integration - Programming logic and mathematics

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-011
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** variable, type, expression, assignment, boolean, conditional, loop, accumulator, function, parameter, return value, pure function
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-013 — Logical reasoning and invariants

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** State and check invariants that must hold during a computation.
- **Specific learning outcomes:** Explain invariant in plain language and state where it is used; Apply precondition to a small, correct implementation; Complete the guided build: LAB-010: state and test invariants for a running total.; Diagnose failures in the testing task: Write assertions that catch invariant violations.
- **Prerequisites:** DAY-012
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** invariant, precondition, postcondition, edge case
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-010: state and test invariants for a running total.
- **Independent challenge:** Find an input that violates a stated invariant.
- **Testing/debugging:** Write assertions that catch invariant violations.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-014 — Collections, iteration and aggregation

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Group and summarise data with collections and aggregation.
- **Specific learning outcomes:** Explain list in plain language and state where it is used; Apply dictionary to a small, correct implementation; Complete the guided build: LAB-011: group transactions by category and sum them.; Diagnose failures in the testing task: Test aggregation on empty, mixed and duplicate data.
- **Prerequisites:** DAY-013
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** list, dictionary, aggregation
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-011: group transactions by category and sum them.
- **Independent challenge:** Handle duplicate and missing categories.
- **Testing/debugging:** Test aggregation on empty, mixed and duplicate data.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-015 — Algorithms and step-by-step reasoning

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Describe and trace an algorithm before coding it.
- **Specific learning outcomes:** Explain algorithm in plain language and state where it is used; Apply pseudocode to a small, correct implementation; Complete the guided build: LAB-012: trace a sorting routine on paper and in code.; Diagnose failures in the testing task: Verify output on ordered, reversed and duplicate input.
- **Prerequisites:** DAY-014
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** algorithm, pseudocode, trace
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-012: trace a sorting routine on paper and in code.
- **Independent challenge:** Compare two approaches for the same task and justify a choice.
- **Testing/debugging:** Verify output on ordered, reversed and duplicate input.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-016 — Percentages, rates and rounding

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Compute percentages, rates and rounding with an explicit policy.
- **Specific learning outcomes:** Explain percentage in plain language and state where it is used; Apply rate to a small, correct implementation; Complete the guided build: LAB-013: compute tax and discounts with a written rounding rule.; Diagnose failures in the testing task: Test half-cent and repeated-rounding cases.
- **Prerequisites:** DAY-015
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** percentage, rate, rounding, binary floating point
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-013: compute tax and discounts with a written rounding rule.
- **Independent challenge:** Show where binary floating point produces a visibly wrong total.
- **Testing/debugging:** Test half-cent and repeated-rounding cases.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-017 — Decimal money and precision

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Represent money with decimal types and justify precision choices.
- **Specific learning outcomes:** Explain decimal in plain language and state where it is used; Apply currency to a small, correct implementation; Complete the guided build: LAB-014: redo the money calculation using Decimal and a currency scale.; Diagnose failures in the testing task: Compare float and Decimal results on the same inputs.
- **Prerequisites:** DAY-016
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** decimal, currency, bankers rounding
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-014: redo the money calculation using Decimal and a currency scale.
- **Independent challenge:** Explain when float is acceptable and when it is unsafe for money.
- **Testing/debugging:** Compare float and Decimal results on the same inputs.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-018 — Review and integration - Programming logic and mathematics

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-017
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** invariant, precondition, postcondition, edge case, list, dictionary, aggregation, algorithm, pseudocode, trace, percentage, rate, rounding, binary floating point, decimal, currency, bankers rounding
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-019 — Basic probability and statistics

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Summarise data and reason about uncertainty from first principles.
- **Specific learning outcomes:** Explain mean in plain language and state where it is used; Apply median to a small, correct implementation; Complete the guided build: LAB-015: summarise a synthetic dataset and explain each statistic.; Diagnose failures in the testing task: Check statistics against a hand-worked example.
- **Prerequisites:** DAY-018
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** mean, median, variance, sample, distribution
- **Concepts revisited:** variable, type, expression
- **Practical implementation:** LAB-015: summarise a synthetic dataset and explain each statistic.
- **Independent challenge:** Decide which average best describes skewed data and say why.
- **Testing/debugging:** Check statistics against a hand-worked example.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-020 — Module gate - Programming logic and mathematics

- **Pathway:** core
- **Module:** M02 — Programming logic and mathematics
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-019
- **Mandatory disciplines:** D-003, D-016
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** variable, type, expression, assignment, boolean, conditional, loop, accumulator, function, parameter, return value, pure function, invariant, precondition, postcondition, edge case, list, dictionary, aggregation, algorithm, pseudocode, trace, percentage, rate, rounding, binary floating point, decimal, currency, bankers rounding, mean, median, variance, sample, distribution
- **Practical implementation:** Complete the M02 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-002
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M03 — Python engineering (core)

#### DAY-021 — Python data types and truthiness

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Use Python types and truthiness correctly in validation code.
- **Specific learning outcomes:** Explain int in plain language and state where it is used; Apply float to a small, correct implementation; Complete the guided build: LAB-016: explore type conversions and falsy values in a small script.; Diagnose failures in the testing task: Test a validation guard against empty and falsy input.
- **Prerequisites:** DAY-020
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** int, float, str, bool, None, truthiness
- **Concepts revisited:** none
- **Practical implementation:** LAB-016: explore type conversions and falsy values in a small script.
- **Independent challenge:** Predict the output of mixed-type expressions, then verify.
- **Testing/debugging:** Test a validation guard against empty and falsy input.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-022 — Strings, Unicode and formatting

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Parse and format text safely including non-ASCII content.
- **Specific learning outcomes:** Explain string in plain language and state where it is used; Apply Unicode to a small, correct implementation; Complete the guided build: LAB-017: parse and format user-supplied text for display.; Diagnose failures in the testing task: Test empty, malformed and non-ASCII strings.
- **Prerequisites:** DAY-021
- **Mandatory disciplines:** D-002, D-012, D-005
- **Concepts introduced:** string, Unicode, encoding, f-string
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-017: parse and format user-supplied text for display.
- **Independent challenge:** Handle accented and right-to-left text without corrupting it.
- **Testing/debugging:** Test empty, malformed and non-ASCII strings.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-023 — Lists, tuples and comprehensions

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Transform sequences with clear, side-effect-free code.
- **Specific learning outcomes:** Explain list in plain language and state where it is used; Apply tuple to a small, correct implementation; Complete the guided build: LAB-018: transform a list of records into a summary.; Diagnose failures in the testing task: Test for unintended mutation.
- **Prerequisites:** DAY-022
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** list, tuple, slice, comprehension
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-018: transform a list of records into a summary.
- **Independent challenge:** Avoid mutating shared state while iterating.
- **Testing/debugging:** Test for unintended mutation.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-024 — Review and integration - Python engineering

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-023
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** int, float, str, bool, None, truthiness, string, Unicode, encoding, f-string, list, tuple, slice, comprehension
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-025 — Dictionaries and sets

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Index, deduplicate and look up records efficiently.
- **Specific learning outcomes:** Explain dict in plain language and state where it is used; Apply set to a small, correct implementation; Complete the guided build: LAB-019: index records by key and deduplicate identifiers.; Diagnose failures in the testing task: Test missing-key and duplicate handling.
- **Prerequisites:** DAY-024
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** dict, set, key, hashing
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-019: index records by key and deduplicate identifiers.
- **Independent challenge:** Detect duplicate keys and missing-key access.
- **Testing/debugging:** Test missing-key and duplicate handling.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-026 — Functions, arguments and scope

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Design function interfaces and avoid scope pitfalls.
- **Specific learning outcomes:** Explain positional argument in plain language and state where it is used; Apply keyword argument to a small, correct implementation; Complete the guided build: LAB-020: design a small API of functions for a business rule.; Diagnose failures in the testing task: Test default-argument mutability and closure capture.
- **Prerequisites:** DAY-025
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** positional argument, keyword argument, default argument, scope, closure
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-020: design a small API of functions for a business rule.
- **Independent challenge:** Fix a late-binding closure bug and explain the cause.
- **Testing/debugging:** Test default-argument mutability and closure capture.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-027 — Modules, packages and imports

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Structure code into importable modules with clear boundaries.
- **Specific learning outcomes:** Explain module in plain language and state where it is used; Apply package to a small, correct implementation; Complete the guided build: LAB-021: split a script into a package with a public interface.; Diagnose failures in the testing task: Test that imports are side-effect free.
- **Prerequisites:** DAY-026
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** module, package, import, namespace
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-021: split a script into a package with a public interface.
- **Independent challenge:** Resolve a circular import without hidden side effects.
- **Testing/debugging:** Test that imports are side-effect free.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-028 — Exceptions and error handling

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Handle failures precisely without swallowing errors.
- **Specific learning outcomes:** Explain exception in plain language and state where it is used; Apply try/except to a small, correct implementation; Complete the guided build: LAB-022: add precise error handling to a parser.; Diagnose failures in the testing task: Test raised and unraised paths and inspect messages.
- **Prerequisites:** DAY-027
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** exception, try/except, raise, custom exception
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-022: add precise error handling to a parser.
- **Independent challenge:** Replace an over-broad except clause with specific handling.
- **Testing/debugging:** Test raised and unraised paths and inspect messages.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-029 — Context managers and resources

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Release files and connections reliably under failure.
- **Specific learning outcomes:** Explain context manager in plain language and state where it is used; Apply with statement to a small, correct implementation; Complete the guided build: LAB-023: manage file and network resources with context managers.; Diagnose failures in the testing task: Test cleanup when an exception is raised inside the block.
- **Prerequisites:** DAY-028
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** context manager, with statement, resource leak
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-023: manage file and network resources with context managers.
- **Independent challenge:** Implement a custom context manager that cleans up on error.
- **Testing/debugging:** Test cleanup when an exception is raised inside the block.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-030 — Review and integration - Python engineering

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-029
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** dict, set, key, hashing, positional argument, keyword argument, default argument, scope, closure, module, package, import, namespace, exception, try/except, raise, custom exception, context manager, with statement, resource leak
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-031 — Iterators and generators

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Stream data lazily to control memory use.
- **Specific learning outcomes:** Explain iterator in plain language and state where it is used; Apply generator to a small, correct implementation; Complete the guided build: LAB-024: stream a large synthetic file line by line.; Diagnose failures in the testing task: Test generator exhaustion and partial consumption.
- **Prerequisites:** DAY-030
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** iterator, generator, lazy evaluation, yield
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-024: stream a large synthetic file line by line.
- **Independent challenge:** Compare memory use of a list versus a generator.
- **Testing/debugging:** Test generator exhaustion and partial consumption.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-032 — Decorators

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Wrap behaviour with decorators while preserving function contracts.
- **Specific learning outcomes:** Explain decorator in plain language and state where it is used; Apply higher-order function to a small, correct implementation; Complete the guided build: LAB-025: add timing and retry decorators to existing functions.; Diagnose failures in the testing task: Test decorator behaviour under exceptions and retries.
- **Prerequisites:** DAY-031
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** decorator, higher-order function, wrapper
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-025: add timing and retry decorators to existing functions.
- **Independent challenge:** Preserve function metadata and exception behaviour.
- **Testing/debugging:** Test decorator behaviour under exceptions and retries.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-033 — Dataclasses and typed models

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Model records as validated, typed structures.
- **Specific learning outcomes:** Explain dataclass in plain language and state where it is used; Apply field to a small, correct implementation; Complete the guided build: LAB-026: model a transaction as a dataclass with validation.; Diagnose failures in the testing task: Test equality, immutability and validation failures.
- **Prerequisites:** DAY-032
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** dataclass, field, immutability, validation
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-026: model a transaction as a dataclass with validation.
- **Independent challenge:** Reject invalid records with a clear error.
- **Testing/debugging:** Test equality, immutability and validation failures.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-034 — Type hints, protocols and static checking

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Add type hints and use a static checker to catch errors early.
- **Specific learning outcomes:** Explain type hint in plain language and state where it is used; Apply Optional to a small, correct implementation; Complete the guided build: LAB-027: type a module and run a static checker in CI.; Diagnose failures in the testing task: Test the gap between static types and runtime values.
- **Prerequisites:** DAY-033
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** type hint, Optional, Protocol, static checker
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-027: type a module and run a static checker in CI.
- **Independent challenge:** Model a pluggable interface with a Protocol.
- **Testing/debugging:** Test the gap between static types and runtime values.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-035 — Testable business rules

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Encode business rules as pure, testable functions.
- **Specific learning outcomes:** Explain business rule in plain language and state where it is used; Apply pure function to a small, correct implementation; Complete the guided build: LAB-028: encode and test a fee rule with boundary cases.; Diagnose failures in the testing task: Test rule boundaries and invalid states.
- **Prerequisites:** DAY-034
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** business rule, pure function, table-driven test, boundary
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-028: encode and test a fee rule with boundary cases.
- **Independent challenge:** Find a contradiction between two written rules.
- **Testing/debugging:** Test rule boundaries and invalid states.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-036 — Review and integration - Python engineering

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-035
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** iterator, generator, lazy evaluation, yield, decorator, higher-order function, wrapper, dataclass, field, immutability, validation, type hint, Optional, Protocol, static checker, business rule, pure function, table-driven test, boundary
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-037 — Structured logging and safe data

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Emit structured logs that exclude sensitive data.
- **Specific learning outcomes:** Explain structured log in plain language and state where it is used; Apply log level to a small, correct implementation; Complete the guided build: LAB-029: add JSON logs with correlation fields to a small path.; Diagnose failures in the testing task: Test that secrets and PII never appear in log output.
- **Prerequisites:** DAY-036
- **Mandatory disciplines:** D-002, D-012, D-008
- **Concepts introduced:** structured log, log level, correlation field, sensitive data
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-029: add JSON logs with correlation fields to a small path.
- **Independent challenge:** Remove personal data from logs without losing diagnosis value.
- **Testing/debugging:** Test that secrets and PII never appear in log output.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-038 — Deterministic transformations and validation

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Make transformations deterministic and idempotent.
- **Specific learning outcomes:** Explain determinism in plain language and state where it is used; Apply normalization to a small, correct implementation; Complete the guided build: LAB-030: normalise varied records into one validated shape.; Diagnose failures in the testing task: Test repeated runs produce identical output.
- **Prerequisites:** DAY-037
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** determinism, normalization, idempotency, schema validation
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-030: normalise varied records into one validated shape.
- **Independent challenge:** Make the transform idempotent and prove it.
- **Testing/debugging:** Test repeated runs produce identical output.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-039 — Packaging and dependency management

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Package code so it installs reproducibly from a lock file.
- **Specific learning outcomes:** Explain wheel in plain language and state where it is used; Apply lockfile to a small, correct implementation; Complete the guided build: LAB-031: package a small library and pin its dependencies.; Diagnose failures in the testing task: Test installation from the lock file.
- **Prerequisites:** DAY-038
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** wheel, lockfile, dependency pin, reproducible install
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-031: package a small library and pin its dependencies.
- **Independent challenge:** Recreate the environment on a clean path.
- **Testing/debugging:** Test installation from the lock file.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-040 — Unit testing with pytest

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Write unit tests that verify behaviour, not implementation.
- **Specific learning outcomes:** Explain test case in plain language and state where it is used; Apply fixture to a small, correct implementation; Complete the guided build: LAB-032: write unit tests for P-001 business rules.; Diagnose failures in the testing task: Run the suite and interpret failures.
- **Prerequisites:** DAY-039
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** test case, fixture, assertion, coverage
- **Concepts revisited:** int, float, str
- **Practical implementation:** LAB-032: write unit tests for P-001 business rules.
- **Independent challenge:** Add a regression test for a fixed bug.
- **Testing/debugging:** Run the suite and interpret failures.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** P-001:M-01
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-041 — Module gate - Python engineering

- **Pathway:** core
- **Module:** M03 — Python engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-040
- **Mandatory disciplines:** D-002, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** int, float, str, bool, None, truthiness, string, Unicode, encoding, f-string, list, tuple, slice, comprehension, dict, set, key, hashing, positional argument, keyword argument, default argument, scope, closure, module, package, import, namespace, exception, try/except, raise, custom exception, context manager, with statement, resource leak, iterator, generator, lazy evaluation, yield, decorator, higher-order function, wrapper, dataclass, field, immutability, validation, type hint, Optional, Protocol, static checker, business rule, pure function, table-driven test, boundary, structured log, log level, correlation field, sensitive data, determinism, normalization, idempotency, schema validation, wheel, lockfile, dependency pin, reproducible install, test case, fixture, assertion, coverage
- **Practical implementation:** Complete the M03 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-003
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M04 — Data structures and algorithms (core)

#### DAY-042 — Review and integration - Data structures and algorithms

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-041, DAY-020
- **Mandatory disciplines:** D-002
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** D-002
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-043 — Complexity and Big-O intuition

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Reason about growth rates before optimising.
- **Specific learning outcomes:** Explain time complexity in plain language and state where it is used; Apply space complexity to a small, correct implementation; Complete the guided build: LAB-033: measure and compare two implementations.; Diagnose failures in the testing task: Test performance on increasing input sizes.
- **Prerequisites:** DAY-042
- **Mandatory disciplines:** D-002
- **Concepts introduced:** time complexity, space complexity, Big-O
- **Concepts revisited:** none
- **Practical implementation:** LAB-033: measure and compare two implementations.
- **Independent challenge:** Explain why a constant factor matters even when Big-O is equal.
- **Testing/debugging:** Test performance on increasing input sizes.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-044 — Arrays and dynamic lists

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Use array-backed structures and understand their costs.
- **Specific learning outcomes:** Explain array in plain language and state where it is used; Apply index to a small, correct implementation; Complete the guided build: LAB-034: implement a list-backed structure.; Diagnose failures in the testing task: Test insertion and removal at the boundaries.
- **Prerequisites:** DAY-043
- **Mandatory disciplines:** D-002
- **Concepts introduced:** array, index, dynamic array, amortised cost
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-034: implement a list-backed structure.
- **Independent challenge:** Analyse the cost of append and insert.
- **Testing/debugging:** Test insertion and removal at the boundaries.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-045 — Maps, sets and hashing

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Use hash-based structures for fast lookup and deduplication.
- **Specific learning outcomes:** Explain hash table in plain language and state where it is used; Apply collision to a small, correct implementation; Complete the guided build: LAB-035: build a frequency counter with a dictionary.; Diagnose failures in the testing task: Test collisions, missing keys and iteration order assumptions.
- **Prerequisites:** DAY-044
- **Mandatory disciplines:** D-002
- **Concepts introduced:** hash table, collision, key lookup
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-035: build a frequency counter with a dictionary.
- **Independent challenge:** Explain worst-case lookup and how collisions matter.
- **Testing/debugging:** Test collisions, missing keys and iteration order assumptions.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-046 — Stacks and queues

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Choose LIFO or FIFO structures for a workflow.
- **Specific learning outcomes:** Explain stack in plain language and state where it is used; Apply queue to a small, correct implementation; Complete the guided build: LAB-036: implement undo and a task queue.; Diagnose failures in the testing task: Test ordering guarantees under mixed operations.
- **Prerequisites:** DAY-045
- **Mandatory disciplines:** D-002
- **Concepts introduced:** stack, queue, LIFO, FIFO
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-036: implement undo and a task queue.
- **Independent challenge:** Choose the right structure for a booking workflow and justify it.
- **Testing/debugging:** Test ordering guarantees under mixed operations.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-047 — Recursion and divide-and-conquer

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Solve recursive problems with correct base cases.
- **Specific learning outcomes:** Explain recursion in plain language and state where it is used; Apply base case to a small, correct implementation; Complete the guided build: LAB-037: implement a recursive traversal.; Diagnose failures in the testing task: Test stack depth and missing base cases.
- **Prerequisites:** DAY-046
- **Mandatory disciplines:** D-002
- **Concepts introduced:** recursion, base case, call stack
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-037: implement a recursive traversal.
- **Independent challenge:** Convert the recursion to iteration and compare.
- **Testing/debugging:** Test stack depth and missing base cases.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-048 — Review and integration - Data structures and algorithms

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-047
- **Mandatory disciplines:** D-002
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** time complexity, space complexity, Big-O, array, index, dynamic array, amortised cost, hash table, collision, key lookup, stack, queue, LIFO, FIFO, recursion, base case, call stack
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-049 — Sorting

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Compare sorting strategies and stability trade-offs.
- **Specific learning outcomes:** Explain comparison sort in plain language and state where it is used; Apply stability to a small, correct implementation; Complete the guided build: LAB-038: implement and compare two sorts.; Diagnose failures in the testing task: Test stability and duplicate handling.
- **Prerequisites:** DAY-048
- **Mandatory disciplines:** D-002
- **Concepts introduced:** comparison sort, stability, in-place sort
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-038: implement and compare two sorts.
- **Independent challenge:** Choose a sort for a business rule and justify stability.
- **Testing/debugging:** Test stability and duplicate handling.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-050 — Searching and binary search

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Search data with awareness of preconditions.
- **Specific learning outcomes:** Explain linear search in plain language and state where it is used; Apply binary search to a small, correct implementation; Complete the guided build: LAB-039: search a transaction history.; Diagnose failures in the testing task: Test boundary indices and absent values.
- **Prerequisites:** DAY-049
- **Mandatory disciplines:** D-002
- **Concepts introduced:** linear search, binary search, sorted precondition
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-039: search a transaction history.
- **Independent challenge:** Detect and fix a broken sorted assumption.
- **Testing/debugging:** Test boundary indices and absent values.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-051 — Trees and traversal

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Model hierarchical data and traverse it safely.
- **Specific learning outcomes:** Explain tree in plain language and state where it is used; Apply node to a small, correct implementation; Complete the guided build: LAB-040: model categories as a tree and traverse it.; Diagnose failures in the testing task: Test empty, deep and cyclic trees.
- **Prerequisites:** DAY-050
- **Mandatory disciplines:** D-002
- **Concepts introduced:** tree, node, depth-first, breadth-first
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-040: model categories as a tree and traverse it.
- **Independent challenge:** Handle cycles and malformed trees.
- **Testing/debugging:** Test empty, deep and cyclic trees.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-052 — Domain entities, value objects and persistence

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Model domain concepts with invariants and persist them.
- **Specific learning outcomes:** Explain entity in plain language and state where it is used; Apply value object to a small, correct implementation; Complete the guided build: LAB-041: model P-001 transactions and categories, then save and reload them.; Diagnose failures in the testing task: Test persistence round trips and invariant violations.
- **Prerequisites:** DAY-051
- **Mandatory disciplines:** D-002
- **Concepts introduced:** entity, value object, invariant, state transition, persistence
- **Concepts revisited:** time complexity, space complexity, Big-O
- **Practical implementation:** LAB-041: model P-001 transactions and categories, then save and reload them.
- **Independent challenge:** Reject an invalid state transition with a clear error.
- **Testing/debugging:** Test persistence round trips and invariant violations.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** P-001:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-053 — Module gate - Data structures and algorithms

- **Pathway:** core
- **Module:** M04 — Data structures and algorithms
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-052
- **Mandatory disciplines:** D-002
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** time complexity, space complexity, Big-O, array, index, dynamic array, amortised cost, hash table, collision, key lookup, stack, queue, LIFO, FIFO, recursion, base case, call stack, comparison sort, stability, in-place sort, linear search, binary search, sorted precondition, tree, node, depth-first, breadth-first, entity, value object, invariant, state transition, persistence
- **Practical implementation:** Complete the M04 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-004
- **Related project(s):** P-001
- **Project milestone:** P-001:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### M05 — Internet, networking and developer tools (core)

#### DAY-054 — Review and integration - Internet, networking and developer tools

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-053
- **Mandatory disciplines:** D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** D-006
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-055 — DNS, IP and the path of a request

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Trace a request from hostname to server.
- **Specific learning outcomes:** Explain DNS in plain language and state where it is used; Apply IP address to a small, correct implementation; Complete the guided build: LAB-042: resolve a hostname and trace the request path.; Diagnose failures in the testing task: Test behaviour with an invalid hostname.
- **Prerequisites:** DAY-054
- **Mandatory disciplines:** D-006
- **Concepts introduced:** DNS, IP address, port, resolver
- **Concepts revisited:** none
- **Practical implementation:** LAB-042: resolve a hostname and trace the request path.
- **Independent challenge:** Explain what fails when DNS is unavailable.
- **Testing/debugging:** Test behaviour with an invalid hostname.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-056 — TCP, TLS and secure connections

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Explain transport and TLS trust before using HTTPS.
- **Specific learning outcomes:** Explain TCP in plain language and state where it is used; Apply TLS to a small, correct implementation; Complete the guided build: LAB-043: inspect a TLS certificate and explain trust.; Diagnose failures in the testing task: Reproduce a certificate warning in an isolated environment.
- **Prerequisites:** DAY-055
- **Mandatory disciplines:** D-006
- **Concepts introduced:** TCP, TLS, certificate, handshake
- **Concepts revisited:** DNS, IP address, port
- **Practical implementation:** LAB-043: inspect a TLS certificate and explain trust.
- **Independent challenge:** Identify an expired or mismatched certificate.
- **Testing/debugging:** Reproduce a certificate warning in an isolated environment.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-057 — HTTP requests, responses and status codes

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Read HTTP correctly and classify failures.
- **Specific learning outcomes:** Explain HTTP method in plain language and state where it is used; Apply status code to a small, correct implementation; Complete the guided build: LAB-044: make and inspect requests with curl or HTTPX.; Diagnose failures in the testing task: Test retry behaviour on a simulated 5xx.
- **Prerequisites:** DAY-056
- **Mandatory disciplines:** D-006
- **Concepts introduced:** HTTP method, status code, header, body
- **Concepts revisited:** DNS, IP address, port
- **Practical implementation:** LAB-044: make and inspect requests with curl or HTTPX.
- **Independent challenge:** Classify 2xx, 3xx, 4xx and 5xx outcomes.
- **Testing/debugging:** Test retry behaviour on a simulated 5xx.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-058 — Caching, cookies and connection reuse

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Understand caching and session state on the wire.
- **Specific learning outcomes:** Explain cache header in plain language and state where it is used; Apply cookie to a small, correct implementation; Complete the guided build: LAB-045: observe caching and cookie behaviour.; Diagnose failures in the testing task: Test cache-busting and cookie expiry.
- **Prerequisites:** DAY-057
- **Mandatory disciplines:** D-006
- **Concepts introduced:** cache header, cookie, session, connection reuse
- **Concepts revisited:** DNS, IP address, port
- **Practical implementation:** LAB-045: observe caching and cookie behaviour.
- **Independent challenge:** Explain a stale-cache bug.
- **Testing/debugging:** Test cache-busting and cookie expiry.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-059 — Browser and network inspection

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Use developer tools to diagnose load and render problems.
- **Specific learning outcomes:** Explain DevTools in plain language and state where it is used; Apply network waterfall to a small, correct implementation; Complete the guided build: LAB-046: record a page load and identify the slowest request.; Diagnose failures in the testing task: Verify a fix with a new capture.
- **Prerequisites:** DAY-058
- **Mandatory disciplines:** D-006
- **Concepts introduced:** DevTools, network waterfall, render timeline
- **Concepts revisited:** DNS, IP address, port
- **Practical implementation:** LAB-046: record a page load and identify the slowest request.
- **Independent challenge:** Explain a blocked render from measured evidence.
- **Testing/debugging:** Verify a fix with a new capture.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-060 — Review and integration - Internet, networking and developer tools

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-059
- **Mandatory disciplines:** D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** DNS, IP address, port, resolver, TCP, TLS, certificate, handshake, HTTP method, status code, header, body, cache header, cookie, session, connection reuse, DevTools, network waterfall, render timeline
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-061 — Module gate - Internet, networking and developer tools

- **Pathway:** core
- **Module:** M05 — Internet, networking and developer tools
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-060
- **Mandatory disciplines:** D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** DNS, IP address, port, resolver, TCP, TLS, certificate, handshake, HTTP method, status code, header, body, cache header, cookie, session, connection reuse, DevTools, network waterfall, render timeline
- **Practical implementation:** Complete the M05 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-005
- **Related project(s):** P-001, P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M06 — HTML, CSS and UI foundations (core)

#### DAY-062 — Semantic HTML and document structure

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Build pages with meaningful structure and heading order.
- **Specific learning outcomes:** Explain element in plain language and state where it is used; Apply semantic tag to a small, correct implementation; Complete the guided build: LAB-047: build a semantic page skeleton.; Diagnose failures in the testing task: Inspect heading order with an accessibility tree.
- **Prerequisites:** DAY-061
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** element, semantic tag, landmark, heading order
- **Concepts revisited:** none
- **Practical implementation:** LAB-047: build a semantic page skeleton.
- **Independent challenge:** Repair a div-soup page without changing its appearance.
- **Testing/debugging:** Inspect heading order with an accessibility tree.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-063 — CSS cascade, box model and layout

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Style reliably by understanding the cascade and box model.
- **Specific learning outcomes:** Explain selector in plain language and state where it is used; Apply specificity to a small, correct implementation; Complete the guided build: LAB-048: style a card and debug its layout.; Diagnose failures in the testing task: Test layout at multiple viewport sizes.
- **Prerequisites:** DAY-062
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** selector, specificity, box model, margin collapse
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-048: style a card and debug its layout.
- **Independent challenge:** Resolve a specificity conflict cleanly.
- **Testing/debugging:** Test layout at multiple viewport sizes.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-064 — Flexbox and grid

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Choose flexbox or grid for a responsive layout.
- **Specific learning outcomes:** Explain flex container in plain language and state where it is used; Apply grid template to a small, correct implementation; Complete the guided build: LAB-049: build the same responsive layout two ways.; Diagnose failures in the testing task: Test wrapping and overflow.
- **Prerequisites:** DAY-063
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** flex container, grid template, alignment
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-049: build the same responsive layout two ways.
- **Independent challenge:** Justify flex versus grid for a given design.
- **Testing/debugging:** Test wrapping and overflow.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-065 — Responsive design and media queries

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Make a page usable across screens and zoom levels.
- **Specific learning outcomes:** Explain viewport in plain language and state where it is used; Apply breakpoint to a small, correct implementation; Complete the guided build: LAB-050: make a page usable from mobile to desktop.; Diagnose failures in the testing task: Test narrow screens and zoom.
- **Prerequisites:** DAY-064
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** viewport, breakpoint, fluid layout, responsive image
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-050: make a page usable from mobile to desktop.
- **Independent challenge:** Fix overflow with long content and 200 percent zoom.
- **Testing/debugging:** Test narrow screens and zoom.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-066 — Review and integration - HTML, CSS and UI foundations

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-065
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** element, semantic tag, landmark, heading order, selector, specificity, box model, margin collapse, flex container, grid template, alignment, viewport, breakpoint, fluid layout, responsive image
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-067 — Accessible structure, names and roles

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Expose correct names, roles and states to assistive technology.
- **Specific learning outcomes:** Explain accessibility tree in plain language and state where it is used; Apply name role value to a small, correct implementation; Complete the guided build: LAB-051: audit a form for accessible names and roles.; Diagnose failures in the testing task: Inspect with an accessibility tool.
- **Prerequisites:** DAY-066
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** accessibility tree, name role value, landmark
- **Concepts revisited:** element, semantic tag, heading order
- **Practical implementation:** LAB-051: audit a form for accessible names and roles.
- **Independent challenge:** Repair an unnamed or mislabelled control.
- **Testing/debugging:** Inspect with an accessibility tool.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-068 — Keyboard, focus and forms

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Make interactive forms fully keyboard-operable.
- **Specific learning outcomes:** Explain focus order in plain language and state where it is used; Apply focus visible to a small, correct implementation; Complete the guided build: LAB-052: make a form keyboard-operable with announced errors.; Diagnose failures in the testing task: Test tab order and error announcements.
- **Prerequisites:** DAY-067
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** focus order, focus visible, label, error announcement
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-052: make a form keyboard-operable with announced errors.
- **Independent challenge:** Fix a focus trap and a missing focus indicator.
- **Testing/debugging:** Test tab order and error announcements.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-069 — Contrast, reduced motion and assistive testing

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Verify inclusive visuals and document manual checks.
- **Specific learning outcomes:** Explain contrast ratio in plain language and state where it is used; Apply reduced motion to a small, correct implementation; Complete the guided build: LAB-053: run contrast and motion checks and record manual evidence.; Diagnose failures in the testing task: Document keyboard and screen-reader evidence.
- **Prerequisites:** DAY-068
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** contrast ratio, reduced motion, automated versus manual testing
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-053: run contrast and motion checks and record manual evidence.
- **Independent challenge:** Explain why automated scans alone do not prove accessibility.
- **Testing/debugging:** Document keyboard and screen-reader evidence.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-070 — Internationalization: Unicode and locale formats

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Format dates, numbers and currency for a locale.
- **Specific learning outcomes:** Explain Unicode in plain language and state where it is used; Apply locale to a small, correct implementation; Complete the guided build: LAB-054: format dates and currency for two locales.; Diagnose failures in the testing task: Test plural and locale edge cases.
- **Prerequisites:** DAY-069
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** Unicode, locale, Intl, date number currency formatting
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-054: format dates and currency for two locales.
- **Independent challenge:** Fix a hard-coded format in an existing component.
- **Testing/debugging:** Test plural and locale edge cases.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-071 — RTL layout and translation-ready content

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Build layouts that work in right-to-left languages.
- **Specific learning outcomes:** Explain logical CSS properties in plain language and state where it is used; Apply RTL to a small, correct implementation; Complete the guided build: LAB-055: convert a component to logical properties and render RTL.; Diagnose failures in the testing task: Test translated strings and RTL rendering.
- **Prerequisites:** DAY-070
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** logical CSS properties, RTL, translation catalog, pluralization
- **Concepts revisited:** element, semantic tag, landmark
- **Practical implementation:** LAB-055: convert a component to logical properties and render RTL.
- **Independent challenge:** Find and fix a layout that breaks in RTL.
- **Testing/debugging:** Test translated strings and RTL rendering.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-072 — Review and integration - HTML, CSS and UI foundations

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-071
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** accessibility tree, name role value, landmark, focus order, focus visible, label, error announcement, contrast ratio, reduced motion, automated versus manual testing, Unicode, locale, Intl, date number currency formatting, logical CSS properties, RTL, translation catalog, pluralization
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-073 — Module gate - HTML, CSS and UI foundations

- **Pathway:** core
- **Module:** M06 — HTML, CSS and UI foundations
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-072
- **Mandatory disciplines:** D-004, D-005
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** element, semantic tag, landmark, heading order, selector, specificity, box model, margin collapse, flex container, grid template, alignment, viewport, breakpoint, fluid layout, responsive image, accessibility tree, name role value, focus order, focus visible, label, error announcement, contrast ratio, reduced motion, automated versus manual testing, Unicode, locale, Intl, date number currency formatting, logical CSS properties, RTL, translation catalog, pluralization
- **Practical implementation:** Complete the M06 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-006
- **Related project(s):** P-002
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M07 — JavaScript and TypeScript (core)

#### DAY-074 — JavaScript syntax, values and types

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Write correct JavaScript with awareness of coercion.
- **Specific learning outcomes:** Explain let and const in plain language and state where it is used; Apply primitive to a small, correct implementation; Complete the guided build: LAB-056: compute and display values from a dataset.; Diagnose failures in the testing task: Test boundary and NaN cases.
- **Prerequisites:** DAY-073
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** let and const, primitive, object, type coercion
- **Concepts revisited:** none
- **Practical implementation:** LAB-056: compute and display values from a dataset.
- **Independent challenge:** Predict coercion bugs then verify with code.
- **Testing/debugging:** Test boundary and NaN cases.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-075 — Functions, scope and closures

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Use closures deliberately and avoid stale state.
- **Specific learning outcomes:** Explain function expression in plain language and state where it is used; Apply scope to a small, correct implementation; Complete the guided build: LAB-057: build a debounce helper.; Diagnose failures in the testing task: Test repeated invocation and cleanup.
- **Prerequisites:** DAY-074
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** function expression, scope, closure
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-057: build a debounce helper.
- **Independent challenge:** Fix a closure bug that captures the wrong value.
- **Testing/debugging:** Test repeated invocation and cleanup.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-076 — Objects, arrays and destructuring

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Transform data immutably with modern syntax.
- **Specific learning outcomes:** Explain object in plain language and state where it is used; Apply array method to a small, correct implementation; Complete the guided build: LAB-058: transform API-shaped data for display.; Diagnose failures in the testing task: Test immutability and nested updates.
- **Prerequisites:** DAY-075
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** object, array method, destructuring, spread
- **Concepts revisited:** let and const, primitive, type coercion
- **Practical implementation:** LAB-058: transform API-shaped data for display.
- **Independent challenge:** Avoid mutating shared objects.
- **Testing/debugging:** Test immutability and nested updates.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-077 — DOM selection and events

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Manipulate the DOM and respond to user events.
- **Specific learning outcomes:** Explain DOM in plain language and state where it is used; Apply selector to a small, correct implementation; Complete the guided build: LAB-059: build an interactive list with event handling.; Diagnose failures in the testing task: Test event order and listener cleanup.
- **Prerequisites:** DAY-076
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** DOM, selector, event listener, event object
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-059: build an interactive list with event handling.
- **Independent challenge:** Handle keyboard interaction for the same widget.
- **Testing/debugging:** Test event order and listener cleanup.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-078 — Review and integration - JavaScript and TypeScript

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-077
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** let and const, primitive, object, type coercion, function expression, scope, closure, array method, destructuring, spread, DOM, selector, event listener, event object
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-079 — Event handling and accessibility behaviour

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Make custom widgets operable without a mouse.
- **Specific learning outcomes:** Explain keyboard event in plain language and state where it is used; Apply ARIA to a small, correct implementation; Complete the guided build: LAB-060: make a custom widget keyboard-accessible.; Diagnose failures in the testing task: Test with keyboard only.
- **Prerequisites:** DAY-078
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** keyboard event, ARIA, focus management
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-060: make a custom widget keyboard-accessible.
- **Independent challenge:** Replace a mouse-only interaction.
- **Testing/debugging:** Test with keyboard only.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-080 — Promises and async/await

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Sequence asynchronous work and handle failures.
- **Specific learning outcomes:** Explain promise in plain language and state where it is used; Apply async await to a small, correct implementation; Complete the guided build: LAB-061: chain dependent asynchronous calls.; Diagnose failures in the testing task: Test rejection and timeout paths.
- **Prerequisites:** DAY-079
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** promise, async await, microtask
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-061: chain dependent asynchronous calls.
- **Independent challenge:** Handle partial failure and partial success.
- **Testing/debugging:** Test rejection and timeout paths.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-081 — The event loop and rendering interaction

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Explain long tasks and rendering delays with evidence.
- **Specific learning outcomes:** Explain event loop in plain language and state where it is used; Apply task queue to a small, correct implementation; Complete the guided build: LAB-062: measure long tasks in DevTools.; Diagnose failures in the testing task: Verify a fix with a new trace.
- **Prerequisites:** DAY-080
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** event loop, task queue, rendering, jank
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-062: measure long tasks in DevTools.
- **Independent challenge:** Explain input lag from a performance trace.
- **Testing/debugging:** Verify a fix with a new trace.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-082 — fetch and network failure states

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Build data-loading UI that handles every state.
- **Specific learning outcomes:** Explain fetch in plain language and state where it is used; Apply HTTP error to a small, correct implementation; Complete the guided build: LAB-063: build a data-loading widget with loading, empty and error states.; Diagnose failures in the testing task: Test every UI state.
- **Prerequisites:** DAY-081
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** fetch, HTTP error, loading empty error state
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-063: build a data-loading widget with loading, empty and error states.
- **Independent challenge:** Handle timeout and offline conditions.
- **Testing/debugging:** Test every UI state.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-083 — Abort, cancellation and timeouts

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Cancel stale work and prevent race conditions.
- **Specific learning outcomes:** Explain AbortController in plain language and state where it is used; Apply cancellation to a small, correct implementation; Complete the guided build: LAB-064: cancel stale requests on rapid input.; Diagnose failures in the testing task: Test rapid input changes.
- **Prerequisites:** DAY-082
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** AbortController, cancellation, race condition
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-064: cancel stale requests on rapid input.
- **Independent challenge:** Prevent an out-of-order update from winning.
- **Testing/debugging:** Test rapid input changes.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-084 — Review and integration - JavaScript and TypeScript

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-083
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** keyboard event, ARIA, focus management, promise, async await, microtask, event loop, task queue, rendering, jank, fetch, HTTP error, loading empty error state, AbortController, cancellation, race condition
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-085 — Modules and bundling concepts

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Organise code into modules and reason about bundling.
- **Specific learning outcomes:** Explain ES module in plain language and state where it is used; Apply import export to a small, correct implementation; Complete the guided build: LAB-065: split code into modules with clear exports.; Diagnose failures in the testing task: Test module boundaries.
- **Prerequisites:** DAY-084
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** ES module, import export, bundler, tree shaking
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-065: split code into modules with clear exports.
- **Independent challenge:** Explain a bundling failure from its error.
- **Testing/debugging:** Test module boundaries.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-086 — TypeScript types and narrowing

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Add TypeScript types and narrow unions safely.
- **Specific learning outcomes:** Explain type annotation in plain language and state where it is used; Apply union to a small, correct implementation; Complete the guided build: LAB-066: add types to a JavaScript module.; Diagnose failures in the testing task: Run the type checker and fix errors.
- **Prerequisites:** DAY-085
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** type annotation, union, narrowing, strict mode
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-066: add types to a JavaScript module.
- **Independent challenge:** Model an impossible state so the compiler rejects it.
- **Testing/debugging:** Run the type checker and fix errors.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-087 — Generics and typed APIs

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Write reusable typed functions without losing inference.
- **Specific learning outcomes:** Explain generic in plain language and state where it is used; Apply type parameter to a small, correct implementation; Complete the guided build: LAB-067: type a reusable data fetcher.; Diagnose failures in the testing task: Test generic constraints.
- **Prerequisites:** DAY-086
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** generic, type parameter, utility type
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-067: type a reusable data fetcher.
- **Independent challenge:** Preserve inference across a wrapper.
- **Testing/debugging:** Test generic constraints.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-088 — Unicode-safe strings and locale APIs

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Handle international text and locale-aware sorting.
- **Specific learning outcomes:** Explain code point in plain language and state where it is used; Apply Intl to a small, correct implementation; Complete the guided build: LAB-068: sort and format localized names.; Diagnose failures in the testing task: Test emoji, accents and mixed scripts.
- **Prerequisites:** DAY-087
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** code point, Intl, locale-aware sort
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-068: sort and format localized names.
- **Independent challenge:** Fix a bug that splits emoji or accents incorrectly.
- **Testing/debugging:** Test emoji, accents and mixed scripts.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-089 — Browser storage, cache and client accessibility

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Cache safely and expose accessible client states.
- **Specific learning outcomes:** Explain localStorage in plain language and state where it is used; Apply cache to a small, correct implementation; Complete the guided build: LAB-069: cache data safely and expose accessible status messages.; Diagnose failures in the testing task: Test cache invalidation and screen-reader output.
- **Prerequisites:** DAY-088
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** localStorage, cache, stale data, client accessibility
- **Concepts revisited:** let and const, primitive, object
- **Practical implementation:** LAB-069: cache data safely and expose accessible status messages.
- **Independent challenge:** Avoid serving stale authorised data from cache.
- **Testing/debugging:** Test cache invalidation and screen-reader output.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-090 — Review and integration - JavaScript and TypeScript

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-089
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** ES module, import export, bundler, tree shaking, type annotation, union, narrowing, strict mode, generic, type parameter, utility type, code point, Intl, locale-aware sort, localStorage, cache, stale data, client accessibility
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-091 — Module gate - JavaScript and TypeScript

- **Pathway:** core
- **Module:** M07 — JavaScript and TypeScript
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-090
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** let and const, primitive, object, type coercion, function expression, scope, closure, array method, destructuring, spread, DOM, selector, event listener, event object, keyboard event, ARIA, focus management, promise, async await, microtask, event loop, task queue, rendering, jank, fetch, HTTP error, loading empty error state, AbortController, cancellation, race condition, ES module, import export, bundler, tree shaking, type annotation, union, narrowing, strict mode, generic, type parameter, utility type, code point, Intl, locale-aware sort, localStorage, cache, stale data, client accessibility
- **Practical implementation:** Complete the M07 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-007
- **Related project(s):** P-002, P-006
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M08 — React, Next.js and frontend engineering (core)

#### DAY-092 — React components and JSX

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Build composable components with JSX.
- **Specific learning outcomes:** Explain component in plain language and state where it is used; Apply JSX to a small, correct implementation; Complete the guided build: LAB-070: build a small component tree.; Diagnose failures in the testing task: Test rendering with different props.
- **Prerequisites:** DAY-091, DAY-073
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** component, JSX, props
- **Concepts revisited:** none
- **Practical implementation:** LAB-070: build a small component tree.
- **Independent challenge:** Split a monolith component into reusable parts.
- **Testing/debugging:** Test rendering with different props.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-093 — Props, composition and rendering

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Compose components without prop drilling.
- **Specific learning outcomes:** Explain props in plain language and state where it is used; Apply composition to a small, correct implementation; Complete the guided build: LAB-071: compose a layout from smaller components.; Diagnose failures in the testing task: Test conditional rendering.
- **Prerequisites:** DAY-092
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** props, composition, children
- **Concepts revisited:** component, JSX
- **Practical implementation:** LAB-071: compose a layout from smaller components.
- **Independent challenge:** Replace prop drilling with composition.
- **Testing/debugging:** Test conditional rendering.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-094 — State and effects

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Manage state and side effects correctly.
- **Specific learning outcomes:** Explain state in plain language and state where it is used; Apply effect to a small, correct implementation; Complete the guided build: LAB-072: add state and an effect to load data.; Diagnose failures in the testing task: Test mount, update and unmount behaviour.
- **Prerequisites:** DAY-093
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** state, effect, dependency array
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-072: add state and an effect to load data.
- **Independent challenge:** Fix an effect that runs too often.
- **Testing/debugging:** Test mount, update and unmount behaviour.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-095 — Forms and controlled inputs

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Build forms with predictable validation and feedback.
- **Specific learning outcomes:** Explain controlled input in plain language and state where it is used; Apply form state to a small, correct implementation; Complete the guided build: LAB-073: build a controlled form with validation.; Diagnose failures in the testing task: Test invalid, empty and boundary input.
- **Prerequisites:** DAY-094
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** controlled input, form state, validation
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-073: build a controlled form with validation.
- **Independent challenge:** Handle server validation errors accessibly.
- **Testing/debugging:** Test invalid, empty and boundary input.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-096 — Review and integration - React, Next.js and frontend engineering

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-095
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** component, JSX, props, composition, children, state, effect, dependency array, controlled input, form state, validation
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-097 — Accessible component patterns

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Apply accessible patterns to interactive components.
- **Specific learning outcomes:** Explain dialog in plain language and state where it is used; Apply menu to a small, correct implementation; Complete the guided build: LAB-074: build an accessible dialog or menu.; Diagnose failures in the testing task: Test with keyboard and accessibility tools.
- **Prerequisites:** DAY-096
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** dialog, menu, focus return, ARIA pattern
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-074: build an accessible dialog or menu.
- **Independent challenge:** Repair a keyboard or focus defect.
- **Testing/debugging:** Test with keyboard and accessibility tools.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-098 — Next.js routing and layouts

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Structure a Next.js app with routes and layouts.
- **Specific learning outcomes:** Explain routing in plain language and state where it is used; Apply layout to a small, correct implementation; Complete the guided build: LAB-075: add routes and a shared layout.; Diagnose failures in the testing task: Test navigation and boundaries.
- **Prerequisites:** DAY-097
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** routing, layout, loading and error boundaries
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-075: add routes and a shared layout.
- **Independent challenge:** Handle not-found and error routes.
- **Testing/debugging:** Test navigation and boundaries.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-099 — Server versus client components

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Choose server or client rendering deliberately.
- **Specific learning outcomes:** Explain server component in plain language and state where it is used; Apply client component to a small, correct implementation; Complete the guided build: LAB-076: move logic to the correct component type.; Diagnose failures in the testing task: Test the fix in the browser.
- **Prerequisites:** DAY-098
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** server component, client component, hydration
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-076: move logic to the correct component type.
- **Independent challenge:** Explain a hydration mismatch.
- **Testing/debugging:** Test the fix in the browser.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-100 — Data fetching and TanStack Query

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Fetch and cache server state with a query library.
- **Specific learning outcomes:** Explain query key in plain language and state where it is used; Apply cache to a small, correct implementation; Complete the guided build: LAB-077: fetch and cache a list with TanStack Query.; Diagnose failures in the testing task: Test loading, error and success paths.
- **Prerequisites:** DAY-099
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** query key, cache, refetch
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-077: fetch and cache a list with TanStack Query.
- **Independent challenge:** Handle background refetch and stale data.
- **Testing/debugging:** Test loading, error and success paths.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-101 — Caching and revalidation

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Reason about caching and revalidation boundaries.
- **Specific learning outcomes:** Explain cache in plain language and state where it is used; Apply revalidation to a small, correct implementation; Complete the guided build: LAB-078: configure cache and revalidation for a route.; Diagnose failures in the testing task: Test invalidation after a mutation.
- **Prerequisites:** DAY-100
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** cache, revalidation, stale while revalidate
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-078: configure cache and revalidation for a route.
- **Independent challenge:** Explain a stale UI report from cache evidence.
- **Testing/debugging:** Test invalidation after a mutation.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-102 — Review and integration - React, Next.js and frontend engineering

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-101
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** dialog, menu, focus return, ARIA pattern, routing, layout, loading and error boundaries, server component, client component, hydration, query key, cache, refetch, revalidation, stale while revalidate
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-103 — React Hook Form and Zod

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Validate forms with a schema shared across layers.
- **Specific learning outcomes:** Explain React Hook Form in plain language and state where it is used; Apply Zod schema to a small, correct implementation; Complete the guided build: LAB-079: validate a form with Zod and React Hook Form.; Diagnose failures in the testing task: Test schema edge cases.
- **Prerequisites:** DAY-102
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** React Hook Form, Zod schema, schema validation
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-079: validate a form with Zod and React Hook Form.
- **Independent challenge:** Reuse the schema for server validation.
- **Testing/debugging:** Test schema edge cases.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-104 — UI system: Tailwind, shadcn/ui and Radix

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Build a consistent UI system on accessible primitives.
- **Specific learning outcomes:** Explain Tailwind in plain language and state where it is used; Apply shadcn/ui to a small, correct implementation; Complete the guided build: LAB-080: build a small design-system surface.; Diagnose failures in the testing task: Test visual and keyboard consistency.
- **Prerequisites:** DAY-103
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** Tailwind, shadcn/ui, Radix
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-080: build a small design-system surface.
- **Independent challenge:** Replace a custom widget with an accessible primitive.
- **Testing/debugging:** Test visual and keyboard consistency.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-105 — Tables and data grids

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Render large tables accessibly with sorting and filtering.
- **Specific learning outcomes:** Explain TanStack Table in plain language and state where it is used; Apply sorting to a small, correct implementation; Complete the guided build: LAB-081: build a sortable, filterable table.; Diagnose failures in the testing task: Test keyboard navigation and empty states.
- **Prerequisites:** DAY-104
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** TanStack Table, sorting, filtering, virtualisation
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-081: build a sortable, filterable table.
- **Independent challenge:** Keep the table accessible at scale.
- **Testing/debugging:** Test keyboard navigation and empty states.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-106 — Motion, charts and icons

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Add motion, charts and icons without harming accessibility.
- **Specific learning outcomes:** Explain Motion in plain language and state where it is used; Apply Recharts to a small, correct implementation; Complete the guided build: LAB-082: add a chart and reduced-motion-aware animation.; Diagnose failures in the testing task: Test reduced-motion behaviour.
- **Prerequisites:** DAY-105
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** Motion, Recharts, Lucide, reduced motion
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-082: add a chart and reduced-motion-aware animation.
- **Independent challenge:** Make a chart understandable without colour alone.
- **Testing/debugging:** Test reduced-motion behaviour.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-107 — Localization architecture and RTL

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Structure a frontend for translation and RTL.
- **Specific learning outcomes:** Explain translation catalog in plain language and state where it is used; Apply locale routing to a small, correct implementation; Complete the guided build: LAB-083: add locale routing and a translation catalog.; Diagnose failures in the testing task: Test locale switch and RTL layout.
- **Prerequisites:** DAY-106
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** translation catalog, locale routing, pluralization, RTL
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-083: add locale routing and a translation catalog.
- **Independent challenge:** Convert a layout to logical properties for RTL.
- **Testing/debugging:** Test locale switch and RTL layout.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-108 — Review and integration - React, Next.js and frontend engineering

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-107
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** React Hook Form, Zod schema, schema validation, Tailwind, shadcn/ui, Radix, TanStack Table, sorting, filtering, virtualisation, Motion, Recharts, Lucide, reduced motion, translation catalog, locale routing, pluralization, RTL
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-109 — Performance diagnosis: hydration and network

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Diagnose frontend performance across rendering and network.
- **Specific learning outcomes:** Explain hydration in plain language and state where it is used; Apply render performance to a small, correct implementation; Complete the guided build: LAB-084: capture and diagnose a slow page.; Diagnose failures in the testing task: Verify improvement with new measurements.
- **Prerequisites:** DAY-108
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** hydration, render performance, network waterfall
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-084: capture and diagnose a slow page.
- **Independent challenge:** Explain a measured bottleneck and propose a fix.
- **Testing/debugging:** Verify improvement with new measurements.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-110 — Playwright end-to-end and accessibility checks

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Automate user journeys and accessibility checks.
- **Specific learning outcomes:** Explain Playwright in plain language and state where it is used; Apply end-to-end test to a small, correct implementation; Complete the guided build: LAB-085: write an end-to-end checkout or booking journey.; Diagnose failures in the testing task: Run the suite and debug a flaky test.
- **Prerequisites:** DAY-109
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** Playwright, end-to-end test, accessibility scan
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-085: write an end-to-end checkout or booking journey.
- **Independent challenge:** Add an accessibility assertion to the journey.
- **Testing/debugging:** Run the suite and debug a flaky test.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-111 — SEO basics and metadata

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Provide correct metadata for discoverability.
- **Specific learning outcomes:** Explain metadata in plain language and state where it is used; Apply canonical URL to a small, correct implementation; Complete the guided build: LAB-086: add metadata and canonical URLs to pages.; Diagnose failures in the testing task: Test metadata in rendered HTML.
- **Prerequisites:** DAY-110
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** metadata, canonical URL, structured data
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-086: add metadata and canonical URLs to pages.
- **Independent challenge:** Fix duplicate or missing metadata.
- **Testing/debugging:** Test metadata in rendered HTML.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-112 — Frontend integration and project milestone

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Integrate the frontend into a coherent product slice.
- **Specific learning outcomes:** Explain integration in plain language and state where it is used; Apply state boundaries to a small, correct implementation; Complete the guided build: LAB-087: integrate routes, forms, data fetching and accessible states into P-002 and P-006 slices.; Diagnose failures in the testing task: Run full frontend tests and fix a regression.
- **Prerequisites:** DAY-111
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** integration, state boundaries, error boundaries
- **Concepts revisited:** component, JSX, props
- **Practical implementation:** LAB-087: integrate routes, forms, data fetching and accessible states into P-002 and P-006 slices.
- **Independent challenge:** Review the slice against requirements and record gaps.
- **Testing/debugging:** Run full frontend tests and fix a regression.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-113 — Module gate - React, Next.js and frontend engineering

- **Pathway:** core
- **Module:** M08 — React, Next.js and frontend engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-112
- **Mandatory disciplines:** D-004, D-005, D-006
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** component, JSX, props, composition, children, state, effect, dependency array, controlled input, form state, validation, dialog, menu, focus return, ARIA pattern, routing, layout, loading and error boundaries, server component, client component, hydration, query key, cache, refetch, revalidation, stale while revalidate, React Hook Form, Zod schema, schema validation, Tailwind, shadcn/ui, Radix, TanStack Table, sorting, filtering, virtualisation, Motion, Recharts, Lucide, reduced motion, translation catalog, locale routing, pluralization, RTL, render performance, network waterfall, Playwright, end-to-end test, accessibility scan, metadata, canonical URL, structured data, integration, state boundaries, error boundaries
- **Practical implementation:** Complete the M08 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-008
- **Related project(s):** P-002, P-006, P-009
- **Project milestone:** P-002:M-01, P-006:M-01
- **Focused study hours:** 5
- **Lesson type:** assessment

### M09 — SQL and relational database design (core)

#### DAY-114 — Review and integration - SQL and relational database design

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-113, DAY-061
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** D-002, D-003, D-007
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-115 — Relational model and ERD

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Model entities and relationships before writing SQL.
- **Specific learning outcomes:** Explain relation in plain language and state where it is used; Apply entity to a small, correct implementation; Complete the guided build: LAB-088: draw an ERD for a small commerce domain.; Diagnose failures in the testing task: Check the ERD against sample records.
- **Prerequisites:** DAY-114
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** relation, entity, cardinality, ERD
- **Concepts revisited:** none
- **Practical implementation:** LAB-088: draw an ERD for a small commerce domain.
- **Independent challenge:** Find a missing relationship or cardinality error.
- **Testing/debugging:** Check the ERD against sample records.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-116 — Keys, constraints and referential integrity

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Protect data with keys and constraints.
- **Specific learning outcomes:** Explain primary key in plain language and state where it is used; Apply foreign key to a small, correct implementation; Complete the guided build: LAB-089: add keys and constraints to the schema.; Diagnose failures in the testing task: Test constraint violations.
- **Prerequisites:** DAY-115
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** primary key, foreign key, unique constraint, check constraint
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-089: add keys and constraints to the schema.
- **Independent challenge:** Explain what each constraint prevents.
- **Testing/debugging:** Test constraint violations.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-117 — Normalization and anomalies

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Normalise schemas and recognise update anomalies.
- **Specific learning outcomes:** Explain normal form in plain language and state where it is used; Apply functional dependency to a small, correct implementation; Complete the guided build: LAB-090: normalise an unnormalised dataset.; Diagnose failures in the testing task: Test the schema against anomaly scenarios.
- **Prerequisites:** DAY-116
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** normal form, functional dependency, update anomaly
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-090: normalise an unnormalised dataset.
- **Independent challenge:** Justify one deliberate denormalisation.
- **Testing/debugging:** Test the schema against anomaly scenarios.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-118 — SELECT, filtering and sorting

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Query data precisely with filtering and ordering.
- **Specific learning outcomes:** Explain SELECT in plain language and state where it is used; Apply WHERE to a small, correct implementation; Complete the guided build: LAB-091: answer business questions with queries.; Diagnose failures in the testing task: Test queries on boundary data.
- **Prerequisites:** DAY-117
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** SELECT, WHERE, ORDER BY, NULL handling
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-091: answer business questions with queries.
- **Independent challenge:** Handle NULL and empty results correctly.
- **Testing/debugging:** Test queries on boundary data.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-119 — Joins

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Combine tables correctly with each join type.
- **Specific learning outcomes:** Explain inner join in plain language and state where it is used; Apply left join to a small, correct implementation; Complete the guided build: LAB-092: write joins for orders and inventory.; Diagnose failures in the testing task: Test joins with missing and duplicate rows.
- **Prerequisites:** DAY-118
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** inner join, left join, self join
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-092: write joins for orders and inventory.
- **Independent challenge:** Explain a row-multiplication bug.
- **Testing/debugging:** Test joins with missing and duplicate rows.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-120 — Review and integration - SQL and relational database design

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-119
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** relation, entity, cardinality, ERD, primary key, foreign key, unique constraint, check constraint, normal form, functional dependency, update anomaly, SELECT, WHERE, ORDER BY, NULL handling, inner join, left join, self join
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-121 — Subqueries and CTEs

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Structure complex queries readably.
- **Specific learning outcomes:** Explain subquery in plain language and state where it is used; Apply CTE to a small, correct implementation; Complete the guided build: LAB-093: rewrite a nested query as a CTE.; Diagnose failures in the testing task: Test each CTE stage.
- **Prerequisites:** DAY-120
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** subquery, CTE, WITH clause
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-093: rewrite a nested query as a CTE.
- **Independent challenge:** Compare readability and correctness.
- **Testing/debugging:** Test each CTE stage.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-122 — Aggregation and window functions

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Summarise data and compute running values.
- **Specific learning outcomes:** Explain GROUP BY in plain language and state where it is used; Apply HAVING to a small, correct implementation; Complete the guided build: LAB-094: compute monthly totals and running balances.; Diagnose failures in the testing task: Test partitions and empty groups.
- **Prerequisites:** DAY-121
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** GROUP BY, HAVING, window function
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-094: compute monthly totals and running balances.
- **Independent challenge:** Explain the difference between GROUP BY and window functions.
- **Testing/debugging:** Test partitions and empty groups.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-123 — Views, materialised views and triggers

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Use database objects responsibly.
- **Specific learning outcomes:** Explain view in plain language and state where it is used; Apply materialised view to a small, correct implementation; Complete the guided build: LAB-095: create a reporting view and a safe trigger.; Diagnose failures in the testing task: Test view freshness and trigger outcomes.
- **Prerequisites:** DAY-122
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** view, materialised view, trigger
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-095: create a reporting view and a safe trigger.
- **Independent challenge:** Explain the risk of hidden trigger behaviour.
- **Testing/debugging:** Test view freshness and trigger outcomes.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-124 — Transactions and ACID basics

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Use transactions to protect multi-step changes.
- **Specific learning outcomes:** Explain transaction in plain language and state where it is used; Apply ACID to a small, correct implementation; Complete the guided build: LAB-096: wrap a transfer in a transaction.; Diagnose failures in the testing task: Test rollback and duplicate execution.
- **Prerequisites:** DAY-123
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** transaction, ACID, rollback
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-096: wrap a transfer in a transaction.
- **Independent challenge:** Explain what happens on failure mid-transaction.
- **Testing/debugging:** Test rollback and duplicate execution.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-125 — Domain modelling and business rules

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Encode domain concepts, invariants and state transitions.
- **Specific learning outcomes:** Explain entity in plain language and state where it is used; Apply value object to a small, correct implementation; Complete the guided build: LAB-097: model a booking or order domain with explicit invariants.; Diagnose failures in the testing task: Test rule enforcement at the database boundary.
- **Prerequisites:** DAY-124
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** entity, value object, aggregate, invariant, domain event
- **Concepts revisited:** relation, cardinality, ERD
- **Practical implementation:** LAB-097: model a booking or order domain with explicit invariants.
- **Independent challenge:** Reject an invalid state transition in SQL and in code.
- **Testing/debugging:** Test rule enforcement at the database boundary.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-126 — Review and integration - SQL and relational database design

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-125
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** subquery, CTE, WITH clause, GROUP BY, HAVING, window function, view, materialised view, trigger, transaction, ACID, rollback, entity, value object, aggregate, invariant, domain event
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-127 — Data governance foundations

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Assign ownership, classification and lifecycle rules.
- **Specific learning outcomes:** Explain ownership in plain language and state where it is used; Apply stewardship to a small, correct implementation; Complete the guided build: LAB-098: document ownership, classification, retention and lineage for a dataset.; Diagnose failures in the testing task: Verify the governance record matches the schema.
- **Prerequisites:** DAY-126
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** ownership, stewardship, classification, retention, lineage
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-098: document ownership, classification, retention and lineage for a dataset.
- **Independent challenge:** Find a field with no owner or retention rule.
- **Testing/debugging:** Verify the governance record matches the schema.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-128 — Financial domain schema

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Model accounts, journal entries and balanced postings.
- **Specific learning outcomes:** Explain chart of accounts in plain language and state where it is used; Apply journal to a small, correct implementation; Complete the guided build: LAB-099: design a ledger schema with balanced postings.; Diagnose failures in the testing task: Test the balance invariant with sample journals.
- **Prerequisites:** DAY-127
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** chart of accounts, journal, debit credit, posting, reconciliation
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-099: design a ledger schema with balanced postings.
- **Independent challenge:** Show how an unbalanced posting is rejected.
- **Testing/debugging:** Test the balance invariant with sample journals.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-129 — SQL integration and e-commerce schema

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Integrate SQL design into project schemas.
- **Specific learning outcomes:** Explain integration in plain language and state where it is used; Apply schema review to a small, correct implementation; Complete the guided build: LAB-100: produce the P-002/P-003/P-005 schema slice and review it.; Diagnose failures in the testing task: Run query and integrity checks on the slice.
- **Prerequisites:** DAY-128
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** integration, schema review, index planning
- **Concepts revisited:** relation, entity, cardinality
- **Practical implementation:** LAB-100: produce the P-002/P-003/P-005 schema slice and review it.
- **Independent challenge:** Review a peer schema for missing constraints.
- **Testing/debugging:** Run query and integrity checks on the slice.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-130 — Module gate - SQL and relational database design

- **Pathway:** core
- **Module:** M09 — SQL and relational database design
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-129
- **Mandatory disciplines:** D-002, D-003, D-007
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** relation, entity, cardinality, ERD, primary key, foreign key, unique constraint, check constraint, normal form, functional dependency, update anomaly, SELECT, WHERE, ORDER BY, NULL handling, inner join, left join, self join, subquery, CTE, WITH clause, GROUP BY, HAVING, window function, view, materialised view, trigger, transaction, ACID, rollback, value object, aggregate, invariant, domain event, ownership, stewardship, classification, retention, lineage, chart of accounts, journal, debit credit, posting, reconciliation, integration, schema review, index planning
- **Practical implementation:** Complete the M09 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-009
- **Related project(s):** P-002, P-003, P-005
- **Project milestone:** P-003:M-01, P-005:M-01
- **Focused study hours:** 5
- **Lesson type:** assessment

### M10 — PostgreSQL, SQLAlchemy and FastAPI (core)

#### DAY-131 — PostgreSQL setup and psql basics

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Operate PostgreSQL confidently from the shell.
- **Specific learning outcomes:** Explain psql in plain language and state where it is used; Apply database to a small, correct implementation; Complete the guided build: LAB-101: create a database, schema and role with least privilege.; Diagnose failures in the testing task: Test access with a restricted role.
- **Prerequisites:** DAY-130, DAY-041
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** psql, database, schema, role
- **Concepts revisited:** none
- **Practical implementation:** LAB-101: create a database, schema and role with least privilege.
- **Independent challenge:** Diagnose a connection or permission failure.
- **Testing/debugging:** Test access with a restricted role.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-132 — Review and integration - PostgreSQL, SQLAlchemy and FastAPI

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-131
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** psql, database, schema, role
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-133 — SQLAlchemy models and relationships

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Map relational tables to ORM models without hiding SQL.
- **Specific learning outcomes:** Explain model in plain language and state where it is used; Apply relationship to a small, correct implementation; Complete the guided build: LAB-102: map the commerce schema to SQLAlchemy models.; Diagnose failures in the testing task: Test relationship loading behaviour.
- **Prerequisites:** DAY-132
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** model, relationship, mapping
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-102: map the commerce schema to SQLAlchemy models.
- **Independent challenge:** Explain the SQL a relationship generates.
- **Testing/debugging:** Test relationship loading behaviour.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-134 — Sessions, unit of work and transactions

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Manage ORM sessions and transaction boundaries.
- **Specific learning outcomes:** Explain session in plain language and state where it is used; Apply unit of work to a small, correct implementation; Complete the guided build: LAB-103: implement a unit-of-work pattern.; Diagnose failures in the testing task: Test commit and rollback behaviour.
- **Prerequisites:** DAY-133
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** session, unit of work, transaction boundary
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-103: implement a unit-of-work pattern.
- **Independent challenge:** Fix a session leak or stale identity map.
- **Testing/debugging:** Test commit and rollback behaviour.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-135 — Alembic migrations

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Evolve schemas safely with migrations.
- **Specific learning outcomes:** Explain migration in plain language and state where it is used; Apply revision to a small, correct implementation; Complete the guided build: LAB-104: create and apply a migration.; Diagnose failures in the testing task: Test upgrade and downgrade on a copy.
- **Prerequisites:** DAY-134
- **Mandatory disciplines:** D-003, D-008, D-009, D-007
- **Concepts introduced:** migration, revision, upgrade and downgrade
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-104: create and apply a migration.
- **Independent challenge:** Plan a zero-downtime column addition.
- **Testing/debugging:** Test upgrade and downgrade on a copy.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-136 — FastAPI routing and Pydantic

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Build typed HTTP endpoints with Pydantic.
- **Specific learning outcomes:** Explain router in plain language and state where it is used; Apply Pydantic model to a small, correct implementation; Complete the guided build: LAB-105: build typed CRUD endpoints.; Diagnose failures in the testing task: Test success and validation failures.
- **Prerequisites:** DAY-135
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** router, Pydantic model, validation
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-105: build typed CRUD endpoints.
- **Independent challenge:** Reject invalid payloads with clear errors.
- **Testing/debugging:** Test success and validation failures.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-137 — CRUD endpoints

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Implement complete, consistent CRUD behaviour.
- **Specific learning outcomes:** Explain create read update delete in plain language and state where it is used; Apply resource to a small, correct implementation; Complete the guided build: LAB-106: implement CRUD for one resource.; Diagnose failures in the testing task: Test each operation and error code.
- **Prerequisites:** DAY-136
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** create read update delete, resource, status code
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-106: implement CRUD for one resource.
- **Independent challenge:** Handle not-found and conflict cases.
- **Testing/debugging:** Test each operation and error code.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-138 — Review and integration - PostgreSQL, SQLAlchemy and FastAPI

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-137
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** model, relationship, mapping, session, unit of work, transaction boundary, migration, revision, upgrade and downgrade, router, Pydantic model, validation, create read update delete, resource, status code
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-139 — Dependency injection and configuration

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Compose dependencies and configuration cleanly.
- **Specific learning outcomes:** Explain dependency injection in plain language and state where it is used; Apply settings to a small, correct implementation; Complete the guided build: LAB-107: inject a database session and settings.; Diagnose failures in the testing task: Test configuration override.
- **Prerequisites:** DAY-138
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** dependency injection, settings, environment variable
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-107: inject a database session and settings.
- **Independent challenge:** Avoid hidden global state.
- **Testing/debugging:** Test configuration override.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-140 — Validation, errors and status codes

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Return stable, machine-readable errors.
- **Specific learning outcomes:** Explain error schema in plain language and state where it is used; Apply status code to a small, correct implementation; Complete the guided build: LAB-108: add a consistent error schema.; Diagnose failures in the testing task: Test every error path.
- **Prerequisites:** DAY-139
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** error schema, status code, exception handler
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-108: add a consistent error schema.
- **Independent challenge:** Map domain errors to HTTP correctly.
- **Testing/debugging:** Test every error path.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-141 — Pagination, filtering and sorting

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Expose collection endpoints safely.
- **Specific learning outcomes:** Explain pagination in plain language and state where it is used; Apply filtering to a small, correct implementation; Complete the guided build: LAB-109: add pagination and filtering.; Diagnose failures in the testing task: Test page boundaries and invalid parameters.
- **Prerequisites:** DAY-140
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** pagination, filtering, sorting, limit offset
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-109: add pagination and filtering.
- **Independent challenge:** Prevent unbounded queries.
- **Testing/debugging:** Test page boundaries and invalid parameters.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-142 — API fundamentals and contracts

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Design request and response contracts before coding.
- **Specific learning outcomes:** Explain request schema in plain language and state where it is used; Apply response schema to a small, correct implementation; Complete the guided build: LAB-110: write an OpenAPI contract for an endpoint.; Diagnose failures in the testing task: Validate requests against the schema.
- **Prerequisites:** DAY-141
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** request schema, response schema, OpenAPI
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-110: write an OpenAPI contract for an endpoint.
- **Independent challenge:** Find a breaking change in a proposed contract.
- **Testing/debugging:** Validate requests against the schema.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-143 — Accounting-safe decimal money

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Persist and compute money without precision loss.
- **Specific learning outcomes:** Explain NUMERIC in plain language and state where it is used; Apply Decimal to a small, correct implementation; Complete the guided build: LAB-111: store and compute money with NUMERIC and Decimal.; Diagnose failures in the testing task: Test rounding and currency cases.
- **Prerequisites:** DAY-142
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** NUMERIC, Decimal, currency scale, rounding
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-111: store and compute money with NUMERIC and Decimal.
- **Independent challenge:** Show why float columns corrupt money totals.
- **Testing/debugging:** Test rounding and currency cases.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-144 — Review and integration - PostgreSQL, SQLAlchemy and FastAPI

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-143
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** dependency injection, settings, environment variable, error schema, status code, exception handler, pagination, filtering, sorting, limit offset, request schema, response schema, OpenAPI, NUMERIC, Decimal, currency scale, rounding
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-145 — Idempotent posting and auditability

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Make money movements idempotent and auditable.
- **Specific learning outcomes:** Explain idempotency key in plain language and state where it is used; Apply audit log to a small, correct implementation; Complete the guided build: LAB-112: implement idempotent posting with an audit trail.; Diagnose failures in the testing task: Test duplicate and concurrent requests.
- **Prerequisites:** DAY-144
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** idempotency key, audit log, immutable entry
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-112: implement idempotent posting with an audit trail.
- **Independent challenge:** Replay a duplicate request and prove no double posting.
- **Testing/debugging:** Test duplicate and concurrent requests.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-146 — Privacy-aware data access and retention

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Implement access, retention and deletion rules.
- **Specific learning outcomes:** Explain data minimisation in plain language and state where it is used; Apply retention job to a small, correct implementation; Complete the guided build: LAB-113: add retention and deletion controls to a table.; Diagnose failures in the testing task: Test deletion and access rules.
- **Prerequisites:** DAY-145
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** data minimisation, retention job, deletion, access control
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-113: add retention and deletion controls to a table.
- **Independent challenge:** Propagate deletion to a derived store.
- **Testing/debugging:** Test deletion and access rules.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-147 — Authentication: hashing, sessions and cookies

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Implement secure authentication basics.
- **Specific learning outcomes:** Explain password hashing in plain language and state where it is used; Apply session to a small, correct implementation; Complete the guided build: LAB-114: implement login with hashed passwords and secure cookies.; Diagnose failures in the testing task: Test cookie flags and logout.
- **Prerequisites:** DAY-146
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** password hashing, session, cookie, secure flag
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-114: implement login with hashed passwords and secure cookies.
- **Independent challenge:** Explain session fixation and how to prevent it.
- **Testing/debugging:** Test cookie flags and logout.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-148 — Authorization, RBAC and tenant basics

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Enforce authorization on the server.
- **Specific learning outcomes:** Explain role in plain language and state where it is used; Apply permission to a small, correct implementation; Complete the guided build: LAB-115: add role and tenant checks to endpoints.; Diagnose failures in the testing task: Run negative authorization tests.
- **Prerequisites:** DAY-147
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** role, permission, tenant, server-side check
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-115: add role and tenant checks to endpoints.
- **Independent challenge:** Test that a user cannot access another tenant.
- **Testing/debugging:** Run negative authorization tests.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-149 — Async SQLAlchemy and pooling

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Use async database access and connection pooling.
- **Specific learning outcomes:** Explain AsyncSession in plain language and state where it is used; Apply connection pool to a small, correct implementation; Complete the guided build: LAB-116: convert an endpoint to async with a pool.; Diagnose failures in the testing task: Test under concurrent requests.
- **Prerequisites:** DAY-148
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** AsyncSession, connection pool, pool exhaustion
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-116: convert an endpoint to async with a pool.
- **Independent challenge:** Diagnose pool exhaustion.
- **Testing/debugging:** Test under concurrent requests.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-150 — Review and integration - PostgreSQL, SQLAlchemy and FastAPI

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-149
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** idempotency key, audit log, immutable entry, data minimisation, retention job, deletion, access control, password hashing, session, cookie, secure flag, role, permission, tenant, server-side check, AsyncSession, connection pool, pool exhaustion
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-151 — Typed API and money-safe persistence integration

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Integrate the module into a coherent backend slice.
- **Specific learning outcomes:** Explain integration in plain language and state where it is used; Apply contract review to a small, correct implementation; Complete the guided build: LAB-117: integrate P-002 backend endpoints with money-safe persistence and review the contract.; Diagnose failures in the testing task: Run backend tests and fix a regression.
- **Prerequisites:** DAY-150
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** integration, contract review, data integrity
- **Concepts revisited:** psql, database, schema
- **Practical implementation:** LAB-117: integrate P-002 backend endpoints with money-safe persistence and review the contract.
- **Independent challenge:** Review the slice for a missing validation or authorization rule.
- **Testing/debugging:** Run backend tests and fix a regression.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-152 — Module gate - PostgreSQL, SQLAlchemy and FastAPI

- **Pathway:** core
- **Module:** M10 — PostgreSQL, SQLAlchemy and FastAPI
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-151
- **Mandatory disciplines:** D-003, D-008, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** psql, database, schema, role, model, relationship, mapping, session, unit of work, transaction boundary, migration, revision, upgrade and downgrade, router, Pydantic model, validation, create read update delete, resource, status code, dependency injection, settings, environment variable, error schema, exception handler, pagination, filtering, sorting, limit offset, request schema, response schema, OpenAPI, NUMERIC, Decimal, currency scale, rounding, idempotency key, audit log, immutable entry, data minimisation, retention job, deletion, access control, password hashing, cookie, secure flag, permission, tenant, server-side check, AsyncSession, connection pool, pool exhaustion, integration, contract review, data integrity
- **Practical implementation:** Complete the M10 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-010
- **Related project(s):** P-002, P-003, P-004, P-005
- **Project milestone:** P-002:M-02
- **Focused study hours:** 5
- **Lesson type:** assessment

### M11 — Software architecture and professional API engineering (core)

#### DAY-153 — Product discovery and requirements

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Turn stakeholder evidence into requirements.
- **Specific learning outcomes:** Explain stakeholder in plain language and state where it is used; Apply problem statement to a small, correct implementation; Complete the guided build: LAB-118: write a problem statement and workflow map for a product slice.; Diagnose failures in the testing task: Check each requirement against evidence.
- **Prerequisites:** DAY-152
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** stakeholder, problem statement, workflow, acceptance criterion
- **Concepts revisited:** none
- **Practical implementation:** LAB-118: write a problem statement and workflow map for a product slice.
- **Independent challenge:** Challenge a requirement that lacks user evidence.
- **Testing/debugging:** Check each requirement against evidence.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-154 — User stories, acceptance criteria and NFRs

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Write testable stories and non-functional requirements.
- **Specific learning outcomes:** Explain user story in plain language and state where it is used; Apply acceptance criterion to a small, correct implementation; Complete the guided build: LAB-119: write stories and acceptance criteria for P-004.; Diagnose failures in the testing task: Map each criterion to a future test.
- **Prerequisites:** DAY-153
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** user story, acceptance criterion, non-functional requirement
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-119: write stories and acceptance criteria for P-004.
- **Independent challenge:** Rewrite a vague requirement into a testable one.
- **Testing/debugging:** Map each criterion to a future test.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-155 — Domain services and rule boundaries

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Place business rules in explicit domain services.
- **Specific learning outcomes:** Explain domain service in plain language and state where it is used; Apply business rule boundary to a small, correct implementation; Complete the guided build: LAB-120: extract a business rule into a domain service.; Diagnose failures in the testing task: Test the service in isolation.
- **Prerequisites:** DAY-154
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** domain service, business rule boundary, invariant
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-120: extract a business rule into a domain service.
- **Independent challenge:** Decide where a rule belongs and justify it.
- **Testing/debugging:** Test the service in isolation.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-156 — Review and integration - Software architecture and professional API engineering

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-155
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** stakeholder, problem statement, workflow, acceptance criterion, user story, non-functional requirement, domain service, business rule boundary, invariant
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-157 — Layering and modular monolith

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Structure a modular monolith with clear layers.
- **Specific learning outcomes:** Explain layer in plain language and state where it is used; Apply module boundary to a small, correct implementation; Complete the guided build: LAB-121: reorganise a codebase into layers.; Diagnose failures in the testing task: Test that boundaries hold.
- **Prerequisites:** DAY-156
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** layer, module boundary, dependency direction
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-121: reorganise a codebase into layers.
- **Independent challenge:** Detect a layering violation.
- **Testing/debugging:** Test that boundaries hold.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-158 — API contract-first design

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Design OpenAPI contracts before implementation.
- **Specific learning outcomes:** Explain OpenAPI-first in plain language and state where it is used; Apply contract to a small, correct implementation; Complete the guided build: LAB-122: write an OpenAPI contract and generate a client stub.; Diagnose failures in the testing task: Validate implementation against the contract.
- **Prerequisites:** DAY-157
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** OpenAPI-first, contract, schema versioning
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-122: write an OpenAPI contract and generate a client stub.
- **Independent challenge:** Review a contract for compatibility risk.
- **Testing/debugging:** Validate implementation against the contract.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-159 — Error semantics and versioning

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Design stable errors and compatible versions.
- **Specific learning outcomes:** Explain error semantics in plain language and state where it is used; Apply versioning to a small, correct implementation; Complete the guided build: LAB-123: add a versioning and deprecation policy.; Diagnose failures in the testing task: Test an incompatible change is detected.
- **Prerequisites:** DAY-158
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** error semantics, versioning, deprecation
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-123: add a versioning and deprecation policy.
- **Independent challenge:** Plan a backward-compatible change.
- **Testing/debugging:** Test an incompatible change is detected.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-160 — Pagination, idempotency and limits

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Harden collection and mutation endpoints.
- **Specific learning outcomes:** Explain pagination in plain language and state where it is used; Apply idempotency key to a small, correct implementation; Complete the guided build: LAB-124: add idempotency and limits to an endpoint.; Diagnose failures in the testing task: Test retries and limits.
- **Prerequisites:** DAY-159
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** pagination, idempotency key, rate limit
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-124: add idempotency and limits to an endpoint.
- **Independent challenge:** Explain a duplicate-charge scenario.
- **Testing/debugging:** Test retries and limits.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-161 — Architecture decision records

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Record consequential design decisions.
- **Specific learning outcomes:** Explain ADR in plain language and state where it is used; Apply trade-off to a small, correct implementation; Complete the guided build: LAB-125: write two ADRs for the slice.; Diagnose failures in the testing task: Check decisions match the code.
- **Prerequisites:** DAY-160
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** ADR, trade-off, decision record
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-125: write two ADRs for the slice.
- **Independent challenge:** Review an ADR for missing alternatives.
- **Testing/debugging:** Check decisions match the code.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-162 — Review and integration - Software architecture and professional API engineering

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-161
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** layer, module boundary, dependency direction, OpenAPI-first, contract, schema versioning, error semantics, versioning, deprecation, pagination, idempotency key, rate limit, ADR, trade-off, decision record
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-163 — Auth, authorization and tenant isolation design

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Design identity and isolation boundaries.
- **Specific learning outcomes:** Explain identity in plain language and state where it is used; Apply RBAC to a small, correct implementation; Complete the guided build: LAB-126: design tenant isolation for P-004.; Diagnose failures in the testing task: Test the design against negative cases.
- **Prerequisites:** DAY-162
- **Mandatory disciplines:** D-001, D-002, D-009, D-008
- **Concepts introduced:** identity, RBAC, tenant isolation, RLS concept
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-126: design tenant isolation for P-004.
- **Independent challenge:** Identify a cross-tenant leak path.
- **Testing/debugging:** Test the design against negative cases.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-164 — Requirements-to-test traceability

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Trace requirements through design to tests.
- **Specific learning outcomes:** Explain traceability matrix in plain language and state where it is used; Apply acceptance test to a small, correct implementation; Complete the guided build: LAB-127: build a traceability matrix for the slice.; Diagnose failures in the testing task: Verify the matrix matches the implementation.
- **Prerequisites:** DAY-163
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** traceability matrix, acceptance test, outcome metric
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-127: build a traceability matrix for the slice.
- **Independent challenge:** Find a requirement with no test.
- **Testing/debugging:** Verify the matrix matches the implementation.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-165 — Architecture integration and project milestone

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Integrate architecture decisions into P-004.
- **Specific learning outcomes:** Explain integration in plain language and state where it is used; Apply boundary review to a small, correct implementation; Complete the guided build: LAB-128: integrate P-004 boundaries and contracts and review them.; Diagnose failures in the testing task: Run architecture and contract checks.
- **Prerequisites:** DAY-164
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** integration, boundary review, ADR review
- **Concepts revisited:** stakeholder, problem statement, workflow
- **Practical implementation:** LAB-128: integrate P-004 boundaries and contracts and review them.
- **Independent challenge:** Defend one boundary decision with evidence.
- **Testing/debugging:** Run architecture and contract checks.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-166 — Module gate - Software architecture and professional API engineering

- **Pathway:** core
- **Module:** M11 — Software architecture and professional API engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-165
- **Mandatory disciplines:** D-001, D-002, D-009
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** stakeholder, problem statement, workflow, acceptance criterion, user story, non-functional requirement, domain service, business rule boundary, invariant, layer, module boundary, dependency direction, OpenAPI-first, contract, schema versioning, error semantics, versioning, deprecation, pagination, idempotency key, rate limit, ADR, trade-off, decision record, identity, RBAC, tenant isolation, RLS concept, traceability matrix, acceptance test, outcome metric, integration, boundary review, ADR review
- **Practical implementation:** Complete the M11 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-011
- **Related project(s):** P-002, P-003, P-004
- **Project milestone:** P-004:M-01
- **Focused study hours:** 5
- **Lesson type:** assessment

### M12 — Testing, security and quality engineering (core)

#### DAY-167 — pytest strategy: unit, integration and E2E

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Choose the right test level for each risk.
- **Specific learning outcomes:** Explain test pyramid in plain language and state where it is used; Apply unit test to a small, correct implementation; Complete the guided build: LAB-129: design a test strategy for a service.; Diagnose failures in the testing task: Run the suite and interpret coverage gaps.
- **Prerequisites:** DAY-166
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** test pyramid, unit test, integration test, end-to-end test
- **Concepts revisited:** none
- **Practical implementation:** LAB-129: design a test strategy for a service.
- **Independent challenge:** Explain why a test is at the wrong level.
- **Testing/debugging:** Run the suite and interpret coverage gaps.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-168 — Review and integration - Testing, security and quality engineering

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-167
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** test pyramid, unit test, integration test, end-to-end test
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-169 — Testcontainers and database tests

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Test against real dependencies safely.
- **Specific learning outcomes:** Explain Testcontainers in plain language and state where it is used; Apply fixture to a small, correct implementation; Complete the guided build: LAB-130: run integration tests against a containerised PostgreSQL.; Diagnose failures in the testing task: Test isolation and cleanup.
- **Prerequisites:** DAY-168
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** Testcontainers, fixture, database test
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-130: run integration tests against a containerised PostgreSQL.
- **Independent challenge:** Diagnose a flaky database test.
- **Testing/debugging:** Test isolation and cleanup.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-170 — Property-based testing

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Find edge cases with generated inputs.
- **Specific learning outcomes:** Explain property-based test in plain language and state where it is used; Apply Hypothesis to a small, correct implementation; Complete the guided build: LAB-131: write property tests for a money calculation.; Diagnose failures in the testing task: Test invariants across generated data.
- **Prerequisites:** DAY-169
- **Mandatory disciplines:** D-008, D-010, D-012, D-003
- **Concepts introduced:** property-based test, Hypothesis, shrinking
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-131: write property tests for a money calculation.
- **Independent challenge:** Explain a shrunk failing example.
- **Testing/debugging:** Test invariants across generated data.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-171 — Schema-driven API testing

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Explore and test APIs from their schema.
- **Specific learning outcomes:** Explain Schemathesis in plain language and state where it is used; Apply schema fuzzing to a small, correct implementation; Complete the guided build: LAB-132: run schema-driven tests against the API.; Diagnose failures in the testing task: Test invalid and boundary requests.
- **Prerequisites:** DAY-170
- **Mandatory disciplines:** D-008, D-010, D-012, D-009
- **Concepts introduced:** Schemathesis, schema fuzzing, API test
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-132: run schema-driven tests against the API.
- **Independent challenge:** Interpret a contract violation.
- **Testing/debugging:** Test invalid and boundary requests.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-172 — Security fundamentals and OWASP

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Recognise and prevent common web risks.
- **Specific learning outcomes:** Explain OWASP in plain language and state where it is used; Apply injection to a small, correct implementation; Complete the guided build: LAB-133: identify and fix an injected vulnerability in a sandbox app.; Diagnose failures in the testing task: Test the fix with negative cases.
- **Prerequisites:** DAY-171
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** OWASP, injection, XSS, SSRF
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-133: identify and fix an injected vulnerability in a sandbox app.
- **Independent challenge:** Explain the exploit and the fix.
- **Testing/debugging:** Test the fix with negative cases.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-173 — Threat modelling

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Model threats before shipping.
- **Specific learning outcomes:** Explain STRIDE in plain language and state where it is used; Apply trust boundary to a small, correct implementation; Complete the guided build: LAB-134: produce a STRIDE threat model for a service.; Diagnose failures in the testing task: Check each mitigation is testable.
- **Prerequisites:** DAY-172
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** STRIDE, trust boundary, threat model
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-134: produce a STRIDE threat model for a service.
- **Independent challenge:** Prioritise threats by impact and likelihood.
- **Testing/debugging:** Check each mitigation is testable.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-174 — Review and integration - Testing, security and quality engineering

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-173
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** Testcontainers, fixture, database test, property-based test, Hypothesis, shrinking, Schemathesis, schema fuzzing, API test, OWASP, injection, XSS, SSRF, STRIDE, trust boundary, threat model
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-175 — Auth and session security

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Harden authentication and sessions.
- **Specific learning outcomes:** Explain CSRF in plain language and state where it is used; Apply session fixation to a small, correct implementation; Complete the guided build: LAB-135: harden login and session handling.; Diagnose failures in the testing task: Test CSRF, fixation and cookie flags.
- **Prerequisites:** DAY-174
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** CSRF, session fixation, secure cookie, rate limit
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-135: harden login and session handling.
- **Independent challenge:** Demonstrate a CSRF defence.
- **Testing/debugging:** Test CSRF, fixation and cookie flags.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-176 — Contract and consumer-driven testing

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Verify provider behaviour against consumer expectations.
- **Specific learning outcomes:** Explain consumer contract in plain language and state where it is used; Apply provider verification to a small, correct implementation; Complete the guided build: LAB-136: write a consumer contract and provider verification in CI.; Diagnose failures in the testing task: Test compatible and incompatible changes.
- **Prerequisites:** DAY-175
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** consumer contract, provider verification, compatibility
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-136: write a consumer contract and provider verification in CI.
- **Independent challenge:** Introduce a breaking change and show the contract fails.
- **Testing/debugging:** Test compatible and incompatible changes.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-177 — Privacy engineering

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Implement privacy requirements across stores and logs.
- **Specific learning outcomes:** Explain data inventory in plain language and state where it is used; Apply purpose limitation to a small, correct implementation; Complete the guided build: LAB-137: implement and verify deletion across a primary and derived store.; Diagnose failures in the testing task: Test export, deletion and access controls.
- **Prerequisites:** DAY-176
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** data inventory, purpose limitation, deletion propagation, privacy threat model
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-137: implement and verify deletion across a primary and derived store.
- **Independent challenge:** Find personal data leaking into logs or traces.
- **Testing/debugging:** Test export, deletion and access controls.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-178 — Supply chain: SBOM and scanning

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Secure the build path from source to artifact.
- **Specific learning outcomes:** Explain lockfile in plain language and state where it is used; Apply dependency scan to a small, correct implementation; Complete the guided build: LAB-138: generate an SBOM and run dependency and secret scans.; Diagnose failures in the testing task: Test that a policy failure blocks the build.
- **Prerequisites:** DAY-177
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** lockfile, dependency scan, SBOM, artifact signing
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-138: generate an SBOM and run dependency and secret scans.
- **Independent challenge:** Explain how a compromised dependency would be detected.
- **Testing/debugging:** Test that a policy failure blocks the build.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-179 — Quality gate integration and project milestones

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Integrate tests and security into project gates.
- **Specific learning outcomes:** Explain quality gate in plain language and state where it is used; Apply regression suite to a small, correct implementation; Complete the guided build: LAB-139: wire the project test and security gates into CI.; Diagnose failures in the testing task: Run the gate and fix a failure.
- **Prerequisites:** DAY-178
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** quality gate, regression suite, release checklist
- **Concepts revisited:** test pyramid, unit test, integration test
- **Practical implementation:** LAB-139: wire the project test and security gates into CI.
- **Independent challenge:** Review the gate for a missing critical check.
- **Testing/debugging:** Run the gate and fix a failure.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-180 — Module gate - Testing, security and quality engineering

- **Pathway:** core
- **Module:** M12 — Testing, security and quality engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-179
- **Mandatory disciplines:** D-008, D-010, D-012
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** test pyramid, unit test, integration test, end-to-end test, Testcontainers, fixture, database test, property-based test, Hypothesis, shrinking, Schemathesis, schema fuzzing, API test, OWASP, injection, XSS, SSRF, STRIDE, trust boundary, threat model, CSRF, session fixation, secure cookie, rate limit, consumer contract, provider verification, compatibility, data inventory, purpose limitation, deletion propagation, privacy threat model, lockfile, dependency scan, SBOM, artifact signing, quality gate, regression suite, release checklist
- **Practical implementation:** Complete the M12 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-012
- **Related project(s):** P-002, P-003, P-004, P-005, P-009
- **Project milestone:** P-002:M-03, P-003:M-02, P-009:M-01
- **Focused study hours:** 5
- **Lesson type:** assessment

### M13 — Advanced database and performance engineering (core)

#### DAY-181 — B-tree indexes and access paths

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Choose indexes based on access paths.
- **Specific learning outcomes:** Explain B-tree in plain language and state where it is used; Apply index scan to a small, correct implementation; Complete the guided build: LAB-140: add an index and compare query plans.; Diagnose failures in the testing task: Test plans with and without the index.
- **Prerequisites:** DAY-180
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** B-tree, index scan, sequential scan
- **Concepts revisited:** none
- **Practical implementation:** LAB-140: add an index and compare query plans.
- **Independent challenge:** Explain when an index is ignored.
- **Testing/debugging:** Test plans with and without the index.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** P-004:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-182 — GIN, BRIN and advanced indexes

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Use specialised indexes appropriately.
- **Specific learning outcomes:** Explain GIN in plain language and state where it is used; Apply BRIN to a small, correct implementation; Complete the guided build: LAB-141: choose an index type for a search workload.; Diagnose failures in the testing task: Test index effectiveness with EXPLAIN.
- **Prerequisites:** DAY-181
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** GIN, BRIN, composite index, partial index, covering index
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-141: choose an index type for a search workload.
- **Independent challenge:** Justify a partial or covering index.
- **Testing/debugging:** Test index effectiveness with EXPLAIN.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** P-005:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-183 — EXPLAIN and query plans

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Read query plans and find bottlenecks.
- **Specific learning outcomes:** Explain EXPLAIN in plain language and state where it is used; Apply ANALYZE to a small, correct implementation; Complete the guided build: LAB-142: diagnose a slow query from its plan.; Diagnose failures in the testing task: Verify a query improvement.
- **Prerequisites:** DAY-182
- **Mandatory disciplines:** D-003, D-007, D-008, D-006
- **Concepts introduced:** EXPLAIN, ANALYZE, query plan, cost estimate
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-142: diagnose a slow query from its plan.
- **Independent challenge:** Explain the difference between estimated and actual rows.
- **Testing/debugging:** Verify a query improvement.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** P-010:M-01
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-184 — Planner statistics and selectivity

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Understand how the planner estimates selectivity.
- **Specific learning outcomes:** Explain statistics in plain language and state where it is used; Apply selectivity to a small, correct implementation; Complete the guided build: LAB-143: refresh statistics and observe plan changes.; Diagnose failures in the testing task: Test after ANALYZE.
- **Prerequisites:** DAY-183
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** statistics, selectivity, ANALYZE
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-143: refresh statistics and observe plan changes.
- **Independent challenge:** Explain a bad estimate caused by stale statistics.
- **Testing/debugging:** Test after ANALYZE.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-185 — MVCC and visibility

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Reason about concurrent visibility of rows.
- **Specific learning outcomes:** Explain MVCC in plain language and state where it is used; Apply snapshot to a small, correct implementation; Complete the guided build: LAB-144: observe MVCC behaviour with two sessions.; Diagnose failures in the testing task: Test isolation with concurrent transactions.
- **Prerequisites:** DAY-184
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** MVCC, snapshot, visibility
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-144: observe MVCC behaviour with two sessions.
- **Independent challenge:** Explain why a row is visible or invisible.
- **Testing/debugging:** Test isolation with concurrent transactions.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-186 — Review and integration - Advanced database and performance engineering

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-185
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** B-tree, index scan, sequential scan, GIN, BRIN, composite index, partial index, covering index, EXPLAIN, ANALYZE, query plan, cost estimate, statistics, selectivity, MVCC, snapshot, visibility
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-187 — WAL, checkpoints and durability

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Understand durability and recovery mechanics.
- **Specific learning outcomes:** Explain WAL in plain language and state where it is used; Apply checkpoint to a small, correct implementation; Complete the guided build: LAB-145: inspect WAL and checkpoint behaviour.; Diagnose failures in the testing task: Test recovery on a disposable copy.
- **Prerequisites:** DAY-186
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** WAL, checkpoint, durability
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-145: inspect WAL and checkpoint behaviour.
- **Independent challenge:** Explain what survives a crash.
- **Testing/debugging:** Test recovery on a disposable copy.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-188 — Vacuum and autovacuum

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Manage bloat and maintenance.
- **Specific learning outcomes:** Explain vacuum in plain language and state where it is used; Apply autovacuum to a small, correct implementation; Complete the guided build: LAB-146: observe bloat and run vacuum.; Diagnose failures in the testing task: Test autovacuum settings on a copy.
- **Prerequisites:** DAY-187
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** vacuum, autovacuum, bloat
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-146: observe bloat and run vacuum.
- **Independent challenge:** Explain a bloat-related performance issue.
- **Testing/debugging:** Test autovacuum settings on a copy.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-189 — Row locks, deadlocks and isolation

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Diagnose locking and deadlock problems.
- **Specific learning outcomes:** Explain row lock in plain language and state where it is used; Apply deadlock to a small, correct implementation; Complete the guided build: LAB-147: reproduce and resolve a deadlock.; Diagnose failures in the testing task: Test lock ordering fixes.
- **Prerequisites:** DAY-188
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** row lock, deadlock, isolation level
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-147: reproduce and resolve a deadlock.
- **Independent challenge:** Explain the deadlock report.
- **Testing/debugging:** Test lock ordering fixes.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-190 — Transactions under concurrency

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Protect invariants under concurrent writes.
- **Specific learning outcomes:** Explain concurrency in plain language and state where it is used; Apply serialisation to a small, correct implementation; Complete the guided build: LAB-148: write a concurrency test for a transfer.; Diagnose failures in the testing task: Test with parallel clients.
- **Prerequisites:** DAY-189
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** concurrency, serialisation, constraint
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-148: write a concurrency test for a transfer.
- **Independent challenge:** Show an invariant that holds under load.
- **Testing/debugging:** Test with parallel clients.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-191 — Backups, restore drills and PITR

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Plan and verify recovery.
- **Specific learning outcomes:** Explain backup in plain language and state where it is used; Apply restore drill to a small, correct implementation; Complete the guided build: LAB-149: take a backup and restore it to a target time.; Diagnose failures in the testing task: Run a restore drill and record results.
- **Prerequisites:** DAY-190
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** backup, restore drill, PITR, RPO RTO
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-149: take a backup and restore it to a target time.
- **Independent challenge:** State the recovery point and time achieved.
- **Testing/debugging:** Run a restore drill and record results.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-192 — Review and integration - Advanced database and performance engineering

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-191
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** WAL, checkpoint, durability, vacuum, autovacuum, bloat, row lock, deadlock, isolation level, concurrency, serialisation, constraint, backup, restore drill, PITR, RPO RTO
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-193 — Governance in the database lifecycle

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Apply ownership and lineage to database change.
- **Specific learning outcomes:** Explain data lineage in plain language and state where it is used; Apply change history to a small, correct implementation; Complete the guided build: LAB-150: record lineage and change history for a migrated table.; Diagnose failures in the testing task: Verify the governance record after migration.
- **Prerequisites:** DAY-192
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** data lineage, change history, stewardship
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-150: record lineage and change history for a migrated table.
- **Independent challenge:** Find a lineage gap.
- **Testing/debugging:** Verify the governance record after migration.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-194 — Privacy-preserving logs and analytics

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Keep sensitive data out of logs and analytics.
- **Specific learning outcomes:** Explain redaction in plain language and state where it is used; Apply aggregation to a small, correct implementation; Complete the guided build: LAB-151: redact sensitive fields in logs and analytics.; Diagnose failures in the testing task: Test redaction and aggregation.
- **Prerequisites:** DAY-193
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** redaction, aggregation, privacy in logs
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-151: redact sensitive fields in logs and analytics.
- **Independent challenge:** Find a leak through a query or log.
- **Testing/debugging:** Test redaction and aggregation.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-195 — Financial integrity and capacity review

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Verify money invariants and review performance.
- **Specific learning outcomes:** Explain financial invariant in plain language and state where it is used; Apply reconciliation to a small, correct implementation; Complete the guided build: LAB-152: run ledger reconciliation and a capacity review.; Diagnose failures in the testing task: Test reconciliation and load behaviour.
- **Prerequisites:** DAY-194
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** financial invariant, reconciliation, capacity
- **Concepts revisited:** B-tree, index scan, sequential scan
- **Practical implementation:** LAB-152: run ledger reconciliation and a capacity review.
- **Independent challenge:** Explain how a concurrent transfer could break a naive design.
- **Testing/debugging:** Test reconciliation and load behaviour.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-196 — Module gate - Advanced database and performance engineering

- **Pathway:** core
- **Module:** M13 — Advanced database and performance engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-195
- **Mandatory disciplines:** D-003, D-007, D-008
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** B-tree, index scan, sequential scan, GIN, BRIN, composite index, partial index, covering index, EXPLAIN, ANALYZE, query plan, cost estimate, statistics, selectivity, MVCC, snapshot, visibility, WAL, checkpoint, durability, vacuum, autovacuum, bloat, row lock, deadlock, isolation level, concurrency, serialisation, constraint, backup, restore drill, PITR, RPO RTO, data lineage, change history, stewardship, redaction, aggregation, privacy in logs, financial invariant, reconciliation, capacity
- **Practical implementation:** Complete the M13 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-013
- **Related project(s):** P-002, P-003, P-004, P-005, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M14 — Async, messaging and distributed systems (core)

#### DAY-197 — Async Python and the event loop

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Write correct asynchronous Python.
- **Specific learning outcomes:** Explain async def in plain language and state where it is used; Apply await to a small, correct implementation; Complete the guided build: LAB-153: convert sequential I/O to async.; Diagnose failures in the testing task: Test concurrent requests.
- **Prerequisites:** DAY-196, DAY-152
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** async def, await, event loop
- **Concepts revisited:** none
- **Practical implementation:** LAB-153: convert sequential I/O to async.
- **Independent challenge:** Explain blocking the event loop.
- **Testing/debugging:** Test concurrent requests.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-198 — Review and integration - Async, messaging and distributed systems

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-197
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-199 — Async database and HTTP clients

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Use async database and HTTP access safely.
- **Specific learning outcomes:** Explain AsyncSession in plain language and state where it is used; Apply HTTPX to a small, correct implementation; Complete the guided build: LAB-154: parallelise independent async calls.; Diagnose failures in the testing task: Test timeouts and retries.
- **Prerequisites:** DAY-198
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** AsyncSession, HTTPX, connection reuse
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-154: parallelise independent async calls.
- **Independent challenge:** Handle partial failure correctly.
- **Testing/debugging:** Test timeouts and retries.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-200 — Cancellation, timeouts and backpressure

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Bound work and react to cancellation.
- **Specific learning outcomes:** Explain cancellation in plain language and state where it is used; Apply timeout to a small, correct implementation; Complete the guided build: LAB-155: add timeouts and cancellation to a workflow.; Diagnose failures in the testing task: Test slow and cancelled work.
- **Prerequisites:** DAY-199
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** cancellation, timeout, backpressure
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-155: add timeouts and cancellation to a workflow.
- **Independent challenge:** Prevent unbounded queuing.
- **Testing/debugging:** Test slow and cancelled work.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-201 — Redis caching and invalidation

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Cache with correct TTL and invalidation semantics.
- **Specific learning outcomes:** Explain Redis in plain language and state where it is used; Apply TTL to a small, correct implementation; Complete the guided build: LAB-156: add a cache with TTL and invalidation.; Diagnose failures in the testing task: Test invalidation and eviction.
- **Prerequisites:** DAY-200
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** Redis, TTL, cache invalidation
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-156: add a cache with TTL and invalidation.
- **Independent challenge:** Diagnose a stale cache bug.
- **Testing/debugging:** Test invalidation and eviction.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-202 — Rate limiting and coordination

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Coordinate shared limits across instances.
- **Specific learning outcomes:** Explain rate limit in plain language and state where it is used; Apply atomic counter to a small, correct implementation; Complete the guided build: LAB-157: implement a distributed rate limit.; Diagnose failures in the testing task: Test under concurrency.
- **Prerequisites:** DAY-201
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** rate limit, atomic counter, lua script concept
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-157: implement a distributed rate limit.
- **Independent challenge:** Explain a race in a naive counter.
- **Testing/debugging:** Test under concurrency.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-203 — Celery and background jobs

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Run background work reliably.
- **Specific learning outcomes:** Explain Celery in plain language and state where it is used; Apply task queue to a small, correct implementation; Complete the guided build: LAB-158: move slow work to a background task.; Diagnose failures in the testing task: Test retries and visibility.
- **Prerequisites:** DAY-202
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** Celery, task queue, worker
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-158: move slow work to a background task.
- **Independent challenge:** Explain what happens if a worker dies.
- **Testing/debugging:** Test retries and visibility.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-204 — Review and integration - Async, messaging and distributed systems

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-203
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** AsyncSession, HTTPX, connection reuse, cancellation, timeout, backpressure, Redis, TTL, cache invalidation, rate limit, atomic counter, lua script concept, Celery, task queue, worker
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-205 — Retries, idempotency and DLQ

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Make retried work safe.
- **Specific learning outcomes:** Explain retry in plain language and state where it is used; Apply idempotency to a small, correct implementation; Complete the guided build: LAB-159: add idempotent retries and a DLQ.; Diagnose failures in the testing task: Test retry storms and DLQ handling.
- **Prerequisites:** DAY-204
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** retry, idempotency, dead letter queue
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-159: add idempotent retries and a DLQ.
- **Independent challenge:** Explain a duplicate side effect.
- **Testing/debugging:** Test retry storms and DLQ handling.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-206 — Messaging and delivery semantics

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Reason about brokers and delivery guarantees.
- **Specific learning outcomes:** Explain RabbitMQ in plain language and state where it is used; Apply Kafka concept to a small, correct implementation; Complete the guided build: LAB-160: model at-least-once delivery for a consumer.; Diagnose failures in the testing task: Test duplicate delivery handling.
- **Prerequisites:** DAY-205
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** RabbitMQ, Kafka concept, at-least-once, ordering
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-160: model at-least-once delivery for a consumer.
- **Independent challenge:** Explain ordering and duplicate risks.
- **Testing/debugging:** Test duplicate delivery handling.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-207 — Outbox and inbox patterns

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Publish events reliably with the database.
- **Specific learning outcomes:** Explain outbox in plain language and state where it is used; Apply inbox to a small, correct implementation; Complete the guided build: LAB-161: implement an outbox publisher.; Diagnose failures in the testing task: Test crash between commit and publish.
- **Prerequisites:** DAY-206
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** outbox, inbox, transactional messaging
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-161: implement an outbox publisher.
- **Independent challenge:** Explain the dual-write problem.
- **Testing/debugging:** Test crash between commit and publish.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-208 — WebSockets, SSE and presence

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Build realtime features with clear semantics.
- **Specific learning outcomes:** Explain WebSocket in plain language and state where it is used; Apply SSE to a small, correct implementation; Complete the guided build: LAB-162: build a realtime room with reconnect.; Diagnose failures in the testing task: Test reconnect and duplicate delivery.
- **Prerequisites:** DAY-207
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** WebSocket, SSE, presence, reconnect
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-162: build a realtime room with reconnect.
- **Independent challenge:** Explain a missed-message scenario.
- **Testing/debugging:** Test reconnect and duplicate delivery.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-209 — Feature flags and progressive delivery

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Release progressively with server-side flags.
- **Specific learning outcomes:** Explain feature flag in plain language and state where it is used; Apply percentage rollout to a small, correct implementation; Complete the guided build: LAB-163: add a server-evaluated flag and rollout.; Diagnose failures in the testing task: Test kill switch and audit.
- **Prerequisites:** DAY-208
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** feature flag, percentage rollout, kill switch
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-163: add a server-evaluated flag and rollout.
- **Independent challenge:** Explain why flags do not replace authorization.
- **Testing/debugging:** Test kill switch and audit.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-210 — Review and integration - Async, messaging and distributed systems

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-209
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** retry, idempotency, dead letter queue, RabbitMQ, Kafka concept, at-least-once, ordering, outbox, inbox, transactional messaging, WebSocket, SSE, presence, reconnect, feature flag, percentage rollout, kill switch
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-211 — Chaos foundations and async contracts

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Test failure deliberately and keep consumers compatible.
- **Specific learning outcomes:** Explain fault injection in plain language and state where it is used; Apply hypothesis to a small, correct implementation; Complete the guided build: LAB-164: run a controlled fault injection with a written hypothesis.; Diagnose failures in the testing task: Record blast radius and abort criteria.
- **Prerequisites:** DAY-210
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** fault injection, hypothesis, async contract
- **Concepts revisited:** async def, await, event loop
- **Practical implementation:** LAB-164: run a controlled fault injection with a written hypothesis.
- **Independent challenge:** Show graceful degradation and recovery.
- **Testing/debugging:** Record blast radius and abort criteria.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-212 — Module gate - Async, messaging and distributed systems

- **Pathway:** core
- **Module:** M14 — Async, messaging and distributed systems
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-211
- **Mandatory disciplines:** D-010, D-011, D-013, D-018
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** async def, await, event loop, AsyncSession, HTTPX, connection reuse, cancellation, timeout, backpressure, Redis, TTL, cache invalidation, rate limit, atomic counter, lua script concept, Celery, task queue, worker, retry, idempotency, dead letter queue, RabbitMQ, Kafka concept, at-least-once, ordering, outbox, inbox, transactional messaging, WebSocket, SSE, presence, reconnect, feature flag, percentage rollout, kill switch, fault injection, hypothesis, async contract
- **Practical implementation:** Complete the M14 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-014
- **Related project(s):** P-003, P-005, P-006, P-007
- **Project milestone:** P-003:M-03, P-006:M-02
- **Focused study hours:** 5
- **Lesson type:** assessment

### M15 — Cloud, DevOps and infrastructure engineering (core)

#### DAY-213 — Docker images and containers

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Build and run reproducible containers.
- **Specific learning outcomes:** Explain image in plain language and state where it is used; Apply container to a small, correct implementation; Complete the guided build: LAB-165: containerise a small service.; Diagnose failures in the testing task: Test the container on a clean host.
- **Prerequisites:** DAY-212, DAY-196
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** image, container, Dockerfile
- **Concepts revisited:** none
- **Practical implementation:** LAB-165: containerise a small service.
- **Independent challenge:** Explain image layer caching.
- **Testing/debugging:** Test the container on a clean host.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-214 — Docker Compose and local services

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Run multi-service environments locally.
- **Specific learning outcomes:** Explain Compose in plain language and state where it is used; Apply service to a small, correct implementation; Complete the guided build: LAB-166: compose an app, database and cache.; Diagnose failures in the testing task: Test startup and health checks.
- **Prerequisites:** DAY-213
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** Compose, service, volume, network
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-166: compose an app, database and cache.
- **Independent challenge:** Diagnose a service networking failure.
- **Testing/debugging:** Test startup and health checks.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-215 — Nginx and HTTPS

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Terminate TLS and route traffic safely.
- **Specific learning outcomes:** Explain Nginx in plain language and state where it is used; Apply reverse proxy to a small, correct implementation; Complete the guided build: LAB-167: put the service behind Nginx with HTTPS.; Diagnose failures in the testing task: Test routing and headers.
- **Prerequisites:** DAY-214
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** Nginx, reverse proxy, TLS termination
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-167: put the service behind Nginx with HTTPS.
- **Independent challenge:** Diagnose a proxy or certificate error.
- **Testing/debugging:** Test routing and headers.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-216 — Review and integration - Cloud, DevOps and infrastructure engineering

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-215
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** image, container, Dockerfile, Compose, service, volume, network, Nginx, reverse proxy, TLS termination
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-217 — CI/CD with GitHub Actions

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Automate checks and deployment.
- **Specific learning outcomes:** Explain pipeline in plain language and state where it is used; Apply job to a small, correct implementation; Complete the guided build: LAB-168: build a CI pipeline with tests and build.; Diagnose failures in the testing task: Test a failing check blocks release.
- **Prerequisites:** DAY-216
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** pipeline, job, artifact, deployment
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-168: build a CI pipeline with tests and build.
- **Independent challenge:** Explain a failed pipeline stage.
- **Testing/debugging:** Test a failing check blocks release.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-218 — Cloud fundamentals on AWS

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Use one cloud provider coherently.
- **Specific learning outcomes:** Explain region in plain language and state where it is used; Apply compute to a small, correct implementation; Complete the guided build: LAB-169: map the app onto AWS services.; Diagnose failures in the testing task: Test a deployment in a sandbox account.
- **Prerequisites:** DAY-217
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** region, compute, managed database, object storage
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-169: map the app onto AWS services.
- **Independent challenge:** Explain a least-privilege IAM issue.
- **Testing/debugging:** Test a deployment in a sandbox account.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-219 — Secrets management and configuration

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Manage secrets without leaking them.
- **Specific learning outcomes:** Explain secret manager in plain language and state where it is used; Apply KMS to a small, correct implementation; Complete the guided build: LAB-170: load secrets from a managed store.; Diagnose failures in the testing task: Test rotation and access.
- **Prerequisites:** DAY-218
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** secret manager, KMS, environment config
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-170: load secrets from a managed store.
- **Independent challenge:** Find a secret leaked into an image or log.
- **Testing/debugging:** Test rotation and access.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-220 — Terraform state, modules and plans

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Describe infrastructure reproducibly.
- **Specific learning outcomes:** Explain Terraform in plain language and state where it is used; Apply state to a small, correct implementation; Complete the guided build: LAB-171: define infrastructure as code with a plan.; Diagnose failures in the testing task: Test plan and apply in a sandbox.
- **Prerequisites:** DAY-219
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** Terraform, state, plan, module
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-171: define infrastructure as code with a plan.
- **Independent challenge:** Explain a destructive plan change.
- **Testing/debugging:** Test plan and apply in a sandbox.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-221 — Kubernetes: pods, services and rollout

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Operate a container after Docker fundamentals.
- **Specific learning outcomes:** Explain pod in plain language and state where it is used; Apply service to a small, correct implementation; Complete the guided build: LAB-172: deploy the container to a local cluster.; Diagnose failures in the testing task: Test a rolling update and rollback.
- **Prerequisites:** DAY-220
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** pod, service, ingress, rollout
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-172: deploy the container to a local cluster.
- **Independent challenge:** Diagnose a failing readiness probe.
- **Testing/debugging:** Test a rolling update and rollback.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-222 — Review and integration - Cloud, DevOps and infrastructure engineering

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-221
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** pipeline, job, artifact, deployment, region, compute, managed database, object storage, secret manager, KMS, environment config, Terraform, state, plan, module, pod, service, ingress, rollout
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-223 — Supply-chain security in CI/CD

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Secure the build and artifact path.
- **Specific learning outcomes:** Explain dependency scan in plain language and state where it is used; Apply SBOM to a small, correct implementation; Complete the guided build: LAB-173: add scanning and SBOM generation to CI.; Diagnose failures in the testing task: Test a policy gate blocks an unsigned artifact.
- **Prerequisites:** DAY-222
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** dependency scan, SBOM, image scan, signing
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-173: add scanning and SBOM generation to CI.
- **Independent challenge:** Explain how signing verifies provenance.
- **Testing/debugging:** Test a policy gate blocks an unsigned artifact.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-224 — FinOps: tagging, budgets and allocation

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Make cost visible and attributable.
- **Specific learning outcomes:** Explain tagging in plain language and state where it is used; Apply budget to a small, correct implementation; Complete the guided build: LAB-174: tag resources and produce a cost report.; Diagnose failures in the testing task: Test a budget alert.
- **Prerequisites:** DAY-223
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** tagging, budget, cost allocation, unit economics
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-174: tag resources and produce a cost report.
- **Independent challenge:** Compute cost per request or tenant.
- **Testing/debugging:** Test a budget alert.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-225 — Feature flag operations and canary

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Operate flags and progressive rollout.
- **Specific learning outcomes:** Explain canary in plain language and state where it is used; Apply percentage rollout to a small, correct implementation; Complete the guided build: LAB-175: run a canary rollout with telemetry.; Diagnose failures in the testing task: Test kill switch and flag cleanup.
- **Prerequisites:** DAY-224
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** canary, percentage rollout, kill switch, audit
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-175: run a canary rollout with telemetry.
- **Independent challenge:** Roll back from measured evidence.
- **Testing/debugging:** Test kill switch and flag cleanup.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-226 — Deployment observability

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Observe health during release.
- **Specific learning outcomes:** Explain health check in plain language and state where it is used; Apply structured logs to a small, correct implementation; Complete the guided build: LAB-176: add health checks and deployment logs.; Diagnose failures in the testing task: Test alerting on unhealthy state.
- **Prerequisites:** DAY-225
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** health check, structured logs, metrics
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-176: add health checks and deployment logs.
- **Independent challenge:** Diagnose a failed deploy from telemetry.
- **Testing/debugging:** Test alerting on unhealthy state.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-227 — Zero-downtime migrations and deployment integration

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Ship schema and code changes without downtime.
- **Specific learning outcomes:** Explain expand-contract in plain language and state where it is used; Apply backfill to a small, correct implementation; Complete the guided build: LAB-177: plan and rehearse a zero-downtime migration.; Diagnose failures in the testing task: Test migration under live traffic.
- **Prerequisites:** DAY-226
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** expand-contract, backfill, dual write
- **Concepts revisited:** image, container, Dockerfile
- **Practical implementation:** LAB-177: plan and rehearse a zero-downtime migration.
- **Independent challenge:** Explain an expand-contract rollout.
- **Testing/debugging:** Test migration under live traffic.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-228 — Module gate - Cloud, DevOps and infrastructure engineering

- **Pathway:** core
- **Module:** M15 — Cloud, DevOps and infrastructure engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-227
- **Mandatory disciplines:** D-011, D-012, D-014
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** image, container, Dockerfile, Compose, service, volume, network, Nginx, reverse proxy, TLS termination, pipeline, job, artifact, deployment, region, compute, managed database, object storage, secret manager, KMS, environment config, Terraform, state, plan, module, pod, ingress, rollout, dependency scan, SBOM, image scan, signing, tagging, budget, cost allocation, unit economics, canary, percentage rollout, kill switch, audit, health check, structured logs, metrics, expand-contract, backfill, dual write
- **Practical implementation:** Complete the M15 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-015
- **Related project(s):** P-002, P-004, P-006, P-007, P-009, P-010
- **Project milestone:** P-006:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### M16 — LLM and generative AI engineering (core)

#### DAY-229 — LLM provider APIs and messages

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Call model providers directly before abstractions.
- **Specific learning outcomes:** Explain provider API in plain language and state where it is used; Apply message role to a small, correct implementation; Complete the guided build: LAB-178: make a direct API call and inspect the response.; Diagnose failures in the testing task: Test a rate-limit response.
- **Prerequisites:** DAY-228, DAY-212, DAY-226
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** provider API, message role, completion
- **Concepts revisited:** none
- **Practical implementation:** LAB-178: make a direct API call and inspect the response.
- **Independent challenge:** Handle a provider error gracefully.
- **Testing/debugging:** Test a rate-limit response.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** P-007:M-01
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-230 — Tokens, context and cost

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Reason about context limits and cost.
- **Specific learning outcomes:** Explain token in plain language and state where it is used; Apply context window to a small, correct implementation; Complete the guided build: LAB-179: measure tokens and estimate cost.; Diagnose failures in the testing task: Test truncation and budgeting.
- **Prerequisites:** DAY-229
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** token, context window, cost per request
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-179: measure tokens and estimate cost.
- **Independent challenge:** Explain why a long prompt fails or costs more.
- **Testing/debugging:** Test truncation and budgeting.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** P-008:M-01
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-231 — Prompting and prompt patterns

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Write clear prompts and system instructions.
- **Specific learning outcomes:** Explain system prompt in plain language and state where it is used; Apply few-shot to a small, correct implementation; Complete the guided build: LAB-180: write and compare two prompt versions.; Diagnose failures in the testing task: Test prompt behaviour on edge inputs.
- **Prerequisites:** DAY-230
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** system prompt, few-shot, instruction hierarchy
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-180: write and compare two prompt versions.
- **Independent challenge:** Explain a prompt injection risk.
- **Testing/debugging:** Test prompt behaviour on edge inputs.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-232 — Structured outputs and schema validation

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Get reliable structured data from models.
- **Specific learning outcomes:** Explain structured output in plain language and state where it is used; Apply JSON schema to a small, correct implementation; Complete the guided build: LAB-181: request schema-constrained JSON and validate it.; Diagnose failures in the testing task: Test validation failure paths.
- **Prerequisites:** DAY-231
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** structured output, JSON schema, validation
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-181: request schema-constrained JSON and validate it.
- **Independent challenge:** Handle invalid or partial output.
- **Testing/debugging:** Test validation failure paths.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-233 — Streaming responses

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Stream tokens and handle partial output.
- **Specific learning outcomes:** Explain streaming in plain language and state where it is used; Apply chunk to a small, correct implementation; Complete the guided build: LAB-182: stream a response to a client.; Diagnose failures in the testing task: Test cancellation and errors.
- **Prerequisites:** DAY-232
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** streaming, chunk, backpressure
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-182: stream a response to a client.
- **Independent challenge:** Handle a stream that stops early.
- **Testing/debugging:** Test cancellation and errors.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-234 — Review and integration - LLM and generative AI engineering

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-233
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** provider API, message role, completion, token, context window, cost per request, system prompt, few-shot, instruction hierarchy, structured output, JSON schema, validation, streaming, chunk, backpressure
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-235 — Tool calling and function schemas

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Let models call bounded tools.
- **Specific learning outcomes:** Explain tool call in plain language and state where it is used; Apply function schema to a small, correct implementation; Complete the guided build: LAB-183: define a safe tool and validate arguments.; Diagnose failures in the testing task: Test least-privilege tool execution.
- **Prerequisites:** DAY-234
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** tool call, function schema, argument validation
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-183: define a safe tool and validate arguments.
- **Independent challenge:** Reject an unsafe or malformed tool call.
- **Testing/debugging:** Test least-privilege tool execution.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-236 — Retries, rate limits and provider errors

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Make model calls resilient.
- **Specific learning outcomes:** Explain retry in plain language and state where it is used; Apply backoff to a small, correct implementation; Complete the guided build: LAB-184: add retries and a fallback provider.; Diagnose failures in the testing task: Test provider outage behaviour.
- **Prerequisites:** DAY-235
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** retry, backoff, rate limit, fallback
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-184: add retries and a fallback provider.
- **Independent challenge:** Explain a retry storm.
- **Testing/debugging:** Test provider outage behaviour.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-237 — Direct API versus framework trade-offs

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Choose abstractions deliberately.
- **Specific learning outcomes:** Explain direct calls in plain language and state where it is used; Apply framework abstraction to a small, correct implementation; Complete the guided build: LAB-185: compare a direct implementation with a framework.; Diagnose failures in the testing task: Test behaviour parity.
- **Prerequisites:** DAY-236
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** direct calls, framework abstraction, lock-in
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-185: compare a direct implementation with a framework.
- **Independent challenge:** Justify the simpler option for a small feature.
- **Testing/debugging:** Test behaviour parity.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-238 — MCP host, client and server

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Understand the MCP roles and lifecycle.
- **Specific learning outcomes:** Explain MCP host in plain language and state where it is used; Apply MCP client to a small, correct implementation; Complete the guided build: LAB-186: run a minimal MCP server and client.; Diagnose failures in the testing task: Test connection lifecycle.
- **Prerequisites:** DAY-237
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** MCP host, MCP client, MCP server, lifecycle
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-186: run a minimal MCP server and client.
- **Independent challenge:** Explain capability negotiation.
- **Testing/debugging:** Test connection lifecycle.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-239 — MCP tools, resources and transport

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Expose bounded capabilities over MCP.
- **Specific learning outcomes:** Explain tool in plain language and state where it is used; Apply resource to a small, correct implementation; Complete the guided build: LAB-187: expose a bounded tool and a resource.; Diagnose failures in the testing task: Test schema validation.
- **Prerequisites:** DAY-238
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** tool, resource, prompt, transport
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-187: expose a bounded tool and a resource.
- **Independent challenge:** Explain transport and trust boundaries.
- **Testing/debugging:** Test schema validation.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-240 — Review and integration - LLM and generative AI engineering

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-239
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** tool call, function schema, argument validation, retry, backoff, rate limit, fallback, direct calls, framework abstraction, lock-in, MCP host, MCP client, MCP server, lifecycle, tool, resource, prompt, transport
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-241 — MCP authorization and safe servers

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Treat tool descriptions and arguments as untrusted.
- **Specific learning outcomes:** Explain authorization in plain language and state where it is used; Apply trust boundary to a small, correct implementation; Complete the guided build: LAB-188: add authorization and argument bounds to the MCP tool.; Diagnose failures in the testing task: Run negative authorization tests.
- **Prerequisites:** DAY-240
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** authorization, trust boundary, consent, audit
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-188: add authorization and argument bounds to the MCP tool.
- **Independent challenge:** Show that an untrusted argument cannot exceed capability.
- **Testing/debugging:** Run negative authorization tests.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-242 — AI data provenance foundations

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Record where inputs and model configuration came from.
- **Specific learning outcomes:** Explain provenance in plain language and state where it is used; Apply model version to a small, correct implementation; Complete the guided build: LAB-189: record provenance for a model call and its sources.; Diagnose failures in the testing task: Test that permissions are verifiable.
- **Prerequisites:** DAY-241
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** provenance, model version, prompt version, source permission
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-189: record provenance for a model call and its sources.
- **Independent challenge:** Reconstruct one output from provenance.
- **Testing/debugging:** Test that permissions are verifiable.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-243 — AI application integration and project milestones

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Integrate a safe direct-API AI slice.
- **Specific learning outcomes:** Explain integration in plain language and state where it is used; Apply error handling to a small, correct implementation; Complete the guided build: LAB-190: integrate the direct-API slice for P-007 and P-008 and review it.; Diagnose failures in the testing task: Run integration tests and fix a regression.
- **Prerequisites:** DAY-242
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** integration, error handling, cost visibility
- **Concepts revisited:** provider API, message role, completion
- **Practical implementation:** LAB-190: integrate the direct-API slice for P-007 and P-008 and review it.
- **Independent challenge:** Review for a missing validation or cost guard.
- **Testing/debugging:** Run integration tests and fix a regression.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-244 — Module gate - LLM and generative AI engineering

- **Pathway:** core
- **Module:** M16 — LLM and generative AI engineering
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-243
- **Mandatory disciplines:** D-018, D-022
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** provider API, message role, completion, token, context window, cost per request, system prompt, few-shot, instruction hierarchy, structured output, JSON schema, validation, streaming, chunk, backpressure, tool call, function schema, argument validation, retry, backoff, rate limit, fallback, direct calls, framework abstraction, lock-in, MCP host, MCP client, MCP server, lifecycle, tool, resource, prompt, transport, authorization, trust boundary, consent, audit, provenance, model version, prompt version, source permission, integration, error handling, cost visibility
- **Practical implementation:** Complete the M16 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-016
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### M17 — RAG, agents and advanced AI systems (core)

#### DAY-245 — RAG architecture and fit

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Decide when retrieval-augmented generation is appropriate.
- **Specific learning outcomes:** Explain RAG in plain language and state where it is used; Apply retrieval to a small, correct implementation; Complete the guided build: LAB-191: sketch a RAG pipeline for a document task.; Diagnose failures in the testing task: Test retrieval quality on a small set.
- **Prerequisites:** DAY-244, DAY-236
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** RAG, retrieval, grounding
- **Concepts revisited:** none
- **Practical implementation:** LAB-191: sketch a RAG pipeline for a document task.
- **Independent challenge:** Explain when a simpler search would suffice.
- **Testing/debugging:** Test retrieval quality on a small set.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** P-007:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-246 — Review and integration - RAG, agents and advanced AI systems

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-245
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-247 — Ingestion, parsing and OCR

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Turn documents into usable text and metadata.
- **Specific learning outcomes:** Explain ingestion in plain language and state where it is used; Apply parsing to a small, correct implementation; Complete the guided build: LAB-192: ingest and parse a synthetic document set.; Diagnose failures in the testing task: Test parsing on edge formats.
- **Prerequisites:** DAY-246
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** ingestion, parsing, OCR, metadata
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-192: ingest and parse a synthetic document set.
- **Independent challenge:** Handle a scanned or malformed document.
- **Testing/debugging:** Test parsing on edge formats.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-248 — Chunking and metadata

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Chunk documents with retrievable metadata.
- **Specific learning outcomes:** Explain chunking in plain language and state where it is used; Apply overlap to a small, correct implementation; Complete the guided build: LAB-193: chunk documents and attach metadata.; Diagnose failures in the testing task: Test retrieval after chunking changes.
- **Prerequisites:** DAY-247
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** chunking, overlap, metadata
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-193: chunk documents and attach metadata.
- **Independent challenge:** Explain a failure caused by bad chunk boundaries.
- **Testing/debugging:** Test retrieval after chunking changes.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-249 — Embeddings and similarity

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Use embeddings and similarity search appropriately.
- **Specific learning outcomes:** Explain embedding in plain language and state where it is used; Apply cosine similarity to a small, correct implementation; Complete the guided build: LAB-194: embed chunks and run similarity queries.; Diagnose failures in the testing task: Test near-duplicate and unrelated queries.
- **Prerequisites:** DAY-248
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** embedding, cosine similarity, vector
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-194: embed chunks and run similarity queries.
- **Independent challenge:** Explain the limits of similarity.
- **Testing/debugging:** Test near-duplicate and unrelated queries.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-250 — pgvector and vector indexes

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Store and index vectors in PostgreSQL.
- **Specific learning outcomes:** Explain pgvector in plain language and state where it is used; Apply vector index to a small, correct implementation; Complete the guided build: LAB-195: store embeddings in pgvector and query them.; Diagnose failures in the testing task: Test recall and latency.
- **Prerequisites:** DAY-249
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** pgvector, vector index, ANN
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-195: store embeddings in pgvector and query them.
- **Independent challenge:** Explain index trade-offs.
- **Testing/debugging:** Test recall and latency.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-251 — Hybrid retrieval and reranking

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Combine lexical and vector retrieval.
- **Specific learning outcomes:** Explain hybrid search in plain language and state where it is used; Apply reranking to a small, correct implementation; Complete the guided build: LAB-196: add hybrid retrieval and reranking.; Diagnose failures in the testing task: Test with labelled queries.
- **Prerequisites:** DAY-250
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** hybrid search, reranking, precision recall
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-196: add hybrid retrieval and reranking.
- **Independent challenge:** Explain a ranking regression.
- **Testing/debugging:** Test with labelled queries.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-252 — Review and integration - RAG, agents and advanced AI systems

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-251
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** ingestion, parsing, OCR, metadata, chunking, overlap, embedding, cosine similarity, vector, pgvector, vector index, ANN, hybrid search, reranking, precision recall
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-253 — Citations and grounding

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Ground answers in verifiable sources.
- **Specific learning outcomes:** Explain citation in plain language and state where it is used; Apply passage to a small, correct implementation; Complete the guided build: LAB-197: return answers with source citations.; Diagnose failures in the testing task: Test citation correctness.
- **Prerequisites:** DAY-252
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** citation, passage, grounding
- **Concepts revisited:** RAG, retrieval, ingestion
- **Practical implementation:** LAB-197: return answers with source citations.
- **Independent challenge:** Find an unsupported claim.
- **Testing/debugging:** Test citation correctness.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-254 — Permission-aware retrieval

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Enforce document permissions at retrieval.
- **Specific learning outcomes:** Explain access control in plain language and state where it is used; Apply metadata filter to a small, correct implementation; Complete the guided build: LAB-198: filter retrieval by permission.; Diagnose failures in the testing task: Run negative permission tests.
- **Prerequisites:** DAY-253
- **Mandatory disciplines:** D-018, D-020, D-025, D-008
- **Concepts introduced:** access control, metadata filter, tenancy
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-198: filter retrieval by permission.
- **Independent challenge:** Show that unauthorised content is not retrieved.
- **Testing/debugging:** Run negative permission tests.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-255 — Deletion and freshness propagation

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Propagate updates and deletions to indexes.
- **Specific learning outcomes:** Explain deletion propagation in plain language and state where it is used; Apply freshness to a small, correct implementation; Complete the guided build: LAB-199: delete a source document and show it leaves retrieval.; Diagnose failures in the testing task: Test re-indexing and deletion.
- **Prerequisites:** DAY-254
- **Mandatory disciplines:** D-018, D-020, D-025, D-007
- **Concepts introduced:** deletion propagation, freshness, re-index
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-199: delete a source document and show it leaves retrieval.
- **Independent challenge:** Explain a stale-answer bug.
- **Testing/debugging:** Test re-indexing and deletion.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-256 — RAG evaluation sets

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Evaluate retrieval and answer quality.
- **Specific learning outcomes:** Explain golden set in plain language and state where it is used; Apply retrieval metric to a small, correct implementation; Complete the guided build: LAB-200: build a small golden set and measure quality.; Diagnose failures in the testing task: Test regression on prompt changes.
- **Prerequisites:** DAY-255
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** golden set, retrieval metric, answer evaluation
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-200: build a small golden set and measure quality.
- **Independent challenge:** Explain a metric that hides a failure.
- **Testing/debugging:** Test regression on prompt changes.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-257 — Agent state and bounded planning

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Design bounded agent workflows.
- **Specific learning outcomes:** Explain agent state in plain language and state where it is used; Apply planning to a small, correct implementation; Complete the guided build: LAB-201: implement a bounded multi-step workflow.; Diagnose failures in the testing task: Test step and time limits.
- **Prerequisites:** DAY-256
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** agent state, planning, limits
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-201: implement a bounded multi-step workflow.
- **Independent challenge:** Explain why a simpler workflow may win.
- **Testing/debugging:** Test step and time limits.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-258 — Review and integration - RAG, agents and advanced AI systems

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-257
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** citation, passage, grounding, access control, metadata filter, tenancy, deletion propagation, freshness, re-index, golden set, retrieval metric, answer evaluation, agent state, planning, limits
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-259 — Safe tools and human approval

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Bound consequential agent actions.
- **Specific learning outcomes:** Explain tool schema in plain language and state where it is used; Apply least privilege to a small, correct implementation; Complete the guided build: LAB-202: add a consequential action behind approval.; Diagnose failures in the testing task: Test that approval is auditable.
- **Prerequisites:** DAY-258
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** tool schema, least privilege, human approval
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-202: add a consequential action behind approval.
- **Independent challenge:** Test rejection, timeout and escalation.
- **Testing/debugging:** Test that approval is auditable.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-260 — Verification and memory

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Verify agent claims and manage memory safely.
- **Specific learning outcomes:** Explain verification in plain language and state where it is used; Apply memory to a small, correct implementation; Complete the guided build: LAB-203: add evidence verification to an agent step.; Diagnose failures in the testing task: Test memory isolation and clearing.
- **Prerequisites:** DAY-259
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** verification, memory, evidence
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-203: add evidence verification to an agent step.
- **Independent challenge:** Surface an unsupported claim.
- **Testing/debugging:** Test memory isolation and clearing.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-261 — Dataset and document provenance

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Trace outputs to sources and versions.
- **Specific learning outcomes:** Explain document version in plain language and state where it is used; Apply source owner to a small, correct implementation; Complete the guided build: LAB-204: record provenance from source to retrieved chunk.; Diagnose failures in the testing task: Test permission and version integrity.
- **Prerequisites:** DAY-260
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** document version, source owner, trace id
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-204: record provenance from source to retrieved chunk.
- **Independent challenge:** Reconstruct a cited answer.
- **Testing/debugging:** Test permission and version integrity.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-262 — Data labeling and dataset quality

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Define labels and measure annotation quality.
- **Specific learning outcomes:** Explain annotation guideline in plain language and state where it is used; Apply inter-annotator agreement to a small, correct implementation; Complete the guided build: LAB-205: write an annotation guide and measure agreement.; Diagnose failures in the testing task: Test dataset versioning and splits.
- **Prerequisites:** DAY-261
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** annotation guideline, inter-annotator agreement, sampling, bias
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-205: write an annotation guide and measure agreement.
- **Independent challenge:** Find a label definition that is ambiguous.
- **Testing/debugging:** Test dataset versioning and splits.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-263 — Human-in-the-loop and RAG integration

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Integrate retrieval, agents and review into products.
- **Specific learning outcomes:** Explain human review in plain language and state where it is used; Apply escalation to a small, correct implementation; Complete the guided build: LAB-206: integrate the RAG and agent slice for P-007 and P-008.; Diagnose failures in the testing task: Run end-to-end quality and safety tests.
- **Prerequisites:** DAY-262
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** human review, escalation, integration
- **Concepts revisited:** RAG, retrieval, grounding
- **Practical implementation:** LAB-206: integrate the RAG and agent slice for P-007 and P-008.
- **Independent challenge:** Review for a missing permission or approval step.
- **Testing/debugging:** Run end-to-end quality and safety tests.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-264 — Module gate - RAG, agents and advanced AI systems

- **Pathway:** core
- **Module:** M17 — RAG, agents and advanced AI systems
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-263
- **Mandatory disciplines:** D-018, D-020, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** RAG, retrieval, grounding, ingestion, parsing, OCR, metadata, chunking, overlap, embedding, cosine similarity, vector, pgvector, vector index, ANN, hybrid search, reranking, precision recall, citation, passage, access control, metadata filter, tenancy, deletion propagation, freshness, re-index, golden set, retrieval metric, answer evaluation, agent state, planning, limits, tool schema, least privilege, human approval, verification, memory, evidence, document version, source owner, trace id, annotation guideline, inter-annotator agreement, sampling, bias, human review, escalation, integration
- **Practical implementation:** Complete the M17 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-017
- **Related project(s):** P-007, P-008, P-009
- **Project milestone:** P-007:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### M18 — Production AI engineering and evaluations (core)

#### DAY-265 — Golden sets and evaluation design

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Design evaluations that predict production quality.
- **Specific learning outcomes:** Explain golden set in plain language and state where it is used; Apply test case to a small, correct implementation; Complete the guided build: LAB-207: build a golden set for an AI feature.; Diagnose failures in the testing task: Test evaluation reproducibility.
- **Prerequisites:** DAY-264, DAY-257
- **Mandatory disciplines:** D-017, D-023, D-024, D-016
- **Concepts introduced:** golden set, test case, rubric
- **Concepts revisited:** none
- **Practical implementation:** LAB-207: build a golden set for an AI feature.
- **Independent challenge:** Identify a test that overfits.
- **Testing/debugging:** Test evaluation reproducibility.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** P-008:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-266 — Quality, cost and latency metrics

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Measure AI quality against cost and latency.
- **Specific learning outcomes:** Explain quality metric in plain language and state where it is used; Apply cost per request to a small, correct implementation; Complete the guided build: LAB-208: measure quality, cost and latency together.; Diagnose failures in the testing task: Test metrics under load.
- **Prerequisites:** DAY-265
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** quality metric, cost per request, latency percentile
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-208: measure quality, cost and latency together.
- **Independent challenge:** Explain a trade-off decision.
- **Testing/debugging:** Test metrics under load.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-267 — Prompt and model versioning

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Version prompts and models with regression tests.
- **Specific learning outcomes:** Explain prompt version in plain language and state where it is used; Apply model version to a small, correct implementation; Complete the guided build: LAB-209: version a prompt and run regression tests.; Diagnose failures in the testing task: Test rollback to the prior version.
- **Prerequisites:** DAY-266
- **Mandatory disciplines:** D-017, D-023, D-024, D-018
- **Concepts introduced:** prompt version, model version, regression test
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-209: version a prompt and run regression tests.
- **Independent challenge:** Detect a regression after a change.
- **Testing/debugging:** Test rollback to the prior version.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-268 — AI tracing across spans

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Trace model, retrieval and tool calls.
- **Specific learning outcomes:** Explain AI trace in plain language and state where it is used; Apply span to a small, correct implementation; Complete the guided build: LAB-210: add tracing across model, retrieval and tool calls.; Diagnose failures in the testing task: Test that traces contain no secrets.
- **Prerequisites:** DAY-267
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** AI trace, span, correlation
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-210: add tracing across model, retrieval and tool calls.
- **Independent challenge:** Diagnose a failed request end to end.
- **Testing/debugging:** Test that traces contain no secrets.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-269 — Guardrails, fallback and model routing

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Control risky outputs and route models.
- **Specific learning outcomes:** Explain guardrail in plain language and state where it is used; Apply fallback to a small, correct implementation; Complete the guided build: LAB-211: add a guardrail and a fallback path.; Diagnose failures in the testing task: Test failure and fallback behaviour.
- **Prerequisites:** DAY-268
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** guardrail, fallback, model routing
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-211: add a guardrail and a fallback path.
- **Independent challenge:** Explain a false-positive guardrail.
- **Testing/debugging:** Test failure and fallback behaviour.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-270 — Review and integration - Production AI engineering and evaluations

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-269
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** golden set, test case, rubric, quality metric, cost per request, latency percentile, prompt version, model version, regression test, AI trace, span, correlation, guardrail, fallback, model routing
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-271 — AI governance and risk assessment

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Assess risk and assign ownership.
- **Specific learning outcomes:** Explain risk register in plain language and state where it is used; Apply intended use to a small, correct implementation; Complete the guided build: LAB-212: produce a risk register with owners and controls.; Diagnose failures in the testing task: Test that high risks have controls.
- **Prerequisites:** DAY-270
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** risk register, intended use, misuse case, residual risk
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-212: produce a risk register with owners and controls.
- **Independent challenge:** Challenge a risk with no owner.
- **Testing/debugging:** Test that high risks have controls.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-272 — Red teaming: injection and leakage

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Test AI features adversarially.
- **Specific learning outcomes:** Explain prompt injection in plain language and state where it is used; Apply data leakage to a small, correct implementation; Complete the guided build: LAB-213: run prompt-injection and leakage tests.; Diagnose failures in the testing task: Test residual risk after mitigation.
- **Prerequisites:** DAY-271
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** prompt injection, data leakage, red team
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-213: run prompt-injection and leakage tests.
- **Independent challenge:** Explain a mitigation and its limits.
- **Testing/debugging:** Test residual risk after mitigation.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-273 — Unsafe tools, over-trust and misuse

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Find unsafe automation and over-trust.
- **Specific learning outcomes:** Explain unsafe tool in plain language and state where it is used; Apply over-trust to a small, correct implementation; Complete the guided build: LAB-214: test unsafe tool arguments and over-trust scenarios.; Diagnose failures in the testing task: Test release gate on critical findings.
- **Prerequisites:** DAY-272
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** unsafe tool, over-trust, misuse case
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-214: test unsafe tool arguments and over-trust scenarios.
- **Independent challenge:** Block a consequential unsafe action.
- **Testing/debugging:** Test release gate on critical findings.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-274 — Monitoring, incident response and escalation

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Operate AI features after release.
- **Specific learning outcomes:** Explain monitoring in plain language and state where it is used; Apply incident response to a small, correct implementation; Complete the guided build: LAB-215: write a monitoring and incident-response plan.; Diagnose failures in the testing task: Test rollback and re-evaluation.
- **Prerequisites:** DAY-273
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** monitoring, incident response, escalation, rollback
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-215: write a monitoring and incident-response plan.
- **Independent challenge:** Simulate an incident and escalate.
- **Testing/debugging:** Test rollback and re-evaluation.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-275 — Production AI integration and project milestones

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Integrate evaluation and safety into products.
- **Specific learning outcomes:** Explain integration in plain language and state where it is used; Apply release gate to a small, correct implementation; Complete the guided build: LAB-216: integrate evaluation, tracing and safety gates into P-007/P-008/P-009.; Diagnose failures in the testing task: Run the release gate and fix a blocker.
- **Prerequisites:** DAY-274
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** integration, release gate, evidence review
- **Concepts revisited:** golden set, test case, rubric
- **Practical implementation:** LAB-216: integrate evaluation, tracing and safety gates into P-007/P-008/P-009.
- **Independent challenge:** Review for a missing release gate.
- **Testing/debugging:** Run the release gate and fix a blocker.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-276 — Module gate - Production AI engineering and evaluations

- **Pathway:** core
- **Module:** M18 — Production AI engineering and evaluations
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-275
- **Mandatory disciplines:** D-017, D-023, D-024
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** golden set, test case, rubric, quality metric, cost per request, latency percentile, prompt version, model version, regression test, AI trace, span, correlation, guardrail, fallback, model routing, risk register, intended use, misuse case, residual risk, prompt injection, data leakage, red team, unsafe tool, over-trust, monitoring, incident response, escalation, rollback, integration, release gate, evidence review
- **Practical implementation:** Complete the M18 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-018
- **Related project(s):** P-007, P-008, P-009, P-010
- **Project milestone:** P-008:M-03, P-009:M-02
- **Focused study hours:** 5
- **Lesson type:** assessment

### M19 — Advanced system design and enterprise architecture (core)

#### DAY-277 — Capacity planning and availability

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Plan capacity from measured demand.
- **Specific learning outcomes:** Explain capacity in plain language and state where it is used; Apply headroom to a small, correct implementation; Complete the guided build: LAB-217: estimate capacity from load data.; Diagnose failures in the testing task: Test a load profile.
- **Prerequisites:** DAY-276
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** capacity, headroom, availability
- **Concepts revisited:** none
- **Practical implementation:** LAB-217: estimate capacity from load data.
- **Independent challenge:** Explain a saturation point.
- **Testing/debugging:** Test a load profile.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** P-009:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-278 — Multi-tenancy and isolation

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Design tenant isolation at scale.
- **Specific learning outcomes:** Explain tenant in plain language and state where it is used; Apply isolation to a small, correct implementation; Complete the guided build: LAB-218: model tenant isolation and quotas.; Diagnose failures in the testing task: Test isolation under load.
- **Prerequisites:** DAY-277
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** tenant, isolation, noisy neighbour
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-218: model tenant isolation and quotas.
- **Independent challenge:** Find a cross-tenant leak path.
- **Testing/debugging:** Test isolation under load.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-279 — Replicas, partitioning and sharding

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Scale the database deliberately.
- **Specific learning outcomes:** Explain replica in plain language and state where it is used; Apply partition to a small, correct implementation; Complete the guided build: LAB-219: plan read replicas and partitioning.; Diagnose failures in the testing task: Test read and write routing.
- **Prerequisites:** DAY-278
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** replica, partition, shard
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-219: plan read replicas and partitioning.
- **Independent challenge:** Explain why sharding is a last resort.
- **Testing/debugging:** Test read and write routing.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-280 — CQRS and event-driven architecture

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Apply CQRS where justified.
- **Specific learning outcomes:** Explain CQRS in plain language and state where it is used; Apply read model to a small, correct implementation; Complete the guided build: LAB-220: design a read model for a query-heavy feature.; Diagnose failures in the testing task: Test read-model staleness.
- **Prerequisites:** DAY-279
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** CQRS, read model, event
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-220: design a read model for a query-heavy feature.
- **Independent challenge:** Explain consistency trade-offs.
- **Testing/debugging:** Test read-model staleness.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-281 — Sagas and distributed consistency

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Handle multi-service consistency.
- **Specific learning outcomes:** Explain saga in plain language and state where it is used; Apply compensation to a small, correct implementation; Complete the guided build: LAB-221: design a saga with compensation.; Diagnose failures in the testing task: Test compensation paths.
- **Prerequisites:** DAY-280
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017, D-010
- **Concepts introduced:** saga, compensation, idempotency
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-221: design a saga with compensation.
- **Independent challenge:** Explain a partial-failure scenario.
- **Testing/debugging:** Test compensation paths.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-282 — Review and integration - Advanced system design and enterprise architecture

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-281
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** capacity, headroom, availability, tenant, isolation, noisy neighbour, replica, partition, shard, CQRS, read model, event, saga, compensation, idempotency
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-283 — Disaster recovery and RPO/RTO

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Plan recovery with explicit targets.
- **Specific learning outcomes:** Explain RPO in plain language and state where it is used; Apply RTO to a small, correct implementation; Complete the guided build: LAB-222: write a DR plan with targets and run a drill.; Diagnose failures in the testing task: Test restore and failover.
- **Prerequisites:** DAY-282
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** RPO, RTO, failover
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-222: write a DR plan with targets and run a drill.
- **Independent challenge:** Explain a gap between plan and drill.
- **Testing/debugging:** Test restore and failover.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-284 — Chaos and recovery game days

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Run controlled resilience exercises.
- **Specific learning outcomes:** Explain game day in plain language and state where it is used; Apply blast radius to a small, correct implementation; Complete the guided build: LAB-223: run a game day with a written hypothesis.; Diagnose failures in the testing task: Record recovery time and remediation.
- **Prerequisites:** DAY-283
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** game day, blast radius, abort condition
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-223: run a game day with a written hypothesis.
- **Independent challenge:** Contain a failure and recover.
- **Testing/debugging:** Record recovery time and remediation.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-285 — FinOps and capacity trade-offs

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Balance cost against reliability and quality.
- **Specific learning outcomes:** Explain unit economics in plain language and state where it is used; Apply forecast to a small, correct implementation; Complete the guided build: LAB-224: compare two capacity options by cost and risk.; Diagnose failures in the testing task: Test forecast against measured usage.
- **Prerequisites:** DAY-284
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** unit economics, forecast, optimisation
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-224: compare two capacity options by cost and risk.
- **Independent challenge:** Explain a cost and quality trade-off.
- **Testing/debugging:** Test forecast against measured usage.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-286 — Governance operating model and AI risk ownership

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Operate governance across data and AI.
- **Specific learning outcomes:** Explain governance role in plain language and state where it is used; Apply risk owner to a small, correct implementation; Complete the guided build: LAB-225: define governance roles and AI risk ownership.; Diagnose failures in the testing task: Test the audit trail.
- **Prerequisites:** DAY-285
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** governance role, risk owner, audit
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-225: define governance roles and AI risk ownership.
- **Independent challenge:** Find a risk without an accountable owner.
- **Testing/debugging:** Test the audit trail.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-287 — Privacy-by-design and enterprise review

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Integrate privacy and enterprise constraints.
- **Specific learning outcomes:** Explain privacy by design in plain language and state where it is used; Apply data lifecycle to a small, correct implementation; Complete the guided build: LAB-226: review P-004/P-005/P-009 against enterprise constraints.; Diagnose failures in the testing task: Run the enterprise review checklist.
- **Prerequisites:** DAY-286
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** privacy by design, data lifecycle, enterprise review
- **Concepts revisited:** capacity, headroom, availability
- **Practical implementation:** LAB-226: review P-004/P-005/P-009 against enterprise constraints.
- **Independent challenge:** Identify a privacy or isolation gap.
- **Testing/debugging:** Run the enterprise review checklist.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-288 — Module gate - Advanced system design and enterprise architecture

- **Pathway:** core
- **Module:** M19 — Advanced system design and enterprise architecture
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-287
- **Mandatory disciplines:** D-007, D-008, D-013, D-014, D-017
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** capacity, headroom, availability, tenant, isolation, noisy neighbour, replica, partition, shard, CQRS, read model, event, saga, compensation, idempotency, RPO, RTO, failover, game day, blast radius, abort condition, unit economics, forecast, optimisation, governance role, risk owner, audit, privacy by design, data lifecycle, enterprise review
- **Practical implementation:** Complete the M19 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-019
- **Related project(s):** P-004, P-005, P-009, P-010
- **Project milestone:** P-004:M-03, P-005:M-03, P-009:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### M20 — Capstone and professional engineering assessment (core)

#### DAY-289 — Capstone discovery and success metrics

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Frame a capstone problem and measurable success.
- **Specific learning outcomes:** Explain problem framing in plain language and state where it is used; Apply success metric to a small, correct implementation; Complete the guided build: LAB-227: write the capstone problem statement and success metrics.; Diagnose failures in the testing task: Check metrics against evidence.
- **Prerequisites:** DAY-288
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** problem framing, success metric, scope
- **Concepts revisited:** none
- **Practical implementation:** LAB-227: write the capstone problem statement and success metrics.
- **Independent challenge:** Challenge a metric that cannot be measured.
- **Testing/debugging:** Check metrics against evidence.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** P-010:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-290 — Requirements, stories and acceptance criteria

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Specify the capstone precisely.
- **Specific learning outcomes:** Explain requirement in plain language and state where it is used; Apply story to a small, correct implementation; Complete the guided build: LAB-228: write requirements and acceptance criteria.; Diagnose failures in the testing task: Map criteria to tests.
- **Prerequisites:** DAY-289
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** requirement, story, acceptance criterion, NFR
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-228: write requirements and acceptance criteria.
- **Independent challenge:** Find an untestable requirement.
- **Testing/debugging:** Map criteria to tests.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-291 — Architecture, data model and threat model

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Design the capstone before building.
- **Specific learning outcomes:** Explain architecture in plain language and state where it is used; Apply data model to a small, correct implementation; Complete the guided build: LAB-229: produce architecture, ERD, API contract and threat model.; Diagnose failures in the testing task: Check the design against requirements.
- **Prerequisites:** DAY-290
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** architecture, data model, threat model, API contract
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-229: produce architecture, ERD, API contract and threat model.
- **Independent challenge:** Review for a missing trust boundary.
- **Testing/debugging:** Check the design against requirements.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-292 — Core vertical slice

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Build the smallest end-to-end product slice.
- **Specific learning outcomes:** Explain vertical slice in plain language and state where it is used; Apply integration to a small, correct implementation; Complete the guided build: LAB-230: build the core vertical slice.; Diagnose failures in the testing task: Run end-to-end tests.
- **Prerequisites:** DAY-291
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** vertical slice, integration, working software
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-230: build the core vertical slice.
- **Independent challenge:** Demo the slice and record gaps.
- **Testing/debugging:** Run end-to-end tests.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-293 — Validation, auth, tests and auditability

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Harden the slice.
- **Specific learning outcomes:** Explain authorization in plain language and state where it is used; Apply validation to a small, correct implementation; Complete the guided build: LAB-231: add authorization, validation, tests and audit logs.; Diagnose failures in the testing task: Test auditability and validation.
- **Prerequisites:** DAY-292
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** authorization, validation, audit, test
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-231: add authorization, validation, tests and audit logs.
- **Independent challenge:** Run negative authorization tests.
- **Testing/debugging:** Test auditability and validation.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-294 — Review and integration - Capstone and professional engineering assessment

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Consolidate and independently apply the previous five study days before adding new material.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined feature from memory; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-293
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** problem framing, success metric, scope, requirement, story, acceptance criterion, NFR, architecture, data model, threat model, API contract, vertical slice, integration, working software, authorization, validation, audit, test
- **Practical implementation:** Rebuild a small feature from memory that combines the week's concepts; run its tests without notes.
- **Independent challenge:** Answer comparison and transfer questions and repair a seeded defect in the rebuilt feature.
- **Testing/debugging:** Run the suite, add one boundary-case test, and record the root cause of the seeded defect.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-295 — Data or AI capability with evaluation

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Add data or AI value with evaluation.
- **Specific learning outcomes:** Explain evaluation in plain language and state where it is used; Apply data pipeline to a small, correct implementation; Complete the guided build: LAB-232: add the data or AI capability with an evaluation set.; Diagnose failures in the testing task: Test evaluation and safety.
- **Prerequisites:** DAY-294
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** evaluation, data pipeline, AI capability
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-232: add the data or AI capability with an evaluation set.
- **Independent challenge:** Explain a quality limitation.
- **Testing/debugging:** Test evaluation and safety.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-296 — Background work and realtime when justified

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Add asynchronous features only when needed.
- **Specific learning outcomes:** Explain queue in plain language and state where it is used; Apply realtime to a small, correct implementation; Complete the guided build: LAB-233: justify and add background or realtime behaviour.; Diagnose failures in the testing task: Test delivery and failure.
- **Prerequisites:** DAY-295
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** queue, realtime, justification
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-233: justify and add background or realtime behaviour.
- **Independent challenge:** Explain why a simpler design was rejected.
- **Testing/debugging:** Test delivery and failure.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-297 — Containerise, deploy and observe

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Deploy the capstone with observability.
- **Specific learning outcomes:** Explain container in plain language and state where it is used; Apply CI/CD to a small, correct implementation; Complete the guided build: LAB-234: containerise, deploy and add observability.; Diagnose failures in the testing task: Test health, metrics and traces.
- **Prerequisites:** DAY-296
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** container, CI/CD, observability, SLO
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-234: containerise, deploy and add observability.
- **Independent challenge:** Diagnose a deployment failure.
- **Testing/debugging:** Test health, metrics and traces.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** practice

#### DAY-298 — Security, load and failure tests

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Prove the capstone survives stress and attack.
- **Specific learning outcomes:** Explain load test in plain language and state where it is used; Apply security test to a small, correct implementation; Complete the guided build: LAB-235: run security, load and failure tests and fix critical defects.; Diagnose failures in the testing task: Test remediation and regression.
- **Prerequisites:** DAY-297
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** load test, security test, failure test
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-235: run security, load and failure tests and fix critical defects.
- **Independent challenge:** Explain the top three findings.
- **Testing/debugging:** Test remediation and regression.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-299 — Documentation, runbook, demo and defense

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Deliver and defend the capstone.
- **Specific learning outcomes:** Explain runbook in plain language and state where it is used; Apply recovery drill to a small, correct implementation; Complete the guided build: LAB-236: complete docs, runbook, recovery drill and demo.; Diagnose failures in the testing task: Run the final gate and record evidence.
- **Prerequisites:** DAY-298
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** runbook, recovery drill, defense, unseen change
- **Concepts revisited:** problem framing, success metric, scope
- **Practical implementation:** LAB-236: complete docs, runbook, recovery drill and demo.
- **Independent challenge:** Implement a small unseen change during defense.
- **Testing/debugging:** Run the final gate and record evidence.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-300 — Module gate - Capstone and professional engineering assessment

- **Pathway:** core
- **Module:** M20 — Capstone and professional engineering assessment
- **Main learning objective:** Demonstrate independent competence across the module outcomes at the module gate.
- **Specific learning outcomes:** Implement a small feature from the module without guided steps; Explain trade-offs, test edge cases and diagnose a defect; Pass the module rubric with no critical security or integrity defect
- **Prerequisites:** DAY-299
- **Mandatory disciplines:** D-001, D-002, D-003, D-004, D-005, D-006, D-007, D-008, D-009, D-010, D-011, D-012, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-024, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** problem framing, success metric, scope, requirement, story, acceptance criterion, NFR, architecture, data model, threat model, API contract, vertical slice, integration, working software, authorization, validation, audit, test, evaluation, data pipeline, AI capability, queue, realtime, justification, container, CI/CD, observability, SLO, load test, security test, failure test, runbook, recovery drill, defense, unseen change
- **Practical implementation:** Complete the M20 gate build from a fresh written brief using the module stack.
- **Independent challenge:** Extend the gate feature with an unseen requirement and justify the design.
- **Testing/debugging:** Run the module tests, add one failure-case test, and complete the defect-fix log.
- **Assessment evidence:** A-020
- **Related project(s):** P-002, P-003, P-004, P-007, P-009, P-010
- **Project milestone:** P-010:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### EXT-A — Product and business engineering (extension)

#### DAY-301 — Stakeholders, interviews and problem framing

- **Pathway:** extension
- **Module:** EXT-A — Product and business engineering
- **Main learning objective:** Gather evidence and frame the problem.
- **Specific learning outcomes:** Explain stakeholder in plain language and state where it is used; Apply interview to a small, correct implementation; Complete the guided build: LAB-237: synthesise interview and observation notes for a product.; Diagnose failures in the testing task: Check the problem statement against evidence.
- **Prerequisites:** DAY-300
- **Mandatory disciplines:** D-001, D-002
- **Concepts introduced:** stakeholder, interview, observation, problem framing
- **Concepts revisited:** none
- **Practical implementation:** LAB-237: synthesise interview and observation notes for a product.
- **Independent challenge:** Challenge a claimed problem with weak evidence.
- **Testing/debugging:** Check the problem statement against evidence.
- **Assessment evidence:** A-021
- **Related project(s):** P-004, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-302 — Business processes and domain vocabulary

- **Pathway:** extension
- **Module:** EXT-A — Product and business engineering
- **Main learning objective:** Map workflows and agree on domain language.
- **Specific learning outcomes:** Explain workflow map in plain language and state where it is used; Apply domain vocabulary to a small, correct implementation; Complete the guided build: LAB-238: draw a workflow map and a glossary.; Diagnose failures in the testing task: Test the glossary against the workflow.
- **Prerequisites:** DAY-301
- **Mandatory disciplines:** D-001, D-002
- **Concepts introduced:** workflow map, domain vocabulary, pain point
- **Concepts revisited:** stakeholder, interview, observation
- **Practical implementation:** LAB-238: draw a workflow map and a glossary.
- **Independent challenge:** Find a term used inconsistently.
- **Testing/debugging:** Test the glossary against the workflow.
- **Assessment evidence:** A-021
- **Related project(s):** P-004, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-303 — Requirements, stories and non-functional requirements

- **Pathway:** extension
- **Module:** EXT-A — Product and business engineering
- **Main learning objective:** Turn discovery into testable requirements.
- **Specific learning outcomes:** Explain user story in plain language and state where it is used; Apply acceptance criterion to a small, correct implementation; Complete the guided build: LAB-239: write stories, acceptance criteria and NFRs.; Diagnose failures in the testing task: Map requirements to tests.
- **Prerequisites:** DAY-302
- **Mandatory disciplines:** D-001, D-002
- **Concepts introduced:** user story, acceptance criterion, non-functional requirement
- **Concepts revisited:** stakeholder, interview, observation
- **Practical implementation:** LAB-239: write stories, acceptance criteria and NFRs.
- **Independent challenge:** Rewrite a vague requirement.
- **Testing/debugging:** Map requirements to tests.
- **Assessment evidence:** A-021
- **Related project(s):** P-004, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-304 — Prioritisation, MVP and scope

- **Pathway:** extension
- **Module:** EXT-A — Product and business engineering
- **Main learning objective:** Choose a defensible MVP.
- **Specific learning outcomes:** Explain prioritisation in plain language and state where it is used; Apply MVP to a small, correct implementation; Complete the guided build: LAB-240: prioritise a backlog and define the MVP.; Diagnose failures in the testing task: Check scope against success metrics.
- **Prerequisites:** DAY-303
- **Mandatory disciplines:** D-001, D-002
- **Concepts introduced:** prioritisation, MVP, assumption, risk
- **Concepts revisited:** stakeholder, interview, observation
- **Practical implementation:** LAB-240: prioritise a backlog and define the MVP.
- **Independent challenge:** Defend a cut and state the risk.
- **Testing/debugging:** Check scope against success metrics.
- **Assessment evidence:** A-021
- **Related project(s):** P-004, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-305 — Product metrics, analytics and experiments

- **Pathway:** extension
- **Module:** EXT-A — Product and business engineering
- **Main learning objective:** Measure outcomes and learn.
- **Specific learning outcomes:** Explain product metric in plain language and state where it is used; Apply analytics event to a small, correct implementation; Complete the guided build: LAB-241: define metrics and analytics events.; Diagnose failures in the testing task: Test the event plan against the metric.
- **Prerequisites:** DAY-304
- **Mandatory disciplines:** D-001, D-002
- **Concepts introduced:** product metric, analytics event, experiment
- **Concepts revisited:** stakeholder, interview, observation
- **Practical implementation:** LAB-241: define metrics and analytics events.
- **Independent challenge:** Explain a metric that could be gamed.
- **Testing/debugging:** Test the event plan against the metric.
- **Assessment evidence:** A-021
- **Related project(s):** P-004, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-306 — Product review and requirement traceability

- **Pathway:** extension
- **Module:** EXT-A — Product and business engineering
- **Main learning objective:** Trace user evidence to requirements, acceptance tests and shipped behaviour.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: LAB-242: present the product brief and demonstrate that each prioritized requirement maps to an acceptance test and a planned behaviour.; Diagnose failures in the testing task: Run the traceability matrix check and record any requirement without evidence.
- **Prerequisites:** DAY-305
- **Mandatory disciplines:** D-001, D-002
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** stakeholder, interview, observation, problem framing, workflow map, domain vocabulary, pain point, user story, acceptance criterion, non-functional requirement, prioritisation, MVP, assumption, risk, product metric, analytics event, experiment
- **Practical implementation:** LAB-242: present the product brief and demonstrate that each prioritized requirement maps to an acceptance test and a planned behaviour.
- **Independent challenge:** Defend a scope cut and show the traceability consequence; identify one requirement that cannot be verified yet.
- **Testing/debugging:** Run the traceability matrix check and record any requirement without evidence.
- **Assessment evidence:** A-021
- **Related project(s):** P-004, P-009
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

### EXT-B — Data engineering for AI (extension)

#### DAY-307 — Data lifecycle, ownership and contracts

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Govern data from source to use.
- **Specific learning outcomes:** Explain data lifecycle in plain language and state where it is used; Apply ownership to a small, correct implementation; Complete the guided build: LAB-243: write a data contract and ownership record.; Diagnose failures in the testing task: Test the contract against sample data.
- **Prerequisites:** DAY-306
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** data lifecycle, ownership, data contract, permission
- **Concepts revisited:** none
- **Practical implementation:** LAB-243: write a data contract and ownership record.
- **Independent challenge:** Find a source with no owner.
- **Testing/debugging:** Test the contract against sample data.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-308 — Batch ingestion from files, APIs and storage

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Ingest batches safely.
- **Specific learning outcomes:** Explain batch ingestion in plain language and state where it is used; Apply file to a small, correct implementation; Complete the guided build: LAB-244: ingest fixtures and API data into a landing zone.; Diagnose failures in the testing task: Test ingestion idempotency.
- **Prerequisites:** DAY-307
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** batch ingestion, file, API, object storage
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-244: ingest fixtures and API data into a landing zone.
- **Independent challenge:** Handle a partial or malformed batch.
- **Testing/debugging:** Test ingestion idempotency.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-309 — ETL/ELT, transformation and deduplication

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Transform and deduplicate reliably.
- **Specific learning outcomes:** Explain ETL in plain language and state where it is used; Apply ELT to a small, correct implementation; Complete the guided build: LAB-245: transform and deduplicate records.; Diagnose failures in the testing task: Test idempotent reruns.
- **Prerequisites:** DAY-308
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** ETL, ELT, normalisation, deduplication, idempotency
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-245: transform and deduplicate records.
- **Independent challenge:** Explain a duplicate that slipped through.
- **Testing/debugging:** Test idempotent reruns.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-310 — Validation, schema evolution and quarantine

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Handle bad data and change safely.
- **Specific learning outcomes:** Explain validation in plain language and state where it is used; Apply schema evolution to a small, correct implementation; Complete the guided build: LAB-246: validate rows and quarantine failures.; Diagnose failures in the testing task: Test quarantine reasons and evolution.
- **Prerequisites:** DAY-309
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** validation, schema evolution, quarantine
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-246: validate rows and quarantine failures.
- **Independent challenge:** Plan a compatible schema change.
- **Testing/debugging:** Test quarantine reasons and evolution.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-311 — Metadata, lineage, provenance and retention

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Make data traceable and deletable.
- **Specific learning outcomes:** Explain metadata in plain language and state where it is used; Apply lineage to a small, correct implementation; Complete the guided build: LAB-247: record lineage and retention rules.; Diagnose failures in the testing task: Test deletion propagation.
- **Prerequisites:** DAY-310
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** metadata, lineage, provenance, retention, deletion
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-247: record lineage and retention rules.
- **Independent challenge:** Trace a field back to its source.
- **Testing/debugging:** Test deletion propagation.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** P-011:M-01
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-312 — Review and integration - Data engineering for AI

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Consolidate and independently apply the extension concepts before the gate.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined extension deliverable; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-311
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** data lifecycle, ownership, data contract, permission, batch ingestion, file, API, object storage, ETL, ELT, normalisation, deduplication, idempotency, validation, schema evolution, quarantine, metadata, lineage, provenance, retention, deletion
- **Practical implementation:** Rebuild the week's deliverable from memory and connect it to the previous module.
- **Independent challenge:** Answer transfer questions and repair a seeded defect in the deliverable.
- **Testing/debugging:** Run the checks, add one boundary test, and record the root cause.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-313 — Orchestration, retries, checkpoints and replay

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Run pipelines reliably.
- **Specific learning outcomes:** Explain orchestration in plain language and state where it is used; Apply checkpoint to a small, correct implementation; Complete the guided build: LAB-248: orchestrate a pipeline with checkpoints and replay.; Diagnose failures in the testing task: Test replay without duplication.
- **Prerequisites:** DAY-312
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** orchestration, checkpoint, retry, replay
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-248: orchestrate a pipeline with checkpoints and replay.
- **Independent challenge:** Recover from a mid-run failure.
- **Testing/debugging:** Test replay without duplication.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-314 — Streaming, event time and late events

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Handle streaming and late data.
- **Specific learning outcomes:** Explain streaming in plain language and state where it is used; Apply event time to a small, correct implementation; Complete the guided build: LAB-249: process a late-arriving record.; Diagnose failures in the testing task: Test ordering and delivery.
- **Prerequisites:** DAY-313
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** streaming, event time, late event, ordering
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-249: process a late-arriving record.
- **Independent challenge:** Explain a windowing decision.
- **Testing/debugging:** Test ordering and delivery.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** P-011:M-02
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-315 — Quality, freshness, drift and anomaly monitoring

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Monitor data health.
- **Specific learning outcomes:** Explain data quality in plain language and state where it is used; Apply freshness to a small, correct implementation; Complete the guided build: LAB-250: add quality and freshness checks.; Diagnose failures in the testing task: Test alerting on bad data.
- **Prerequisites:** DAY-314
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** data quality, freshness, drift, anomaly
- **Concepts revisited:** data lifecycle, ownership, data contract
- **Practical implementation:** LAB-250: add quality and freshness checks.
- **Independent challenge:** Explain a drift signal.
- **Testing/debugging:** Test alerting on bad data.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-316 — Pipeline recovery and data-quality report

- **Pathway:** extension
- **Module:** EXT-B — Data engineering for AI
- **Main learning objective:** Test, document and report an ingestion pipeline that feeds a knowledge index.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: LAB-251: run the ingestion pipeline end to end, replay a failed batch and produce the data-quality report.; Diagnose failures in the testing task: Verify reruns are idempotent, bad rows are quarantined with reasons, and lineage/freshness metrics are inspectable.
- **Prerequisites:** DAY-315
- **Mandatory disciplines:** D-007, D-015, D-018, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** data lifecycle, ownership, data contract, permission, batch ingestion, file, API, object storage, ETL, ELT, normalisation, deduplication, idempotency, validation, schema evolution, quarantine, metadata, lineage, provenance, retention, deletion, orchestration, checkpoint, retry, replay, streaming, event time, late event, ordering, data quality, freshness, drift, anomaly
- **Practical implementation:** LAB-251: run the ingestion pipeline end to end, replay a failed batch and produce the data-quality report.
- **Independent challenge:** Introduce a schema change and a late-arriving record, then show the quarantine and recovery behaviour.
- **Testing/debugging:** Verify reruns are idempotent, bad rows are quarantined with reasons, and lineage/freshness metrics are inspectable.
- **Assessment evidence:** A-022
- **Related project(s):** P-011
- **Project milestone:** P-011:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### EXT-C — Machine-learning foundations (extension)

#### DAY-317 — Features, labels, training and inference

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Define an ML task and its data.
- **Specific learning outcomes:** Explain feature in plain language and state where it is used; Apply label to a small, correct implementation; Complete the guided build: LAB-252: define a task and dataset schema.; Diagnose failures in the testing task: Test the dataset schema.
- **Prerequisites:** DAY-316
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** feature, label, example, training, inference
- **Concepts revisited:** none
- **Practical implementation:** LAB-252: define a task and dataset schema.
- **Independent challenge:** Identify a label that is ambiguous.
- **Testing/debugging:** Test the dataset schema.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-318 — Review and integration - Machine-learning foundations

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Consolidate and independently apply the extension concepts before the gate.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined extension deliverable; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-317
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** feature, label, example, training, inference
- **Practical implementation:** Rebuild the week's deliverable from memory and connect it to the previous module.
- **Independent challenge:** Answer transfer questions and repair a seeded defect in the deliverable.
- **Testing/debugging:** Run the checks, add one boundary test, and record the root cause.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-319 — Supervised and unsupervised learning

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Choose a learning approach.
- **Specific learning outcomes:** Explain supervised in plain language and state where it is used; Apply unsupervised to a small, correct implementation; Complete the guided build: LAB-253: frame the task as classification or regression.; Diagnose failures in the testing task: Test with a baseline.
- **Prerequisites:** DAY-318
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** supervised, unsupervised, classification, regression
- **Concepts revisited:** feature, label, example
- **Practical implementation:** LAB-253: frame the task as classification or regression.
- **Independent challenge:** Justify the choice against the data.
- **Testing/debugging:** Test with a baseline.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-320 — Splits, leakage and reproducibility

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Create valid splits and detect leakage.
- **Specific learning outcomes:** Explain train validation test split in plain language and state where it is used; Apply leakage to a small, correct implementation; Complete the guided build: LAB-254: build splits and a leakage check.; Diagnose failures in the testing task: Test reproducibility of the split.
- **Prerequisites:** DAY-319
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** train validation test split, leakage, reproducibility
- **Concepts revisited:** feature, label, example
- **Practical implementation:** LAB-254: build splits and a leakage check.
- **Independent challenge:** Find a leakage path.
- **Testing/debugging:** Test reproducibility of the split.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-321 — Baselines, loss and optimisation

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Establish a baseline and interpret loss.
- **Specific learning outcomes:** Explain baseline in plain language and state where it is used; Apply loss function to a small, correct implementation; Complete the guided build: LAB-255: build a baseline and compare models.; Diagnose failures in the testing task: Test the baseline and candidate.
- **Prerequisites:** DAY-320
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** baseline, loss function, optimisation
- **Concepts revisited:** feature, label, example
- **Practical implementation:** LAB-255: build a baseline and compare models.
- **Independent challenge:** Explain why a better loss may not mean a better product.
- **Testing/debugging:** Test the baseline and candidate.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** P-012:M-01
- **Focused study hours:** 5
- **Lesson type:** integration

#### DAY-322 — Overfitting, regularisation and generalisation

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Diagnose overfitting and regularise.
- **Specific learning outcomes:** Explain overfitting in plain language and state where it is used; Apply underfitting to a small, correct implementation; Complete the guided build: LAB-256: demonstrate overfitting and a fix.; Diagnose failures in the testing task: Test on held-out data.
- **Prerequisites:** DAY-321
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** overfitting, underfitting, regularisation, generalisation
- **Concepts revisited:** feature, label, example
- **Practical implementation:** LAB-256: demonstrate overfitting and a fix.
- **Independent challenge:** Explain the generalisation gap.
- **Testing/debugging:** Test on held-out data.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-323 — Metrics, thresholds and error analysis

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Evaluate with task-appropriate metrics.
- **Specific learning outcomes:** Explain confusion matrix in plain language and state where it is used; Apply precision to a small, correct implementation; Complete the guided build: LAB-257: compute metrics and analyse errors.; Diagnose failures in the testing task: Test metric calculations.
- **Prerequisites:** DAY-322
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** confusion matrix, precision, recall, ROC AUC, threshold
- **Concepts revisited:** feature, label, example
- **Practical implementation:** LAB-257: compute metrics and analyse errors.
- **Independent challenge:** Choose and justify a threshold.
- **Testing/debugging:** Test metric calculations.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-324 — Review and integration - Machine-learning foundations

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Consolidate and independently apply the extension concepts before the gate.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: rebuild a combined extension deliverable; Diagnose failures in the testing task: repair a seeded defect
- **Prerequisites:** DAY-323
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** supervised, unsupervised, classification, regression, train validation test split, leakage, reproducibility, baseline, loss function, optimisation, overfitting, underfitting, regularisation, generalisation, confusion matrix, precision, recall, ROC AUC, threshold
- **Practical implementation:** Rebuild the week's deliverable from memory and connect it to the previous module.
- **Independent challenge:** Answer transfer questions and repair a seeded defect in the deliverable.
- **Testing/debugging:** Run the checks, add one boundary test, and record the root cause.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** P-012:M-02
- **Focused study hours:** 5
- **Lesson type:** review

#### DAY-325 — Embeddings, fine-tuning versus RAG

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Compare ways to adapt models.
- **Specific learning outcomes:** Explain embedding in plain language and state where it is used; Apply fine-tuning to a small, correct implementation; Complete the guided build: LAB-258: compare prompting, RAG and fine-tuning for a task.; Diagnose failures in the testing task: Test similarity and adaptation limits.
- **Prerequisites:** DAY-324
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** embedding, fine-tuning, prompting, RAG, transfer learning
- **Concepts revisited:** feature, label, example
- **Practical implementation:** LAB-258: compare prompting, RAG and fine-tuning for a task.
- **Independent challenge:** Justify the cheapest sufficient option.
- **Testing/debugging:** Test similarity and adaptation limits.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-326 — Reproducible experiment, evaluation report and inference API

- **Pathway:** extension
- **Module:** EXT-C — Machine-learning foundations
- **Main learning objective:** Produce a reproducible ML experiment, an evaluation report and a served inference API.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: LAB-259: rerun the experiment from versioned inputs, compare against the baseline and expose the model behind FastAPI.; Diagnose failures in the testing task: Confirm results reproduce, leakage checks pass and the API validates input and reports errors.
- **Prerequisites:** DAY-325
- **Mandatory disciplines:** D-016, D-019, D-021, D-025
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** feature, label, example, training, inference, supervised, unsupervised, classification, regression, train validation test split, leakage, reproducibility, baseline, loss function, optimisation, overfitting, underfitting, regularisation, generalisation, confusion matrix, precision, recall, ROC AUC, threshold, embedding, fine-tuning, prompting, RAG, transfer learning
- **Practical implementation:** LAB-259: rerun the experiment from versioned inputs, compare against the baseline and expose the model behind FastAPI.
- **Independent challenge:** Change the decision threshold and justify the quality/latency trade-off with measurements.
- **Testing/debugging:** Confirm results reproduce, leakage checks pass and the API validates input and reports errors.
- **Assessment evidence:** A-023
- **Related project(s):** P-012
- **Project milestone:** P-012:M-03
- **Focused study hours:** 5
- **Lesson type:** assessment

### EXT-D — AI governance and model operations (extension)

#### DAY-327 — Intended use, risk and human accountability

- **Pathway:** extension
- **Module:** EXT-D — AI governance and model operations
- **Main learning objective:** Assess AI risk and assign accountability.
- **Specific learning outcomes:** Explain intended use in plain language and state where it is used; Apply risk to a small, correct implementation; Complete the guided build: LAB-260: write intended-use boundaries and a risk register.; Diagnose failures in the testing task: Test that high risks have controls.
- **Prerequisites:** DAY-326
- **Mandatory disciplines:** D-017, D-018, D-020, D-021, D-022, D-023, D-024
- **Concepts introduced:** intended use, risk, misuse, accountability
- **Concepts revisited:** none
- **Practical implementation:** LAB-260: write intended-use boundaries and a risk register.
- **Independent challenge:** Challenge a risk with no owner.
- **Testing/debugging:** Test that high risks have controls.
- **Assessment evidence:** A-024
- **Related project(s):** P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-328 — Provenance, versioning and approvals

- **Pathway:** extension
- **Module:** EXT-D — AI governance and model operations
- **Main learning objective:** Make AI changes traceable and approved.
- **Specific learning outcomes:** Explain provenance in plain language and state where it is used; Apply model card to a small, correct implementation; Complete the guided build: LAB-261: produce provenance and a release approval record.; Diagnose failures in the testing task: Test the audit trail.
- **Prerequisites:** DAY-327
- **Mandatory disciplines:** D-017, D-018, D-020, D-021, D-022, D-023, D-024
- **Concepts introduced:** provenance, model card, approval, audit
- **Concepts revisited:** intended use, risk, misuse
- **Practical implementation:** LAB-261: produce provenance and a release approval record.
- **Independent challenge:** Reconstruct a release decision.
- **Testing/debugging:** Test the audit trail.
- **Assessment evidence:** A-024
- **Related project(s):** P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-329 — Red teaming, release gates and monitoring

- **Pathway:** extension
- **Module:** EXT-D — AI governance and model operations
- **Main learning objective:** Operate AI releases safely.
- **Specific learning outcomes:** Explain red team in plain language and state where it is used; Apply release gate to a small, correct implementation; Complete the guided build: LAB-262: run red-team cases and define release gates and monitoring.; Diagnose failures in the testing task: Test rollback and re-evaluation.
- **Prerequisites:** DAY-328
- **Mandatory disciplines:** D-017, D-018, D-020, D-021, D-022, D-023, D-024
- **Concepts introduced:** red team, release gate, monitoring, rollback
- **Concepts revisited:** intended use, risk, misuse
- **Practical implementation:** LAB-262: run red-team cases and define release gates and monitoring.
- **Independent challenge:** Explain residual risk after mitigation.
- **Testing/debugging:** Test rollback and re-evaluation.
- **Assessment evidence:** A-024
- **Related project(s):** P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** introduction

#### DAY-330 — AI governance release review and re-evaluation

- **Pathway:** extension
- **Module:** EXT-D — AI governance and model operations
- **Main learning objective:** Complete release gates, monitoring, incident response, rollback and re-evaluation for an AI feature.
- **Specific learning outcomes:** Consolidate the week's concepts and explain them without notes; Complete the guided build: LAB-263: present the risk register, provenance checklist, release gate, monitoring plan and red-team summary.; Diagnose failures in the testing task: Verify every high-impact risk has an owner, control and residual-risk decision recorded.
- **Prerequisites:** DAY-329
- **Mandatory disciplines:** D-017, D-018, D-020, D-021, D-022, D-023, D-024
- **Concepts introduced:** none (consolidation)
- **Concepts revisited:** intended use, risk, misuse, accountability, provenance, model card, approval, audit, red team, release gate, monitoring, rollback
- **Practical implementation:** LAB-263: present the risk register, provenance checklist, release gate, monitoring plan and red-team summary.
- **Independent challenge:** Simulate a model or provider incident and demonstrate rollback, escalation and re-evaluation.
- **Testing/debugging:** Verify every high-impact risk has an owner, control and residual-risk decision recorded.
- **Assessment evidence:** A-024
- **Related project(s):** P-009, P-010
- **Project milestone:** —
- **Focused study hours:** 5
- **Lesson type:** assessment

## Sequencing constraints (checked)

- SQL (M09) precedes ORM (M10).
- JavaScript/TypeScript (M07) precedes React/Next.js (M08).
- Docker (M15) precedes Kubernetes concepts (M15, after Docker).
- Modular monolith (M11) precedes microservices discussion (M19).
- Direct LLM APIs (M16) precede agent orchestration (M17).
- Foundational Python (M03) precedes async programming (M14).
- Relational fundamentals (M09) precede PostgreSQL internals (M13).
- API fundamentals (M10) precede API contract architecture (M11) and contract testing (M12).
- Basic testing (M03) precedes contract/consumer-driven testing (M12).
- Data foundations (M03/M09) precede data engineering (Ext B) and ML pipelines (Ext C).
- ML foundations (Ext C) precede advanced MLOps (Ext D).
- Basic AI application development (M16) precedes AI governance/observability/red teaming (M18).

