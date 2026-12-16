# Course Generation Specification

## Fixed constraints

-   Full-Stack AI Engineer: one integrated journey of 430 study days /
    2,150 focused hours across Stages A–I and 33 modules. There is no
    separate extension pathway.
-   Five focused hours per study day as the planning baseline.
-   Learner begins without assumed professional programming experience.
-   Use Problem → Learn → Build → Test → Break → Improve → Explain →
    Transfer.
-   Use the source's weekly rhythm: five days of learning/practice,
    sixth day integration/review/assessment, then rest.

The non-negotiable counts and stable IDs live in
`reference/curriculum-registry.json`. The plan is produced by
`tools/generate_curriculum_plan.py`; do not hand-edit its outputs or renumber
IDs.

## Day index and metadata

Every day needs a `DAY-NNN` ID and the YAML front matter defined in
`LESSON-TEMPLATE.md`: title, stage (`A`–`I`), module (`1`–`33`),
mandatory-discipline IDs, prerequisites, lesson type
(`introduction`/`practice`/`integration`/`review`/`assessment`/`revisit`/
`capstone`), related project/milestone references, practical exercise IDs,
assessment IDs, effort hours, status, `review_status`, `reviewer`,
`review_date` and the seven transfer fields (`build_context`,
`project_application`, `transfer_from`, `transfer_to`, `recall_prompts`,
`integration_checkpoint`, `failure_experiment`).

Metadata rules:

-   IDs are unique and stable; `DAY-001`…`DAY-430` are never reused.
-   Stage and module must match the registry and `reference/DAY-MAP.csv`.
-   There is no `pathway` or `extension_group` field.
-   Every referenced lesson, lab, assessment and project ID must resolve.
-   Transfer fields must be non-empty and specific, never placeholders.
-   Empty lists are allowed only when the field genuinely has no value; never
    invent a reference to fill a field.

## Time structure

Use the source's five-hour guide: 45m problem/concept; 90m guided
implementation; 75m independent challenge; 45m testing/debugging; 30m
notes/active recall; 15m Git checkpoint. Deviate only with a documented
reason. Do not pad lessons.

## Lesson structure

Use `LESSON-TEMPLATE.md`: context, outcomes, prerequisites, vocabulary,
first-principles explanation, visual model where useful, small example,
five-hour learning plan, guided build, independent challenge,
tests/debugging, common mistakes, explain-back, completion criteria,
assessment evidence with an observable pass rule, project connection,
verified references, transfer and Git checkpoint. The folder must contain
`README.md`, `resources.md`, `starter/`, `solution/` and `tests/`; labs live
under `labs/lab-NNN/` and assessment material under `assessments/A-NNN/`.

## Sequencing

Respect the full dependency map and the registry sequencing constraints.
Examples: product discovery before professional API/architecture; SQL before
ORM; JavaScript before React; Docker before Kubernetes; modular monolith
before microservices; data pipelines before RAG; ML fundamentals before model
selection; transformer fundamentals before LLM APIs; direct LLM APIs and early
evaluation before agents; context/harness before agent orchestration;
retrieval evaluation, fine-tuning criteria and measured inference optimization
before production AI operations. Introduce topics in context, then revisit at
greater depth.

## Mandatory discipline coverage

Every one of the 25 disciplines and 11 AI engineering topics must have a
mapped lesson, practical lab/project milestone and assessment evidence. Mark
first introduction and later deepening separately. Record mappings in
`reference/topic-traceability.csv` and
`reference/new-topics-traceability.csv`; the validator fails validation when a
discipline or topic is missing lesson, practical or assessment evidence.

## Reviews

Review days prioritize rebuilding from memory, integration,
seeded-defect diagnosis, explanation and remediation---not large new
content dumps. The pilot review records what worked, what the learner
struggled with, which examples or tests were misleading, and the next
batch changes in `reference/PILOT-REVIEW-M03.md`.

## Version policy

Use official documentation for version-sensitive material. Record tested
versions and verification dates. Never invent package versions or
provider behavior. Prefer the primary stack.

## Validation

Run the focused lesson/lab/assessment tests, then
`python tools/validate_curriculum.py --planned`,
`python tools/validate_curriculum.py --authored` and
`python -m unittest tools/test_validate_curriculum.py -v` after each batch, and
`python tools/validate_curriculum.py --strict` only for final release
validation. The validator never fabricates content; a failing row must be fixed
or recorded as an open decision in `reference/SOURCE-DECISIONS.md`.
