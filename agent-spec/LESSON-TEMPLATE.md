---
day_id: DAY-NNN
title: "[Lesson Title]"
pathway: core                # core | extension
module: 1                    # core: 1-20 | extension: 0
extension_group: null        # core: null | extension: A | B | C | D
mandatory_disciplines: []    # list of D-NNN IDs (may be empty, but see traceability)
prerequisites: []            # list of DAY-NNN IDs that must already exist
lesson_type: introduction    # introduction | practice | integration | review | assessment
related_projects: []         # P-NNN or P-NNN:M-NN milestone references
practical_exercises: []      # LAB-NNN IDs
assessment_ids: []           # A-NNN IDs
effort_hours: 5              # planning baseline is 5
status: PLANNED              # NOT_STARTED | PLANNED | DRAFTED | REVIEWED | VERIFIED | BLOCKED
---

# DAY-NNN --- \[Lesson Title\]

> **Metadata is machine-read.** The validator in `tools/validate_curriculum.py`
> parses the YAML front matter at the very top of the file (between the opening
> and closing `---` lines). Every field above must be present, even when its
> value is an empty list or `null`. Do not invent IDs; use the canonical registry
> in `reference/curriculum-registry.json` and the traceability artifacts
> described in `agent-spec/SOURCE-AUDIT-TEMPLATE.md`.

## Metadata field rules

| Field | Required | Permitted values | Validation rule |
|---|---|---|---|
| `day_id` | yes | `DAY-001` … `DAY-330` | Unique; strict mode requires all 330 and continuity. |
| `title` | yes | non-empty string | Matches the lesson's topic. |
| `pathway` | yes | `core`, `extension` | Must agree with day range and `module`. |
| `module` | yes | core `1`–`20`; extension `0` | Core modules follow `MASTER-CURRICULUM.md`; extension days use `0`. |
| `extension_group` | yes | `null`, `A`, `B`, `C`, `D` | `null` for core; one of A–D for extension. |
| `mandatory_disciplines` | yes | list of `D-001` … `D-025` | IDs must exist in the registry; no duplicates. |
| `prerequisites` | yes | list of `DAY-NNN` | Each must resolve to an existing lesson in strict mode. |
| `lesson_type` | yes | `introduction`, `practice`, `integration`, `review`, `assessment` | Distinguishes first introduction, guided practice and integration from review and gate assessment. |
| `related_projects` | yes | `P-001` … `P-012`, optionally `P-NNN:M-NN` | Project IDs must exist in the registry. |
| `practical_exercises` | yes | list of `LAB-NNN` | Each must resolve to a discovered lab in strict mode. |
| `assessment_ids` | yes | list of `A-NNN` | Each must resolve to a discovered assessment in strict mode. |
| `effort_hours` | yes | positive number | Planning baseline is `5`; document deviations in the body. |
| `status` | yes | `NOT_STARTED`, `PLANNED`, `DRAFTED`, `REVIEWED`, `VERIFIED`, `BLOCKED` | `VERIFIED` requires evidence, not mere existence. |

Extension groups map to the required allocation: `A` = product and business
engineering (6 days), `B` = data engineering for AI (10), `C` = machine-learning
foundations (10), `D` = AI governance and model operations (4). The strict
validator checks the 6 + 10 + 10 + 4 split.

Do not use a `day_id` for anything except a single lesson. Do not reuse an ID
after it has been published. Only the lesson's main `README.md` carries the
`day_id` front matter; `starter/`, `solution/` and `tests/` files must not repeat
it. Keep learner-facing material and the instructor solution separate.

## 1. Context --- the problem

Describe the real problem, why it matters and where the skill is used.

## 2. Measurable learning outcomes

-   \[Learner can...\]
-   \[Learner can...\]

## 3. Prerequisites

-   \[Lesson IDs and required tools; must match the metadata list\]

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|------|------------------------|---------------------------|
|      |                        |                           |

## 5. First-principles explanation

Explain the mental model, mechanism, purpose, limitations and trade-offs.
Define jargon and note where analogies stop being accurate.

## 6. Visual model

Add a diagram, sequence, table, state machine or data/request flow where useful;
explain it in text.

## 7. Small example

Provide a minimal runnable example, expected output and tested
environment/version.

## 8. Guided implementation

Goal, starting files/data, numbered steps with explanations, expected behavior.

## 9. Independent challenge

A changed or unfamiliar task with constraints and acceptance criteria. Do not
reveal the full solution here.

## 10. Testing and debugging

Normal, invalid, boundary and failure cases; tests/manual checks; debugging
steps and expected observations.

## 11. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---------|-------|-----------|-----|
|         |       |           |     |

## 12. Retrieval and explain-back

Ask recall, reasoning, comparison and transfer questions.

## 13. Completion criteria

-   [ ] Explain the concept without copying.
-   [ ] Complete guided work.
-   [ ] Attempt the independent challenge.
-   [ ] Test normal and failure cases.
-   [ ] Diagnose an issue and explain a trade-off.
-   [ ] Save a meaningful Git checkpoint.

## 14. Assessment evidence

Assessment ID(s), evidence to submit and pass rule from
`ASSESSMENT-STRATEGY.md`. Must agree with `assessment_ids` in the metadata.

## 15. Project connection

Project ID, milestone ID and how this concept is reused. Must agree with
`related_projects` in the metadata.

## 16. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
|                   |                      |                           |

## 17. Git checkpoint

Suggested commit: `learn: complete DAY-NNN [topic]`.

## 18. Instructor solution

Keep the complete solution in a separate `solution/` location, after the
learner-facing task. Include reasoning, tests and alternatives.
