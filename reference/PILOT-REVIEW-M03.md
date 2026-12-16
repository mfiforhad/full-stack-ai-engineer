# M03 pilot review — DAY-021 to DAY-025

**Date:** 2026-12-16  
**Scope:** first five authored lessons, five labs and assessment A-003  
**Status:** implementation complete; content review remains `NOT_REVIEWED`

## What was built

- DAY-021 — Python data types and truthiness
- DAY-022 — Strings, Unicode and formatting
- DAY-023 — Lists, tuples and comprehensions
- DAY-024 — Dictionaries and sets
- DAY-025 — Review and integration - Python basics
- `labs/lab-021` to `labs/lab-025` with starter, solution and runnable tests
- `assessments/A-003` with learner instructions, starter, solution and tests

Each lesson has a declared `lesson_path`, `resources.md`, `starter/`,
`solution/` and `tests/`. New lessons are `DRAFTED` with
`review_status: NOT_REVIEWED` and blank reviewer metadata.

## Checks actually run

```bash
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-021/tests -v
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-022/tests -v
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-023/tests -v
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-024/tests -v
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-025/tests -v
python -m unittest discover -s labs/lab-021 -v
python -m unittest discover -s labs/lab-022 -v
python -m unittest discover -s labs/lab-023 -v
python -m unittest discover -s labs/lab-024 -v
python -m unittest discover -s labs/lab-025 -v
python -m unittest discover -s assessments/A-003 -v
python tools/validate_curriculum.py --planned
python tools/validate_curriculum.py --authored
```

Observed result: all 68 focused lesson, lab and assessment tests passed. The
validator suite (`python -m unittest tools/test_validate_curriculum.py -v`)
passed all 107 tests. Both validator modes reported 0 errors and only the
expected pending-content warnings (`OUTPUT-MANIFEST` incomplete, no project
specs).

## What worked

- Defining integer-cent amounts on DAY-021 made later formatting and totals
  consistent across the week.
- The truthiness failure experiment exposed the most important misconception:
  `0` is a valid amount, `None` is missing, and `bool("0")` is true.
- Character-versus-byte examples on DAY-022 gave learners a concrete reason to
  slice text rather than encoded bytes.
- Pure list operations on DAY-023 made the aliasing defect easy to explain and
  test.
- Category dictionaries and account sets on DAY-024 gave the learner two
  different reasons to choose a structure instead of memorizing syntax.
- DAY-025 required retrieval before new content and ended with a coherent,
  testable report.

## Learner difficulties to watch

- The word "amount" can mean a signed adjustment or a non-negative purchase
  value. The pilot uses non-negative amounts consistently; negative refunds
  should be introduced deliberately later rather than appearing incidentally in
  an example.
- A zero-value adjustment is a useful boundary, but the learner may expect every
  record to be positive. Point back to the DAY-021 truthiness table.
- Byte counts depend on UTF-8. The examples state the encoding and version, but
  a learner using a different default file encoding could see different file
  behavior.
- The `set` output order is intentionally sorted before display. Revisit why
  sorting is a report decision, not a property of sets.
- The aliasing experiment must be run, not only read. A learner can repeat the
  words "shallow copy" without being able to predict the mutation.

## Defects and corrections

- DEFECT-25 is open: milestone phase-order validation does not reject two
  same-project milestones whose day ranges overlap while their phase order is
  non-decreasing. The current validator checks order, not pairwise overlap. Do
  not claim overlap validation exists until a negative test is added.
- The pilot uncovered and corrected sample inconsistencies where a negative
  refund amount would have failed the non-negative validator. The examples now
  use a zero-value adjustment and positive Travel amount.
- One vocabulary row initially had a two-word plain-language definition, which
  failed the substantive-vocabulary check. Definitions were expanded instead of
  weakening the check.

## Human review still required

No human pedagogical or subject-matter review has approved this content.
`review_status` remains `NOT_REVIEWED`; `reviewer` and `review_date` are blank.
The automated validator did not and cannot approve the lessons.

The next reviewer should check:

1. Is the five-hour plan realistic for a beginner?
2. Are the Unicode and encoding examples accurate for a Windows learner?
3. Does DAY-025 integrate the week without introducing a hidden prerequisite?
4. Are the labs distinct enough from the lesson examples?
5. Is A-003 an honest gate rather than a copy of DAY-025?

## Recommendation for the next batch

Continue with the next 5-day M03 slice only after the human review checklist is
addressed. Carry forward the same lesson folder, review-state, test and pilot
review pattern. Add the phase-overlap negative test before calling the milestone
validator complete.
