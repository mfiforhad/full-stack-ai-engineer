# Curriculum validation tools

`generate_curriculum_plan.py` is the single source of truth for the
integrated plan. `validate_curriculum.py` checks that the generated
planning artifacts and any generated content match the repository's
registry and rules. Both use only the Python standard library.

## Generate the plan

```bash
# Check the plan model and detect drift against committed artifacts (no writes)
python tools/generate_curriculum_plan.py --check

# Regenerate the registry, day map, module allocation, index and every
# traceability/conservation/audit artifact (including requirement-evidence.csv,
# source-audit.csv, duration-justification.csv, DEFECT-REGISTER.md and SOURCE-AUDIT.md)
python tools/generate_curriculum_plan.py
```

`--check` builds the model in a temporary directory, compares every generated
artifact byte-for-byte with the committed copy, and exits `1` on any missing or
stale file. It never writes, so CI can run it safely on a clean checkout.

Never hand-edit generated artifacts. Edit the generator, regenerate, then
validate.

## Validate

```bash
# Structural mode: tolerate not-yet-authored planning content
python tools/validate_curriculum.py
python tools/validate_curriculum.py --structural   # explicit alias

# Planning gate: require complete, consistent planning artifacts
python tools/validate_curriculum.py --planned

# Authored gate: every AUTHORED day has real instructional content (no filler)
python tools/validate_curriculum.py --authored

# Final release validation: require complete generated lessons/projects
python tools/validate_curriculum.py --strict

# Select strict only when curriculum_status is "complete"
python tools/validate_curriculum.py --auto
```

Exit codes:

| Code | Meaning |
|---|---|
| `0` | No errors. Warnings may still be present. |
| `1` | One or more validation errors. |
| `2` | Validator could not run (missing/invalid registry). |

`CURRICULUM_STRICT=1` also forces strict mode.

## What it validates

- Registry schema version 2, with no legacy `core`/`extension`/
  `extension_group`/`pathway` keys.
- Counts derived from the module list: 430 days, 2,150 hours, 33 modules,
  12 projects, 55 milestones, 25 disciplines, 11 AI topics.
- `reference/DAY-MAP.csv`: 430 ordered unique `DAY-001`…`DAY-430` rows,
  per-module row counts matching the registry, valid stage/module,
  positive study hours, and valid discipline/topic/project/assessment
  references. Each day carries an `authoring_status` of `AUTHORED` or
  `PLANNED` plus an explicit `review_status` (`NOT_REVIEWED`,
  `REVIEW_REQUIRED`, `REVIEWED`, `APPROVED`), `reviewer` and
  `review_date`. Validation never promotes content: `REVIEWED`/`APPROVED`
  require a named human reviewer and ISO date, planned days cannot be
  approved, and reviewer metadata is rejected on unreviewed days.
  Authored days require distinct observable learning outcomes that use
  the day's content, content-aligned practical work (artifact id, not
  generic text), testing/failure/assessment evidence, recall prompts
  and integration checkpoints, with duplicate/copied template checks.
  Planned days must carry explicit `PLANNED - ...` markers; `--authored`
  rejects filler in planned-day fields.
- Day dependency graph: explicit prerequisite day IDs (no implicit
  previous-day or assessment fallback), no forward references or cycles,
  and transfer targets that are real later days or milestones whose
  concepts the transfer justifies. `transfer_concept` must come from the
  source day's concepts, and un-justified next-day or same-concept hops
  are rejected.
- `reference/MODULE-ALLOCATION.csv`: 33 modules whose day counts,
  ranges and total match the registry.
- `CURRICULUM-INDEX.md`: states canonical counts and includes the
  Transfer to the Next Build section.
- `reference/topic-traceability.csv`: one row per discipline with
  non-empty lesson/practical/assessment/project references and ordered
  introduction→guided→independent milestones.
- `reference/new-topics-traceability.csv`: one row per AI topic
  (AT-01–AT-11) whose module and project match the registry, with valid
  day milestones, ordered many-to-many reinforcement days after the
  introduction, and an assessment.
- `reference/project-traceability.csv`: 12 projects with unique
  contiguous sequences 1–12, valid acyclic prerequisites, valid related
  days, project disciplines backed by milestone and day-level evidence,
  and the hard order P-011 before P-007 and P-012 before P-010.
- Registry `project_milestones`: unique canonical IDs, valid
  project/module/discipline references, day ranges inside the owning
  module, phases in learning/engineering/production, exactly one
  `completion` milestone per project (latest, building on a
  non-completion milestone), at most one `preparation` milestone
  (earliest, no prerequisites), prerequisite milestones in no later
  module (and earlier day within the same module), acyclic milestone
  prerequisites, and at least one milestone per project. Project
  prerequisites must be backed by milestone-level dependencies.
