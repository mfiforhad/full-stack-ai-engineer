# A-002 — Programming logic and mathematics module gate

**Module:** M02 — Programming logic and mathematics  
**Days assessed:** DAY-009 through DAY-020  
**Status:** Authored draft; not human-reviewed or approved.

## Purpose

Demonstrate independent ability to model typed values, reason about control flow, decompose a problem, preserve invariants, aggregate data, design an algorithm and handle numeric precision and summary statistics.

## Candidate task

Given a small unseen transaction dataset and a deliberately flawed finance script:

1. Choose appropriate types for amount, description, category and count; explain assignment and comparison.
2. Implement a filter and running total with complete branches and guaranteed termination.
3. Refactor a long function into small functions with explicit parameters and return values.
4. State preconditions, postconditions and invariants for a transfer operation; reject invalid transfers.
5. Group transactions by category and compute totals without mutating the input.
6. Trace the complete pipeline and find the earliest incorrect result.
7. Write pseudocode and implement a top-n ranking function with tie and boundary behaviour.
8. Compute percentages and rounding by hand, then implement the stated policy.
9. Represent money with Decimal and currency; reject float mixing.
10. Compute mean, median and variance, explain sample limitations, and choose a suitable statistic.
11. Diagnose a planted rounding regression and submit a reproducible report.

## Evidence to submit

- Type table and expression trace.
- Branch/loop trace and tests for empty and boundary input.
- Pure functions and unit tests.
- Contract/invariant table and transfer tests.
- Grouped collection output and proof the input is unchanged.
- Integration trace with first-divergence diagnosis.
- Pseudocode, ranking implementation and step-count comparison.
- Hand calculations, rounding policy and Decimal tests.
- Statistical summary with mean/median comparison and empty-sample policy.
- Full test output and regression note.

## Rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| Types and expressions | 8 | Types match field meaning; bool is not accepted as integer money. |
| Conditions and loops | 10 | All branches defined; loop termination and accumulator are correct. |
| Functions and decomposition | 10 | Small functions, explicit inputs/outputs and no unnecessary global state. |
| Invariants and contracts | 12 | Preconditions, postconditions and conservation rule are tested. |
| Collections and integration | 12 | Correct grouping, no unintended mutation, trace locates first defect. |
| Algorithms | 10 | Pseudocode, ties, boundaries and cost reasoning are correct. |
| Rates and rounding | 10 | Hand calculations match the stated policy. |
| Decimal money | 12 | Exact representation, currency policy and float rejection. |
| Statistics | 10 | Correct summaries and appropriate interpretation. |
| Debugging and evidence | 6 | Regression reproduced, fixed and retested. |

**Pass rule:** at least 75/100 overall, with no zero in invariants, Decimal money or debugging/evidence. Retest with a new dataset and a different defect after remediation.

## Assessor guidance

Use unseen data and require the learner to explain one result by hand. Do not accept a copied solution as independent competence. Confirm the learner can state rounding policy and currency assumptions rather than guessing.

## Review record

Reviewer: pending  
Review date: pending  
Technical verification: pending  
Pedagogical verification: pending
