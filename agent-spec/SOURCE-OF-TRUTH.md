# Source-of-Truth Map

| Source file | Authority |
|---|---|
| `MASTER-CURRICULUM.md` | Required scope, module order, 300 + 30 day allocation, graduate outcomes |
| `PROJECT-MAP.md` | The 12 projects, their purpose, modules and skill mapping |
| `CONCEPT-DEPENDENCY-MAP.md` | Prerequisite relationships and learning order |
| `TECH-STACK-STRATEGY.md` | Primary stack, alternatives, technology sequencing and version policy |
| `ASSESSMENT-STRATEGY.md` | Daily/module/project gates, scoring, critical overrides and graduation evidence |
| `LEARNING-METHODOLOGY.md` | Learner assumptions, five-hour day, lesson structure, project stages and revision |
| `CONTRIBUTING.md` | Code quality, safety, security, privacy, testing and documentation rules |
| `README.md` | Repository entry point and overview |

## Precedence

Use the Master Curriculum for scope and days; Project Map for project identity;
Dependency Map for prerequisites; Tech Stack Strategy for technology choices;
Assessment Strategy for pass rules; Learning Methodology for pedagogy;
Contributing for safety and quality. README is navigation only.

A higher-precedence document governs its own subject area. A conflict between
documents is never resolved by deleting scope, reducing days, dropping a project
or downgrading a discipline.

## Stable IDs

`reference/curriculum-registry.json` records canonical counts and stable IDs:

- Days: `DAY-001` … `DAY-330`
- Projects: `P-001` … `P-012`
- Disciplines: `D-001` … `D-025`
- Lessons may also reference `LAB-NNN` practicals and `A-NNN` assessments.

IDs are unique and never reused. Lessons, projects, labs and assessments carry
their IDs in YAML front matter, as defined in `LESSON-TEMPLATE.md` and
`PROJECT-TEMPLATE.md`.

## Conflict handling

Do not silently reconcile conflicts. For each one:

1. Quote the exact sections and state the impact.
2. Apply the precedence above to choose a working interpretation.
3. Record the conflict, impact, interpretation and owner action in
   `reference/SOURCE-DECISIONS.md` with an ID (for example `C-001`).
4. Keep the authoritative file unchanged unless the curriculum owner explicitly
   authorizes an edit.
5. Reference the decision ID from the audit/traceability row.

`reference/SOURCE-DECISIONS.md` already records `C-001` (the core module table
sums to 298 while the stated core total is 300). Until the owner resolves it, the
300-day total remains controlling and no generator may invent the missing days.

Do not resolve an unresolved source decision by fabricating content, lowering a
count, or marking incomplete work as verified.

## Traceability

Every lesson records its day ID, pathway, module, extension group, learning
outcomes, prerequisite lesson IDs, mandatory discipline IDs, practical exercise
IDs, assessment IDs, related project/milestone IDs and status (see
`LESSON-TEMPLATE.md`). Every project milestone records its source project,
related course days, prerequisites, disciplines and acceptance evidence.

The source audit required by `SOURCE-AUDIT-TEMPLATE.md` connects source document
→ section → requirement → discipline → lesson → practical → assessment →
project → unresolved ambiguity. `tools/validate_curriculum.py` checks that these
references resolve.
