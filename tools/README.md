# Curriculum validation tools

`generate_curriculum_plan.py` is the single source of truth for the
integrated plan. `validate_curriculum.py` checks that the generated
planning artifacts and any generated content match the repository's
registry and rules. Both use only the Python standard library.

## Generate the plan

```bash
# Check the plan model and detect drift against committed artifacts (no writes)
python tools/generate_curriculum_plan.py --check

# Regenerate registry, day map, module allocation, index, traceability CSVs,
# content-conservation, duration justification, defect register and source audit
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
  `PLANNED`: authored days require non-empty objective, concepts,
  guided build, practical activity, independent challenge, testing,
  failure experiment, assessment evidence, integration checkpoint,
  project application, recall prompts and transfer metadata; planned
  days must carry an objective and concepts and explicit `PLANNED - ...`
  markers for pending activity text. `--authored` additionally rejects
  generic filler in planned-day instruction fields.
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
  accounted for at outcome level, with valid new day references, mapping
  status, rationale for unmapped/defect rows, and instructional evidence.
- `reference/duration-justification.csv`: a base 330-day block, one
  row for every added day `DAY-331`…`DAY-430`, and notes, with no
  duplicate day rows; evidence is required for each added day and the
  total matches the registry.
- `reference/requirement-traceability.csv`: source-document requirement
  rows with resolution status, day-level lesson/practical/assessment/
  milestone/project evidence, review status and verifier; `AUTHORED`/
  `ASSESSED`/`VERIFIED` require evidence, `VERIFIED` requires a
  `REVIEWED` record, and declared disciplines need day-level teaching or
  assessment evidence (no module-level inheritance).
- `reference/SOURCE-AUDIT.md`: generated audit naming all eight sources,
  authoring-status counts, coverage and decision pointers. `COMPLETE`
  is rejected while pending work remains, and an open decision is never
  silently closed.
- Generated lessons: required YAML fields plus non-empty transfer
  metadata and template sections.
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
python -m unittest tools/test_validate_curriculum.py -v
```
