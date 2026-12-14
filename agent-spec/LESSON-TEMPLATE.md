---
day_id: DAY-NNN
title: "[Lesson Title]"
stage: A                     # A | B | C | D | E | F | G | H | I
module: 1                    # 1–33 (matches M01–M33 in the registry)
mandatory_disciplines: []    # list of D-NNN IDs (may be empty, but see traceability)
prerequisites: []            # list of DAY-NNN IDs that must already exist
lesson_type: introduction    # introduction | practice | integration | review | assessment | revisit | capstone
related_projects: []         # P-NNN or P-NNN:M-NN milestone references
practical_exercises: []      # LAB-NNN IDs
assessment_ids: []           # A-NNN IDs
effort_hours: 5              # planning baseline is 5
status: PLANNED              # NOT_STARTED | PLANNED | DRAFTED | REVIEWED | VERIFIED | BLOCKED
build_context: "[what this day builds and why it exists here]"
project_application: "[which project milestone uses this and how]"
transfer_from: "[DAY-NNN or entry point this build depends on]"
transfer_to: "[DAY-NNN or exit point this build unlocks]"
recall_prompts: []           # 2–4 retrieval questions carried from this day
integration_checkpoint: "[observable check that this connects to prior work]"
failure_experiment: "[deliberate break + observation + fix]"
---

# DAY-NNN — \[Lesson Title\]

> **Metadata is machine-read.** The validator in `tools/validate_curriculum.py`
> parses the YAML front matter at the very top of the file (between the opening
> and closing `---` lines). Every field above must be present and every
> transfer field must be non-empty. Do not invent IDs; use the canonical registry
> in `reference/curriculum-registry.json` and the artifacts described in
> `agent-spec/SOURCE-AUDIT-TEMPLATE.md`.

## Metadata field rules

| Field | Required | Permitted values | Validation rule |
|---|---|---|---|
| `day_id` | yes | `DAY-001` … `DAY-430` | Unique; strict mode requires all 430 and continuity. |
| `title` | yes | non-empty string | Matches the lesson's topic. |
| `stage` | yes | `A`–`I` | Must agree with the module's stage in the registry. |
| `module` | yes | `1`–`33` | Must agree with the day's module in `reference/DAY-MAP.csv`. |
| `mandatory_disciplines` | yes | list of `D-001` … `D-025` | IDs must exist in the registry; no duplicates. |
| `prerequisites` | yes | list of `DAY-NNN` | Each must resolve to an earlier lesson in strict mode. |
| `lesson_type` | yes | `introduction`, `practice`, `integration`, `review`, `assessment`, `revisit`, `capstone` | Distinguishes first introduction and guided/independent practice from review and gate assessment. |
| `related_projects` | yes | `P-001` … `P-012`, optionally `P-NNN:M-NN` | Project IDs must exist in the registry. |
| `practical_exercises` | yes | list of `LAB-NNN` | Each must resolve to a discovered lab in strict mode. |
| `assessment_ids` | yes | list of `A-NNN` | Each must resolve to a discovered assessment in strict mode. |
| `effort_hours` | yes | positive number | Planning baseline is `5`; document deviations in the body. |
| `status` | yes | `NOT_STARTED`, `PLANNED`, `DRAFTED`, `REVIEWED`, `VERIFIED`, `BLOCKED` | `VERIFIED` requires evidence, not mere existence. |
| `build_context` | yes | non-empty string | What this day builds and where it sits in the journey. |
| `project_application` | yes | non-empty string | Must connect to a real project milestone. |
| `transfer_from` | yes | `DAY-NNN` or entry text | Must not be empty. |
| `transfer_to` | yes | `DAY-NNN` or exit text | Must not be empty. |
| `recall_prompts` | yes | list of non-empty prompts | Used for spaced retrieval and the Transfer section. |
| `integration_checkpoint` | yes | non-empty string | Observable test/check linking to prior work. |
| `failure_experiment` | yes | non-empty string | Deliberate failure, observation and fix. |

There is no `pathway` or `extension_group` field: the curriculum is one
integrated 430-day journey. Stage and module come from the registry; do not
hand-assign day ranges.

Do not use a `day_id` for anything except a single lesson. Do not reuse an ID
after it has been published. Only the lesson's main `README.md` carries the
`day_id` front matter; `starter/`, `solution/` and `tests/` files must not repeat
it. Keep learner-facing material and the instructor solution separate.

## 1. Context — the problem

Describe the real problem, why it matters and where the skill is used. Must
agree with `build_context`.

## 2. Measurable learning outcomes

- \[Learner can...\]
- \[Learner can...\]

## 3. Prerequisites

- \[Lesson IDs and required tools; must match the metadata list\]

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

Ask recall, reasoning, comparison and transfer questions. Include the
`recall_prompts` from the metadata.

## 13. Completion criteria

- [ ] Explain the concept without copying.
- [ ] Complete guided work.
- [ ] Attempt the independent challenge.
- [ ] Test normal and failure cases.
- [ ] Diagnose an issue and explain a trade-off.
- [ ] Complete the Transfer to the Next Build step.
- [ ] Save a meaningful Git checkpoint.

## 14. Assessment evidence

Assessment ID(s), evidence to submit and pass rule from
`ASSESSMENT-STRATEGY.md`. Must agree with `assessment_ids` in the metadata.

## 15. Project connection

Project ID, milestone ID and how this concept is reused. Must agree with
`related_projects` and `project_application` in the metadata.

## 16. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
|                   |                      |                           |

## 17. Transfer to the Next Build

- **Transfer from:** previous day/entry capability this build relies on.
- **Transfer to:** the next day/exit capability this build unlocks.
- **Recall prompts:** 2–4 questions to revisit later.
- **Integration checkpoint:** the observable test linking this day to prior
  and project work.
- **Failure experiment:** what to break deliberately, what to observe, and how
  to fix and record it.

Must agree with the transfer metadata in the front matter.

## 18. Git checkpoint

Suggested commit: `learn: complete DAY-NNN [topic]`.

## 19. Instructor solution

Keep the complete solution in a separate `solution/` location, after the
learner-facing task. Include reasoning, tests and alternatives.