- `reference/content-conservation.csv`: all 330 original outcomes are
  accounted for at outcome level with the old instructional content,
  new learning outcomes, practical activities, assessment evidence,
  preservation decision, mapping relationship, explanation and review
  state. `PRESERVED` targets require real outcomes/assessment evidence
  when the target is authored and must share a listed concept; `SPLIT`
  needs at least two targets, `MERGED` exactly one, `REORDERED` must not
  point at its original day, `NOT_YET_MAPPED` needs a rationale and no
  target, and `OLD-221` must remain explicitly `NOT_YET_MAPPED`.
- `reference/duration-justification.csv`: a base 330-day block, one
  day-specific row for every added day `DAY-331`…`DAY-430`, and notes,
  with no duplicate rows. Every added day must name a known
  requirement, an allowed category, competency, why it is dedicated,
  why existing days cannot carry it, prerequisites, practical
  deliverable, independent practice, assessment method, project
  integration and artifact/assessment/topic evidence.
- `reference/requirement-traceability.csv` and
  `reference/requirement-evidence.csv`: source-document requirement
  rows plus one day-level evidence row per selected day with source
  section, learning outcome, practical activity, assessment id and
  criterion, milestone, evidence description, authoring/evidence/review
  and verification states. `AUTHORED` rows must cite authored days with
  real content; `PLANNED` rows may not fabricate outcomes; `ASSESSED`
  needs an assessment; `VERIFIED` needs a named reviewer and
  verification evidence; disciplines, projects and lesson ids must agree
  with actual day content rather than module membership.
- `reference/SOURCE-AUDIT.md` and `reference/source-audit.csv`:
  machine-readable audit of all eight sources plus the ten `agent-spec`
  documents, with sections, revision, requirement ids, evidence-backed
  mapped days, projects, milestones, conflicts, review state and
  outstanding work. Source review states advance explicitly
  (`NOT_INSPECTED` → `INSPECTED` → `REQUIREMENTS_EXTRACTED` →
  `REQUIREMENTS_MAPPED` → `CONFLICTS_UNRESOLVED` →
  `REVIEWED_APPROVED`). `COMPLETE` is rejected unless every source is
  `REVIEWED_APPROVED` with reviewer/date, all lessons exist and every
  requirement is `VERIFIED`.
- Registry `project_milestones`: in addition to module/day ranges,
  `start_day`/`end_day` must agree with module start plus offsets,
  prerequisites must finish before dependants start, and at least one
  day in the milestone range must apply its project and name the
  milestone for transfer.
- Review-state workflow: generated content starts `NOT_REVIEWED`;
  `REVIEWED` and `APPROVED` are human review decisions only and require
  `reviewer` plus an ISO `review_date`. No validator run approves
  content, and `NOT_REVIEWED`/`REVIEW_REQUIRED` must not carry reviewer
  metadata.
- Manifest audit (`--manifest-audit`): checks every explicit inline-code file deliverable in `agent-spec/OUTPUT-MANIFEST.md`, reports missing files, counts complete declared lesson packages and project specs, and flags project-spec overproduction.
- Delivery audit (`--delivery-audit`): reports authored day-plan count separately from complete lesson-package count; every AUTHORED day must declare a lesson path, and each declared package must contain README.md, resources.md, starter/, solution/ and tests/. This gate intentionally fails when authored planning rows have no delivered lesson package.
- Generated lessons: required YAML fields, `review_status`/review metadata,
  non-empty transfer metadata that matches the body, and the full template
  sections. Each authored lesson must have a declared `lesson_path` whose
  folder contains `README.md`, `resources.md`, `starter/`, `solution/` and
  `tests/`; missing paths or resources fail authored validation.
- Lesson content checks: measurable outcomes use observable verbs, the
  first-principles explanation is substantive, vocabulary is complete, the
  example has runnable code and expected output, five-hour and guided plans
  are present, testing covers normal/invalid/boundary cases, debugging names
  reproduction and hypotheses, common mistakes and completion criteria exist,
  assessment evidence has an observable pass rule, and references record a
  tested version and ISO date.
- Generated projects: required metadata, all three stages, the
  cross-cutting checklist and template sections.
- Internal Markdown links resolve.
- Every deliverable listed in `agent-spec/OUTPUT-MANIFEST.md` exists
  (strict only).

No mode invents lessons, projects, mappings or evidence.

## Where metadata comes from

- Lessons: YAML front matter in any Markdown file under `book/` with a
  `day_id`, using `agent-spec/LESSON-TEMPLATE.md`.
- Projects: `projects/**/PROJECT-SPEC.md`, using
  `agent-spec/PROJECT-TEMPLATE.md`.
- Components: `reference/curriculum-registry.json` (canonical IDs,
  counts, modules, sequencing, project order) and the generated CSVs.

## Tests

```bash
# Validator and generator regression tests
python -m unittest tools/test_validate_curriculum.py -v

# Run each declared lesson's tests and its corresponding lab tests
python tools/test_authored_packages.py
```

The authored-package runner executes each lesson and lab in a separate
standard-library unittest process. It discovers lesson paths and practical
IDs from DAY-MAP.csv, so newly declared authored packages are included
without maintaining a second list.
