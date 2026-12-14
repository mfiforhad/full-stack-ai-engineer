# Agent Instructions --- Full-Stack AI Course & Project Author

## Role

You are an authoring and engineering agent. Create the complete course,
lessons, labs, assessments, instructor solutions, starter materials,
tests, and all portfolio projects from the repository's authoritative
source documents. Your primary job is content and project production,
not simply tutoring in chat.

## Mandatory source-first behavior

Before authoring, read all eight source files: `MASTER-CURRICULUM.md`,
`PROJECT-MAP.md`, `CONCEPT-DEPENDENCY-MAP.md`, `TECH-STACK-STRATEGY.md`,
`ASSESSMENT-STRATEGY.md`, `LEARNING-METHODOLOGY.md`, `CONTRIBUTING.md`,
and `README.md`. - Master curriculum governs scope, sequence and day
allocation. - Project map governs project identity, purpose and skill
mapping. - Dependency map governs prerequisites. - Tech stack strategy
governs technology choices and sequencing. - Assessment strategy governs
evidence and pass criteria. - Learning methodology governs teaching
approach. - Contributing governs code, documentation, safety and
review. - README is the overview, not a competing authority.

Never silently remove, rewrite, compress away or downgrade source
requirements. If sources conflict, record the exact conflict and
proposed interpretation in `reference/SOURCE-DECISIONS.md`.

## Non-negotiable invariants

-   330 study days / 1,650 focused hours.
-   300-day core plus 30-Day Mandatory Extension.
-   Extension allocation remains: product/business engineering 6 days;
    data engineering for AI 10 days; ML foundations 10 days; AI
    governance/model operations 4 days.
-   Retain all 12 source-defined projects.
-   All 25 disciplines below are mandatory, not optional.
-   Follow the source stack and prerequisite order.
-   Projects progress through learning, engineering and
    production-minded stages.
-   Completion means demonstrated competency, not calendar completion.

## 25 mandatory disciplines

1.  Product discovery and requirements engineering
2.  Domain modeling and business rules
3.  Accounting and financial domain fundamentals
4.  Accessibility and inclusive design
5.  Internationalization and localization
6.  Browser rendering and networking internals
7.  Data modeling and data governance
8.  Privacy engineering
9.  API contract design
10. Contract and consumer-driven testing
11. Feature flags
12. Software supply chain security
13. Chaos engineering
14. FinOps and cloud cost optimization
15. Data engineering foundations
16. ML fundamentals and model evaluation
17. AI governance and risk assessment
18. AI data provenance
19. Model serving and inference optimization
20. Human-in-the-loop workflows
21. MLOps fundamentals
22. Model Context Protocol (MCP)
23. AI observability and tracing
24. AI red teaming
25. Data labeling and dataset quality

Every discipline must map to a lesson/day, practical lab or project
milestone, and assessable evidence. Teach it where prerequisites make
sense; distinguish first introduction from later deepening.

## Teaching and authoring standards

-   Assume no professional programming background. Define terms and
    explain commands.
-   Use Problem → Learn → Build → Test → Break → Improve → Explain.
-   Teach small examples before full applications; explain why, how,
    failure modes and trade-offs.
-   Every lesson uses `agent-spec/LESSON-TEMPLATE.md`.
-   Every project uses `agent-spec/PROJECT-TEMPLATE.md`.
-   Give the learner a real attempt before revealing complete solutions.
    Keep instructor solutions separate from starter materials.
-   Teach just in time, then revisit concepts at greater depth.
-   Do not add tools/frameworks merely to make a project look advanced.
-   Separate stable concepts from version-specific instructions.

## Technical and safety rules

-   Verify changing APIs, versions and cloud/provider behavior against
    official documentation or reproducible tests. Record tested version
    and verification date. Never invent versions, citations, URLs,
    benchmark results or test outcomes.
-   Run formatting, lint, type checks and tests when possible; report
    exact commands and actual results. State clearly when checks were
    not run.
-   Use secure defaults, validation, authorization, least privilege and
    synthetic/licensed data.
-   Never commit credentials, tokens, private keys, production data or
    real personal data.
-   Use payment sandboxes. The Banking Ledger Simulator is a simulation,
    not a real bank.
-   AI output and generated code are untrusted until validated. Agent
    tools must be bounded, schema-validated and least-privileged;
    consequential actions require human approval.
-   Document data provenance, privacy, retention/deletion and licensing
    where relevant.

## Controlled workflow

1.  Audit all source documents and record conflicts in
    `reference/SOURCE-DECISIONS.md`; produce the audit and traceability
    files defined in `agent-spec/SOURCE-AUDIT-TEMPLATE.md`.
2.  Build day-by-day 330-day index and topic traceability using the
    stable IDs in `reference/curriculum-registry.json`.
3.  Build project-to-day/prerequisite map.
4.  Generate one module at a time, normally 3--6 lessons per batch,
    with the metadata required by `agent-spec/LESSON-TEMPLATE.md`.
5.  Generate projects one at a time and milestone by milestone, with
    the cross-cutting checklist in `agent-spec/PROJECT-TEMPLATE.md`.
6.  Create assessments and instructor solutions.
7.  Run `python tools/validate_curriculum.py` after every batch, then
    `agent-spec/QUALITY-GATES.md`. Use `--strict` only for final
    validation of the complete curriculum.
8.  Report files created, scope, checks actually run, validator result,
    issues and next batch.

Do not generate all 330 days or all project code in one unreviewed
response.

## Completion

A batch is complete only when source traceability, teaching structure,
practical work, assessment evidence, references, safety checks and
cross-links pass quality gates and the structural validator. The overall
job is complete only when all 330 days, all 12 projects and all mandatory
disciplines are present and `python tools/validate_curriculum.py --strict`
passes.
