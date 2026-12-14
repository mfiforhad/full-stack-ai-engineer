# Full-Stack AI Course & Project Generator Agent

This package equips an AI coding agent to author the full 330-day Full-Stack AI
Engineer course and all 12 portfolio projects from the repository's eight
authoritative curriculum documents. It also defines how generated content is
audited and validated.

## Required source files

Keep these in the repository root: `MASTER-CURRICULUM.md`, `PROJECT-MAP.md`,
`CONCEPT-DEPENDENCY-MAP.md`, `TECH-STACK-STRATEGY.md`, `ASSESSMENT-STRATEGY.md`,
`LEARNING-METHODOLOGY.md`, `CONTRIBUTING.md`, and `README.md`.

The agent reads these files; it must not replace or silently modify them.
Generated material belongs in `book/`, `projects/`, `labs/`, `assessments/`, and
`reference/`.

## Canonical IDs and counts

`reference/curriculum-registry.json` is the machine-readable record of stable
IDs and non-negotiable counts: 300 core days, 30 extension days, 330 total,
12 projects (`P-001`…`P-012`) and 25 disciplines (`D-001`…`D-025`). Use it with
the templates; never renumber an ID after publication.

## Workflow

1. **Source audit** — read all eight sources and produce
   `reference/SOURCE-AUDIT.md`, `reference/topic-traceability.csv`,
   `reference/project-traceability.csv`,
   `reference/requirement-traceability.csv`, and any conflict entries in
   `reference/SOURCE-DECISIONS.md`. Use
   `agent-spec/SOURCE-AUDIT-TEMPLATE.md`.
2. **Course and project blueprints** — build the 330-day index and the 12-project
   index, confirming counts, extension allocation and prerequisites.
3. **Generation** — author one module (3–6 lessons) or one project milestone at a
   time using `LESSON-TEMPLATE.md` and `PROJECT-TEMPLATE.md`.
4. **Validation** — run the stage-appropriate validator after every batch and
   reconcile failures before continuing.

See `GENERATION-WORKFLOW.md` for the full sequence and
`COURSE-GENERATION-SPEC.md` / `PROJECT-GENERATION-SPEC.md` for content rules.

## Validation

```bash
# Structural mode while content is still being generated (CI default)
python tools/validate_curriculum.py

# Final validation of the complete 330-day / 12-project curriculum
python tools/validate_curriculum.py --strict

# Validator unit tests
python -m unittest tools/test_validate_curriculum.py -v
```

Strict mode requires exactly 330 continuous day IDs, the 6 + 10 + 10 + 4
extension split, 12 project specifications, complete discipline traceability,
resolved references and every manifest deliverable. The validator never
fabricates content; it reports errors and warnings separately. See
`tools/README.md` for details.

## Templates and specifications

- `SOURCE-OF-TRUTH.md` — authority hierarchy and conflict handling.
- `SOURCE-AUDIT-TEMPLATE.md` — traceability audit deliverable.
- `COURSE-GENERATION-SPEC.md` — 330-day course rules and metadata.
- `PROJECT-GENERATION-SPEC.md` — 12-project locks and requirements.
- `GENERATION-WORKFLOW.md` — end-to-end generation sequence.
- `LESSON-TEMPLATE.md` — required lesson metadata and sections.
- `PROJECT-TEMPLATE.md` — required project metadata and cross-cutting checklist.
- `QUALITY-GATES.md` — manual and automated gates.
- `OUTPUT-MANIFEST.md` — required deliverables.

## Install

Copy `AGENTS.md` into the repository root (or merge it into the existing root
agent instructions). Keep `agent-spec/`, `reference/curriculum-registry.json` and
`tools/` alongside it.

## Recommended repository structure

``` text
repo/
├── AGENTS.md
├── [eight authoritative source documents]
├── agent-spec/
├── reference/
│   ├── curriculum-registry.json
│   ├── SOURCE-DECISIONS.md
│   └── [audit and traceability outputs]
├── tools/
│   ├── validate_curriculum.py
│   ├── test_validate_curriculum.py
│   └── README.md
├── book/
├── projects/
├── labs/
├── assessments/
└── .github/workflows/
```

## First task

Read all source documents. Produce a source audit, a complete 330-day index, a
25-discipline traceability matrix, and a project-to-day map. Do not generate all
lesson bodies immediately. Validate the blueprint first, then generate one module
or a small batch at a time and one project milestone at a time.

## Non-negotiables

- 300 core days + the 30-Day Mandatory Extension = 330 days (1,650 hours).
- Extension allocation A=6, B=10, C=10, D=4.
- All 12 projects and all 25 disciplines remain mandatory.
- Every discipline maps to a lesson, a practical exercise and an assessment.
- Never fabricate lessons, evidence, references, versions or test results to pass
  validation.
