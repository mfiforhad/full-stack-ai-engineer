# Generation Workflow

## Phase 0 --- Source audit

Read all eight source files completely. Extract exact module names/day
counts, topics, 30-day extension split, project names, prerequisite
edges, stack decisions and assessment rules. Create
`reference/source-audit.md`, `reference/topic-traceability.csv`, and
`reference/project-traceability.csv`.

## Phase 1 --- Course blueprint

Create `book/CURRICULUM-INDEX.md` and `book/DAY-MAP.csv`. Confirm
exactly 330 unique IDs (`DAY-001`...`DAY-330`), 300 core days, 30
extension days, extension allocation 6+10+10+4, all 25 disciplines
mapped, all 12 projects retained, and prerequisites respected. Do not
invent day allocations; extract them from the master source.

## Phase 2 --- Project blueprint

Create `projects/PROJECT-INDEX.md`, one `PROJECT-SPEC.md` per source
project, and `projects/PROJECT-DAY-TRACEABILITY.csv`. Each project has
learning, engineering and production-minded stages.

## Phase 3 --- Course foundations

Create start-here guides for environment setup, CLI/Git, debugging,
assessment, safety/privacy and the verified technology matrix. Only
include tools justified by the source stack.

## Phase 4 --- Lessons

Generate one module at a time, normally 3--6 days per batch. For each
day: resolve prerequisites; define outcomes; explain concepts; add
examples; guided implementation; independent challenge; tests/debugging;
explain-back questions; completion criteria; project links; and
references/version checks. Use the lesson template.

## Phase 5 --- Projects

Generate one project at a time: specification first, then repository
skeleton, learning version, engineering version, production-minded
additions where justified, tests and documentation. Keep solutions
separate from learner starter code.

## Phase 6 --- Assessments

Create daily retrieval, practical labs, weekly reviews, module gates,
project milestone rubrics, capstone defense and targeted remediation.
Preserve source scoring and critical overrides.

## Phase 7 --- Integration

Run all quality gates. Verify day count, project count, 25-discipline
coverage, cross-links, prerequisites, stack/version policy and safety.

## Batch report

List created files, scope, topics covered, commands/tests actually run,
unresolved issues and next batch. Never claim unrun checks passed.
