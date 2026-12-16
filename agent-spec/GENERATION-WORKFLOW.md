# Generation Workflow

## Phase 0 --- Source audit

Read all eight source files completely. Extract exact module names/day counts,
topics, the integrated stage/module layout, the 11 AI engineering topics,
project names, prerequisite edges, stack decisions and assessment rules.

Use `agent-spec/SOURCE-AUDIT-TEMPLATE.md`. Create:

- `reference/SOURCE-AUDIT.md`
- `reference/topic-traceability.csv` (one row per discipline)
- `reference/new-topics-traceability.csv` (one row per AI engineering topic)
- `reference/project-traceability.csv` (one row per project)
- `reference/requirement-traceability.csv` (one row per requirement)
- `reference/SOURCE-DECISIONS.md` entries for every conflict or ambiguity

The audit must connect source document → source section → curriculum requirement
→ discipline ID → planned lesson IDs → practical exercise IDs → assessment IDs →
related project IDs → unresolved ambiguities. Do not silently resolve a
contradiction; record it using the `agent-spec/SOURCE-OF-TRUTH.md` hierarchy. Do
not generate lessons until the audit exposes the gaps and the blueprint is
checked.

## Phase 1 --- Course blueprint

Edit `tools/generate_curriculum_plan.py`, then run
`python tools/generate_curriculum_plan.py --check` and
`python tools/generate_curriculum_plan.py` to create
`CURRICULUM-INDEX.md`, `reference/DAY-MAP.csv`,
`reference/MODULE-ALLOCATION.csv` and the traceability CSVs. Confirm exactly
430 unique IDs (`DAY-001`...`DAY-430`), 33 modules across Stages A–I, all 25
disciplines and all 11 AI topics mapped, all 12 projects retained with the
required ordering (P-011 before P-007; P-012 before P-010), and prerequisites
respected. Never hand-edit generated artifacts; IDs and counts are canonical in
`reference/curriculum-registry.json`.

## Phase 2 --- Project blueprint

Create `projects/PROJECT-INDEX.md`, one `PROJECT-SPEC.md` per source project, and
`projects/PROJECT-DAY-TRACEABILITY.csv`. Each project has learning, engineering
and production-minded stages plus the cross-cutting engineering checklist from
`agent-spec/PROJECT-TEMPLATE.md`.

## Phase 3 --- Course foundations

Create start-here guides for environment setup, CLI/Git, debugging, assessment,
safety/privacy and the verified technology matrix. Only include tools justified
by the source stack.

## Phase 4 --- Lessons

Generate one module at a time, normally 3--6 days per batch. For each day:
resolve prerequisites; define outcomes; explain concepts; add examples; guided
implementation; independent challenge; tests/debugging; explain-back questions;
completion criteria; project links; and references/version checks. Use
`agent-spec/LESSON-TEMPLATE.md`, including its required YAML metadata block.

Day-level planning metadata lives in the generator's authored day content and
is exposed in `reference/DAY-MAP.csv` with `authoring_status`:
`AUTHORED` means the objective, concepts, guided build, practical and
independent work, testing, failure experiment, assessment evidence,
integration checkpoint, project application, recall prompts and transfer
fields are real; `PLANNED` means objective/concepts are set but activity text
is an explicit `PLANNED - ...` marker waiting for authoring. Do not add generic
filler to pass the validator; add authored content or leave the day `PLANNED`.

Each authored lesson also needs `review_status: NOT_REVIEWED`, empty
`reviewer`/`review_date` until a named human review occurs, a `lesson_path`
declared in `reference/DAY-MAP.csv`, and a folder containing `README.md`,
`resources.md`, `starter/`, `solution/` and `tests/`. The lesson body must
contain the template sections, measurable outcomes, substantive explanation,
example with expected output, five-hour plan, normal/invalid/boundary tests,
debugging routine, common mistakes, assessment evidence with an observable
pass rule, verified references, and a transfer section whose values exactly
match the front matter. Keep the instructor solution out of the starter.

## Phase 5 --- Projects

Generate one project at a time: specification first, then repository skeleton,
learning version, engineering version, production-minded additions where
justified, tests and documentation. Complete the cross-cutting engineering
checklist honestly. Keep solutions separate from learner starter code.

## Phase 6 --- Assessments

Create daily retrieval, practical labs, weekly reviews, module gates, project
milestone rubrics, capstone defense and targeted remediation. Preserve source
scoring and critical overrides. Record `assessment_id`, disciplines and related
days so references resolve.

## Phase 7 --- Integration and validation

1. Run the planning validator and unit tests after every batch:

   ```bash
   python tools/validate_curriculum.py --planned
   python tools/validate_curriculum.py --authored
   python -m unittest tools/test_validate_curriculum.py -v
   ```

   `--planned` checks planning artifacts, the explicit day dependency graph,
   outcome-level content conservation, per-day duration justification,
   requirement resolution evidence, milestone kinds/prerequisites and the
   source audit. `--authored` additionally checks that every `AUTHORED` day
   has non-empty instructional content and that no planned day contains
   fabricated filler.

2. Run the focused lesson, lab, starter/solution and assessment tests for the
   batch. Record the exact commands and actual results; do not claim a check
   that was not run.

3. Review the batch as a pilot before scaling the pattern:

   - Did the learner get a real attempt before a full solution?
   - Are all five hours accounted for and productive?
   - Do the examples run with the documented version?
   - Do normal, invalid, boundary, Unicode/aliasing (where applicable) and
     failure-experiment cases work?
   - Does each transfer point to a real later day or milestone?
   - Are the labs and assessment genuinely distinct from the lesson examples?
   - Record defects and pedagogical observations in
     `reference/PILOT-REVIEW-M03.md` and `reference/DEFECT-REGISTER.md`.

4. Before declaring release completion, run final validation:

   ```bash
   python tools/validate_curriculum.py --strict
   ```

   Strict mode requires 430 continuous days, 33 module allocations, 12 project
   specifications, complete discipline and AI-topic traceability, complete
   authored day metadata (no `PLANNED` activity left), resolved references and
   all manifest deliverables. Set
   `curriculum_status` to `"complete"` in `reference/curriculum-registry.json`
   only when that is true; `--auto` then enforces strict mode automatically.

5. Run `agent-spec/QUALITY-GATES.md` and reconcile every warning.

## Batch report

List created files, scope, topics covered, commands/tests actually run, validator
result, unresolved issues and next batch. Never claim unrun checks passed.
