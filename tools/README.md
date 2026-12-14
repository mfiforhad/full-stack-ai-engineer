# Curriculum validation tools

`validate_curriculum.py` checks that generated curriculum content matches the
repository's source-of-truth documents and stable IDs. It uses only the Python
standard library, so no dependencies need to be installed.

## Run

```bash
# Structural mode: use while the curriculum is being generated (CI default).
python tools/validate_curriculum.py
python tools/validate_curriculum.py --structural   # explicit alias

# Final validation: requires the complete 330-day / 12-project curriculum.
python tools/validate_curriculum.py --strict

# Strict only after reference/curriculum-registry.json sets
# "curriculum_status": "complete".
python tools/validate_curriculum.py --auto
```

Exit codes:

| Code | Meaning |
|---|---|
| `0` | No errors. Warnings may still be present. |
| `1` | One or more validation errors. |
| `2` | Validator could not run (missing/invalid registry). |

`CURRICULUM_STRICT=1` also forces strict mode, which the GitHub Actions workflow
can set when the repository reaches the completion stage.

## What it validates

- The registry declares exactly 300 core days, 30 extension days, 330 total,
  12 projects and 25 disciplines.
- The planning index is internally consistent: `CURRICULUM-INDEX.md` states the
  non-negotiable counts; `reference/DAY-MAP.csv` has 330 ordered unique days with
  the correct 300/30 split and 6+10+10+4 extension groups;
  `reference/MODULE-ALLOCATION.csv` sums to 300 core and 30 extension.
- `reference/SOURCE-AUDIT.md`, `reference/project-traceability.csv` and
  `reference/requirement-traceability.csv` exist and satisfy their column and
  coverage rules.
- The extension allocation is exactly A=6, B=10, C=10, D=4.
- Lessons have all required YAML metadata fields with permitted values
  (`pathway`, `module`, `extension_group`, `lesson_type`, `status`).
- No duplicate `DAY-NNN`, `P-NNN`, `A-NNN` or `LAB-NNN` IDs.
- Prerequisite, project, lab and assessment references resolve.
- Projects declare all three stages and contain the 11-item cross-cutting
  engineering checklist.
- Every discipline row in `reference/topic-traceability.csv` maps to lessons,
  practical exercises and assessments, and every referenced ID exists.
- Internal Markdown links resolve.
- Every deliverable listed in `agent-spec/OUTPUT-MANIFEST.md` exists (strict).
- Strict mode requires all `DAY-001` … `DAY-330` IDs and exactly 12
  `PROJECT-SPEC.md` files.

Structural mode downgrades not-yet-generated content to warnings so CI does not
treat an unfinished curriculum as complete. It never invents lessons, projects,
mappings or evidence.

## Where metadata comes from

- Lessons: YAML front matter in `book/**/README.md` (any Markdown file with a
  `day_id`), using `agent-spec/LESSON-TEMPLATE.md`.
- Projects: `projects/**/PROJECT-SPEC.md`, using
  `agent-spec/PROJECT-TEMPLATE.md`.
- Labs: Markdown under `labs/` with `lab_id`, `title`, `disciplines`.
- Assessments: Markdown under `assessments/` with `assessment_id`, `title`,
  `disciplines`, `status`.
- Canonical IDs and counts: `reference/curriculum-registry.json`.
- Discipline traceability: `reference/topic-traceability.csv`
  (separate multiple IDs in a cell with `;` or `,`).

## Tests

```bash
python -m unittest tools/test_validate_curriculum.py -v
```
