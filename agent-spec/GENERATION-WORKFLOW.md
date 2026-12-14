# Generation Workflow

## Phase 0 --- Source audit

Read all eight source files completely. Extract exact module names/day counts,
topics, 30-Day Mandatory Extension split, project names, prerequisite edges,
stack decisions and assessment rules.

Use `agent-spec/SOURCE-AUDIT-TEMPLATE.md`. Create:

- `reference/SOURCE-AUDIT.md`
- `reference/topic-traceability.csv` (one row per discipline)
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

Create `CURRICULUM-INDEX.md`, `reference/DAY-MAP.csv` and
`reference/MODULE-ALLOCATION.csv`. Confirm exactly 330
unique IDs (`DAY-001`...`DAY-330`), 300 core days, 30 extension days, extension
allocation 6+10+10+4, all 25 disciplines mapped, all 12 projects retained, and
prerequisites respected. Do not invent day allocations; extract them from the
master source. IDs and counts are canonical in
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

1. Run the structural validator after every batch:

   ```bash
   python tools/validate_curriculum.py
   ```

2. Before declaring the curriculum complete, run final validation:

   ```bash
   python tools/validate_curriculum.py --strict
   ```

   Strict mode requires 330 continuous days, the 6+10+10+4 split, 12 project
   specifications, complete discipline traceability, resolved references and all
   manifest deliverables. Set `curriculum_status` to `"complete"` in
   `reference/curriculum-registry.json` only when that is true; `--auto` then
   enforces strict mode automatically.

3. Run `agent-spec/QUALITY-GATES.md` and reconcile every warning.

## Batch report

List created files, scope, topics covered, commands/tests actually run, validator
result, unresolved issues and next batch. Never claim unrun checks passed.
