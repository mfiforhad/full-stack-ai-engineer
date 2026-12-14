# Output Manifest

## Planning and traceability

-   `reference/curriculum-registry.json` (canonical IDs and counts)
-   `CURRICULUM-INDEX.md` (authoritative 330-day index at repository root)
-   `reference/DAY-MAP.csv`
-   `reference/MODULE-ALLOCATION.csv`
-   `reference/SOURCE-AUDIT.md`
-   `reference/topic-traceability.csv`
-   `reference/project-traceability.csv`
-   `reference/requirement-traceability.csv`
-   `projects/PROJECT-INDEX.md`
-   `projects/PROJECT-DAY-TRACEABILITY.csv`
-   `reference/SOURCE-DECISIONS.md` (one entry per conflict/ambiguity)

The traceability CSVs must use the columns defined in
`agent-spec/SOURCE-AUDIT-TEMPLATE.md`. `topic-traceability.csv` needs a row for
each of the 25 disciplines with non-empty lesson, practical and assessment IDs.

## Course materials

-   `book/00-start-here/README.md`
-   `book/00-start-here/ENVIRONMENT-SETUP.md`
-   `book/00-start-here/GIT-AND-CLI-GUIDE.md`
-   `book/00-start-here/DEBUGGING-GUIDE.md`
-   `book/00-start-here/ASSESSMENT-GUIDE.md`
-   `book/00-start-here/SAFETY-AND-PRIVACY.md`
-   One lesson folder for each of 330 study days, following
    `LESSON-TEMPLATE.md`, including its YAML metadata.
-   Labs under `labs/` with `lab_id`, title and discipline metadata.
-   Exercises, tests, instructor solutions, module reviews and module gates.

## Project materials

-   One folder and `PROJECT-SPEC.md` for each of the 12 source projects,
    including the cross-cutting engineering checklist.
-   Milestone docs for learning, engineering and production-minded
    stages.
-   Appropriate implementation code, tests, fixtures, architecture docs
    and runbooks.

## Assessment and release

-   Assessment documents with `assessment_id`, title, disciplines and status.
-   Daily retrieval/practical checks; weekly reviews; module gates;
    project rubrics; capstone defense; remediation/retests.
-   `reference/COURSE-RELEASE-NOTES.md`
-   `reference/VERIFIED-TECHNOLOGY-MATRIX.md`
-   `reference/FINAL-TRACEABILITY-REPORT.md`

## Validation infrastructure

-   `tools/validate_curriculum.py`
-   `tools/test_validate_curriculum.py`
-   `tools/README.md`
-   `.github/workflows/validate-curriculum.yml`

## Status vocabulary

`NOT_STARTED`, `PLANNED`, `DRAFTED`, `REVIEWED`, `VERIFIED`, `BLOCKED`.

Use these values in lesson, project, lab and assessment metadata (case
insensitive in the validator). A file is not VERIFIED merely because it exists;
it must pass applicable quality gates with evidence. The strict validator must
pass, and `curriculum_status` in the registry may be set to `"complete"` only
when every required output above exists and is validated.
