# Source Audit Template

Produce this audit **before generating lessons or project code**. It is the
bridge between the eight authoritative source documents and every generated
artifact. The audit exposes contradictions and missing mappings; it must not
silently resolve them.

## Outputs

| Artifact | Purpose |
|---|---|
| `reference/SOURCE-AUDIT.md` | Human-readable audit (this template). |
| `reference/source-audit.csv` | Machine-readable per-source audit: sections, revision, requirements, evidence-backed mapped days, conflicts and explicit review state. |
| `reference/topic-traceability.csv` | One row per discipline → first introduction/practice/project/assessment milestones. |
| `reference/new-topics-traceability.csv` | One row per AI engineering topic (AT-01–AT-11) → introduction, practice, project, assessment, reinforcement. |
| `reference/project-traceability.csv` | One row per project → sequence, prerequisites, days, milestones, evidence. |
| `reference/requirement-traceability.csv` | One row per requirement → source section, IDs and resolution status. |
| `reference/requirement-evidence.csv` | One row per requirement↔day evidence link with source section, outcome, practical, assessment, milestone, authoring/evidence/review/verification states and verification evidence. |
| `reference/SOURCE-DECISIONS.md` | Every conflict/ambiguity with an ID and resolution status. |

## 1. Audit metadata

```yaml
audit_date: YYYY-MM-DD
auditor: "[agent or contributor]"
sources_read:
  - MASTER-CURRICULUM.md
  - PROJECT-MAP.md
  - CONCEPT-DEPENDENCY-MAP.md
  - TECH-STACK-STRATEGY.md
  - ASSESSMENT-STRATEGY.md
  - LEARNING-METHODOLOGY.md
  - CONTRIBUTING.md
  - README.md
status: IN_PROGRESS        # IN_PROGRESS | COMPLETE | BLOCKED
open_conflicts: 0
```

## 2. Requirement traceability table

One row per curriculum requirement or source section. Do not invent IDs; use
stable IDs from `reference/curriculum-registry.json`.

| Requirement ID | Source document | Source section | Curriculum requirement | Discipline ID(s) | Planned lesson IDs | Practical exercise IDs | Assessment IDs | Related project IDs | Ambiguity / conflict |
|---|---|---|---|---|---|---|---|---|---|
| REQ-001 | MASTER-CURRICULUM.md | M07 | Accessibility requirements | D-004 | DAY-0NN | LAB-0NN | A-0NN | P-002 | none |
| REQ-002 | MASTER-CURRICULUM.md | M17 | Data contracts and lineage | D-015 | DAY-2NN | LAB-0NN | A-0NN | P-011 | none |

Rules:

- A requirement with no lesson, lab, assessment or project is a **gap**, not a
  pass. Record the gap.
- Do not create empty placeholder lessons to fill a row. Leave IDs blank and mark
  the row `BLOCKED` with the missing dependency.
- `Ambiguity / conflict` links to a decision ID in
  `reference/SOURCE-DECISIONS.md` when one exists.

## 3. Discipline coverage summary

Every one of the 25 disciplines must have lesson, practical and assessment
evidence. Mark first introduction versus later deepening.

| Discipline ID | Name | First lesson (introduction) | Revisit lesson(s) | Practical exercise(s) | Assessment(s) | Project(s) | Status |
|---|---|---|---|---|---|---|---|
| D-001 | Product discovery and requirements engineering | | | | | | NOT_STARTED |

`reference/topic-traceability.csv` must contain a matching row per discipline.
The validator requires these columns:
`discipline_id, discipline_name, lesson_ids, practical_ids, assessment_ids,
project_ids, first_mention, first_introduction, first_guided_practice,
first_independent_practice, first_project_application, first_assessment,
later_reinforcement, notes`.

## 4. Project traceability

Use `PROJECT-MAP.md` as the authority for project identity.

| Project ID | Exact source name | Sequence | Prerequisites | Learning milestones | Engineering milestones | Production milestones | Required cross-cutting evidence | Assessment evidence | Status |
|---|---|---|---|---|---|---|---|---|---|
| P-001 | Personal Finance Manager | 1 | — | | | | | | NOT_STARTED |

`reference/project-traceability.csv` must contain columns:
`project_id, project_name, sequence, prerequisites, stage, source_modules,
related_days, milestones, disciplines, assessment_ids, status`. Sequences are
unique 1–12, prerequisites must have lower sequences, P-011 precedes P-007 and
P-012 precedes P-010.

## 5. Prerequisite and sequencing check

- List each prerequisite edge you intend to rely on and confirm it is in
  `CONCEPT-DEPENDENCY-MAP.md`.
- Confirm the source sequencing rules: product discovery before professional
  API/architecture, SQL before ORM, JavaScript before React, Docker before
  Kubernetes, modular monolith before microservices, data pipelines before RAG,
  ML fundamentals before model selection, transformer fundamentals before LLM
  APIs, direct LLM APIs and early evaluation before agents, context/harness
  before agent orchestration, retrieval evaluation/fine-tuning/inference
  optimization before production AI operations.
- Flag any planned lesson that depends on a concept not yet introduced.

## 6. Gaps and conflicts

For every gap or contradiction:

1. State the exact source sections.
2. State the impact on days, disciplines, projects or assessments.
3. Apply the precedence order from `agent-spec/SOURCE-OF-TRUTH.md`.
4. Record a decision ID in `reference/SOURCE-DECISIONS.md`.
5. Do not edit authoritative scope to make the audit pass.

| Gap/conflict ID | Description | Affected requirement | Decision | Status |
|---|---|---|---|---|
| C-001 | Core module table sums to 298 vs stated 300 | REQ day allocation | Retain 300; track owner decision in SOURCE-DECISIONS | OPEN |

## 7. Completion criteria

The audit is complete only when:

- [ ] All eight source documents are read and cited.
- [ ] Exactly 430 integrated days across 33 modules are allocated (or gaps are recorded); there is no separate extension pathway.
- [ ] All 12 projects are present, ordered, and mapped with valid prerequisites.
- [ ] All 25 disciplines have lesson, practical, assessment and project milestones.
- [ ] All 11 AI engineering topics have introduction, practice, project and assessment milestones.
- [ ] Prerequisite edges are consistent with the dependency map.
- [ ] Every conflict is recorded with an ID and status.
- [ ] No IDs were invented; all IDs resolve in the registry.

Every source row and requirement-evidence row has an explicit review
state. Start at `NOT_REVIEWED`/`INSPECTED`; only a named human reviewer
with an ISO `review_date` may set `REVIEWED`/`APPROVED` or
`REVIEWED_APPROVED`. Planned content is never approved and validator
runs never grant approval. Mapped days must be backed by a
`requirement-evidence.csv` row for that source, not by module membership.

Run `python tools/validate_curriculum.py --planned` after producing the audit.
In structural mode unresolved future content is a warning; in `--planned` mode
planning artifacts must be complete and consistent; `--authored` additionally
requires real instructional content in every `AUTHORED` day; in `--strict` mode
all generated content is required. The generated `reference/SOURCE-AUDIT.md`
remains `status: PARTIAL` until lessons and project specs exist; never set it
to `COMPLETE` early.
