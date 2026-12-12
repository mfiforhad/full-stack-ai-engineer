# Course Generation Specification

## Fixed constraints

-   Full-Stack AI Engineer: 330 study days / 1,650 focused hours.
-   300-day core plus mandatory 30-day extension.
-   Five focused hours per study day as the planning baseline.
-   Learner begins without assumed professional programming experience.
-   Use Problem → Learn → Build → Test → Break → Improve → Explain.
-   Use the source's weekly rhythm: five days of learning/practice,
    sixth day integration/review/assessment, then rest.

## Day index

Every day needs stable `DAY-NNN` ID, core/extension label, exact source
module and position, title, measurable outcomes, prerequisites, topic
tags, mandatory-discipline IDs, lesson type, estimated time,
project/milestone links, assessment evidence and status.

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
day, practical lab/project milestone and assessment evidence. Mark first
introduction and later deepening separately.

## Reviews

Review days prioritize rebuilding from memory, integration,
seeded-defect diagnosis, explanation and remediation---not large new
content dumps.

## Version policy

Use official documentation for version-sensitive material. Record tested
versions and verification dates. Never invent package versions or
provider behavior. Prefer the primary stack.
