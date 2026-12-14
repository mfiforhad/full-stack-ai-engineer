# Course Generation Specification

## Fixed constraints

-   Full-Stack AI Engineer: 330 study days / 1,650 focused hours.
-   300-day core plus the 30-Day Mandatory Extension (required, not optional).
-   Five focused hours per study day as the planning baseline.
-   Learner begins without assumed professional programming experience.
-   Use Problem → Learn → Build → Test → Break → Improve → Explain.
-   Use the source's weekly rhythm: five days of learning/practice,
    sixth day integration/review/assessment, then rest.

The non-negotiable counts and stable IDs live in
`reference/curriculum-registry.json`. Do not renumber them.

## Day index and metadata

Every day needs a `DAY-NNN` ID and the YAML front matter defined in
`LESSON-TEMPLATE.md`: title, pathway (`core`/`extension`), module, extension
group, mandatory-discipline IDs, prerequisites, lesson type
(`introduction`/`revisit`/`review`/`capstone`), related project/milestone
references, practical exercise IDs, assessment IDs, effort hours and status.

Metadata rules:

-   IDs are unique and stable; `DAY-001`…`DAY-330` are never reused.
-   Core lessons use `module: 1`–`20` and `extension_group: null`.
-   Extension lessons use `module: 0` and `extension_group: A`–`D` matching the
    required 6 + 10 + 10 + 4 allocation.
-   Every referenced lesson, lab, assessment and project ID must resolve.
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
guided build, independent challenge, tests/debugging, common mistakes,
explain-back, completion criteria, assessment evidence, project
connection, references and Git checkpoint.

## Sequencing

Respect the full dependency map. Examples of source sequencing: SQL
before ORM; JavaScript before React; Docker before Kubernetes; modular
monolith before microservices; direct LLM APIs before agent frameworks.
Introduce topics in context, then revisit at greater depth.

## Mandatory discipline coverage

Every one of the 25 disciplines in root `AGENTS.md` must have a mapped
lesson, practical lab/project milestone and assessment evidence. Mark first
introduction and later deepening separately. Record the mapping in
`reference/topic-traceability.csv`; the validator fails strict validation when a
discipline is missing lesson, practical or assessment evidence.

## Reviews

Review days prioritize rebuilding from memory, integration,
seeded-defect diagnosis, explanation and remediation---not large new
content dumps.

## Version policy

Use official documentation for version-sensitive material. Record tested
versions and verification dates. Never invent package versions or
provider behavior. Prefer the primary stack.

## Validation

Run `python tools/validate_curriculum.py` after each batch and
`python tools/validate_curriculum.py --strict` only for final validation. The
validator never fabricates content; a failing row must be fixed or recorded as
an open decision in `reference/SOURCE-DECISIONS.md`.
