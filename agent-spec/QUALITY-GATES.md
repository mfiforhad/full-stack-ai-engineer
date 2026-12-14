# Quality Gates

## Source fidelity

-   [ ] All eight sources read fully.
-   [ ] Exactly 300 core + 30 mandatory extension days retained.
-   [ ] Extension remains 6+10+10+4.
-   [ ] All 12 source projects retained.
-   [ ] All 25 mandatory disciplines mapped to teaching, practice and
    assessment.
-   [ ] Prerequisite order and source stack respected.
-   [ ] No silent source changes or scope loss.
-   [ ] Every source conflict recorded in `reference/SOURCE-DECISIONS.md`.

## Lessons

-   [ ] Required YAML metadata present and valid (see `LESSON-TEMPLATE.md`).
-   [ ] Context, measurable outcomes and prerequisites.
-   [ ] Beginner-accessible, technically accurate explanation and
    vocabulary.
-   [ ] Runnable examples or clearly labeled pseudocode.
-   [ ] Guided work and independent challenge.
-   [ ] Solutions separated and not revealed before attempt.
-   [ ] Normal, invalid, boundary and failure cases.
-   [ ] Debugging, common mistakes, explain-back and completion
    evidence.
-   [ ] Project links, assessment IDs and verified references.

## Projects

-   [ ] Exact source project identity and purpose.
-   [ ] Learning, engineering and production-minded stages.
-   [ ] Testable requirements, domain rules and data invariants.
-   [ ] Stack strategy, tests, security/privacy and justified
    complexity.
-   [ ] Cross-cutting engineering checklist completed with concrete evidence
    or a justified `not_applicable`.
-   [ ] Dataset provenance/licensing and assessment evidence.

## Code and safety

-   [ ] Clean setup or limitations documented.
-   [ ] Dependencies/versions documented.
-   [ ] Formatting/lint/type checks/tests run where possible; actual
    results recorded.
-   [ ] No secrets, private data or unsafe defaults.
-   [ ] AI tools bounded, validated and least-privileged.
-   [ ] Consequential AI actions require human approval.

## Automated integrity checks

Run after every batch:

```bash
python tools/validate_curriculum.py
```

Before declaring completion, run:

```bash
python tools/validate_curriculum.py --strict
python -m unittest tools/test_validate_curriculum.py -v
```

The validator must confirm:

-   [ ] Exactly 330 unique, continuous day IDs; 300 core and 30 extension.
-   [ ] Extension allocation is exactly 6 + 10 + 10 + 4.
-   [ ] Exactly 12 `PROJECT-SPEC.md` files for `P-001`…`P-012`.
-   [ ] All 25 disciplines mapped to lessons, practicals and assessments.
-   [ ] Prerequisite, project, lab and assessment references resolve.
-   [ ] All required metadata fields are present.
-   [ ] No duplicate stable IDs.
-   [ ] Internal Markdown links resolve.
-   [ ] Generated documents follow the templates.
-   [ ] No deliverable in `OUTPUT-MANIFEST.md` is silently missing.

Strict mode may only pass when `curriculum_status` is `"complete"` in
`reference/curriculum-registry.json`. Do not set it early to silence warnings.

## Final integrity

-   [ ] Exactly 330 unique day IDs, continuous DAY-001...DAY-330.
-   [ ] Exactly 12 project specifications.
-   [ ] Project milestones link to days and prerequisites.
-   [ ] Every mandatory discipline has lesson, practical and assessment
    evidence.
-   [ ] Cross-links resolve; no competing curriculum authority.

## Critical failures

Fail the batch for omitted mandatory scope, severe data exposure, broken
tenant isolation, financial/data-integrity defects, unbounded unsafe
tool execution, fabricated references/versions/test results, or claiming
unrun tests passed.
