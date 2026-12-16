# Contributing

Thank you for helping improve the Full-Stack AI Engineer learning
resource. Contributions should make the curriculum more accurate,
understandable, practical, safe and maintainable.

## 1. What contributions are useful?

-   Correcting technical errors or outdated instructions.
-   Improving beginner explanations without removing important depth.
-   Adding practical examples, diagrams, labs or test cases.
-   Improving accessibility, localization or learning flow.
-   Clarifying prerequisites and concept dependencies.
-   Strengthening project requirements and acceptance criteria.
-   Improving security, privacy, reliability or operational guidance.
-   Updating version-specific instructions after verification.
-   Reporting confusing lessons, broken links or reproducible defects.

A contribution should have a clear learning benefit. More content is not
automatically better.

## 2. Before making a change

1.  Read `README.md` and `LEARNING-METHODOLOGY.md`.
2.  Check `MASTER-CURRICULUM.md` for the intended scope and module
    order.
3.  Check `CONCEPT-DEPENDENCY-MAP.md` before moving or introducing a
    concept.
4.  Check `PROJECT-MAP.md` to keep project scope consistent.
5.  Check `TECH-STACK-STRATEGY.md` before introducing a new tool.
6.  Check `ASSESSMENT-STRATEGY.md` when changing completion criteria.

Do not silently create a second source of truth. If a proposed change
affects module scope, days, prerequisites, projects, stack or graduation
requirements, update the relevant foundational document(s) in the same
change.

## 3. Lesson authoring standard

Every day-level lesson should include:

-   Lesson title and day/module identifier.
-   Why the topic matters and the problem it solves.
-   Prerequisites and links to prerequisite lessons.
-   Measurable learning objectives.
-   New terms with plain-language definitions.
-   Explanation, concrete examples and diagrams where useful.
-   Guided implementation with understandable steps.
-   Independent exercise that requires transfer, not copying.
-   Tests, edge cases and debugging practice.
-   Common mistakes and how to diagnose them.
-   Completion criteria based on observable evidence.
-   Review questions or active-recall prompts.
-   **Transfer to the Next Build**: what was built, the project
    milestone it feeds, `transfer_from`, `transfer_to`, recall prompts,
    an integration checkpoint and a deliberate failure experiment.
-   Git checkpoint and links to relevant project milestones.
-   Sources and a verification date for version-sensitive material.

Generated lessons carry these as front-matter fields required by
`agent-spec/LESSON-TEMPLATE.md` and the validator: `status`,
`review_status`, `reviewer`, `review_date`, `build_context`,
`project_application`, `transfer_from`, `transfer_to`, `recall_prompts`,
`integration_checkpoint` and `failure_experiment`. New content starts
`DRAFTED` and `NOT_REVIEWED`, with blank reviewer fields. A lesson with empty
or generic transfer fields is invalid, and a transfer value that does not
appear in the learner-facing transfer section is also invalid.

`reference/DAY-MAP.csv` declares the canonical `lesson_path`. For the M03
pilot that path is
`book/stage-a-foundations/m03-python-engineering/day-NNN/README.md`; the
folder must contain `README.md`, `resources.md`, `starter/`, `solution/` and
`tests/`. Labs live under `labs/lab-NNN/` with starter, solution and tests;
assessment material lives under `assessments/A-NNN/`.

Use the following folder pattern:

``` text
day-001/
├── README.md
├── starter/
├── solution/
├── tests/
└── resources.md
```

Keep starter code and solutions clearly separated. Tests should verify
behavior rather than merely mirror the implementation. Every batch must run
the focused lesson, lab and assessment tests, then record pedagogical findings
and any remaining defect in `reference/PILOT-REVIEW-M03.md` and
`reference/DEFECT-REGISTER.md`.

## 4. Writing for beginners without sacrificing rigor

-   Use direct, precise language.
-   Explain technical terms before using them repeatedly.
-   Prefer small steps over unexplained leaps.
-   Show both successful behavior and failure behavior.
-   Explain why a practice is useful and what risk it reduces.
-   Distinguish a simplified teaching model from real production
    behavior.
-   Do not imply that an analogy is a complete technical description.
-   Avoid unexplained abbreviations and unnecessary framework jargon.
-   Do not remove advanced material merely because it is difficult;
    establish prerequisites and teach it at the appropriate stage.

## 5. Code quality requirements

Code examples should be: - Runnable in the documented environment. -
Minimal enough to teach the intended concept. - Consistent with the
selected stack and course conventions. - Typed and formatted
appropriately for the language. - Free of hard-coded secrets and real
personal data. - Accompanied by tests where behavior is non-trivial. -
Explicit about error handling and important edge cases. - Safe by
default.

Do not use deprecated APIs in new lessons unless the lesson is
explicitly about migration or compatibility. Avoid unnecessary
abstractions and dependencies.

## 6. Technology and version policy

Technology changes quickly. For version-sensitive instructions:

-   Verify behavior against official documentation or a reproducible
    test.
-   State the tested version(s) and the date checked.
-   Include lockfile or installation guidance where appropriate.
-   Separate stable concepts from version-specific syntax.
-   Explain breaking changes that affect the learner.
-   Do not guess version numbers or claim that a version is current
    without checking.
-   Prefer the existing primary stack. A new dependency needs a clear
    reason, learning benefit and maintenance cost.

Do not turn the course into a survey of competing frameworks. Teach the
primary choice deeply and compare alternatives selectively.

## 7. Security, privacy and responsible AI

Contributions must not: - Include real API keys, credentials, private
keys, tokens or production connection strings. - Include personal,
confidential or unlawfully obtained datasets. - Encourage testing
systems without permission. - Present insecure shortcuts as
production-ready. - Recommend disabling TLS, authorization or validation
to make an example work. - Give AI tools unbounded access to shell
commands, private files or external actions. - Treat model output as
trusted code, policy or factual evidence without validation.

Use synthetic fixtures and sandbox services. Clearly label intentionally
vulnerable examples and keep them isolated. AI examples should include
input validation, least privilege, execution limits and human approval
when consequential actions are involved.

## 8. Testing and review checklist

Before submitting a change, check the applicable items:

-   [ ] The lesson has a clear problem and measurable outcome.
-   [ ] Prerequisites and dependencies are accurate.
-   [ ] Instructions work from a clean environment.
-   [ ] Code examples run and tests pass.
-   [ ] Normal, invalid and boundary cases are considered.
-   [ ] Security and privacy implications are addressed.
-   [ ] Version-sensitive claims are verified and dated.
-   [ ] Links and references work.
-   [ ] The lesson follows the learning methodology.
-   [ ] Curriculum, project and assessment documents remain consistent.
-   [ ] Lesson and project metadata use the required templates and stable
    IDs from `reference/curriculum-registry.json`.
-   [ ] `python tools/generate_curriculum_plan.py --check` passes (no
    hand-edited generated artifacts).
-   [ ] `python tools/validate_curriculum.py --planned` passes for
    planning artifacts and `--authored` passes for authored days; use
    `--strict` only for final release validation of the complete
    curriculum.
-   [ ] `python -m unittest tools/test_validate_curriculum.py -v` passes.
-   [ ] New content has an explicit `review_status` (usually
    `NOT_REVIEWED`) and blank `reviewer`/`review_date`;
    `REVIEWED`/`APPROVED` is only set by a named human reviewer with an ISO
    `review_date`. No automated run may approve content.
-   [ ] The lesson folder contains the declared `lesson_path`, `resources.md`,
    `starter/`, `solution/` and `tests/`; labs and assessment material are
    separately runnable.
-   [ ] No secrets, private data or generated build artifacts were
    added.

For code changes, include the commands used to test and the result. If a
test cannot be run, state why and describe the remaining uncertainty.
Do not mark a lesson, project or discipline complete merely to make the
validator pass.

### Review states and evidence workflow

Generated artifacts start at `review_status: NOT_REVIEWED` and
`verification_status: UNVERIFIED`. The allowed content review states are
`NOT_REVIEWED`, `REVIEW_REQUIRED`, `REVIEWED` and `APPROVED`. A human
reviewer may move an authored day, lesson, conservation row or evidence
row forward only by naming themselves in `reviewer` and recording an ISO
`review_date`; `REVIEWED`/`APPROVED` rows without that metadata fail
validation, and unreviewed rows carrying reviewer metadata fail too.
Planned content can never be approved.

Day-level evidence lives in `reference/requirement-evidence.csv`; every
authored, assessed or verified requirement must point at specific days
whose content, disciplines, projects and assessment ids support the
claim. Labels such as `OLD-221` being `NOT_YET_MAPPED` and an open
source conflict are never silently closed. Source audit rows move through
`NOT_INSPECTED`, `INSPECTED`, `REQUIREMENTS_EXTRACTED`,
`REQUIREMENTS_MAPPED`, `CONFLICTS_UNRESOLVED` and `REVIEWED_APPROVED`;
`SOURCE-AUDIT.md` may claim `COMPLETE` only when every source is
`REVIEWED_APPROVED` with reviewer/date, every requirement is `VERIFIED`
and all generated lessons exist.

## 9. Pull request guidance

A useful pull request description includes:

1.  **Problem:** What is unclear, incorrect or missing?
2.  **Change:** What did you change?
3.  **Learning impact:** How does this improve the learner's experience
    or competence?
4.  **Verification:** What tests, builds or documentation checks did you
    run?
5.  **Scope impact:** Does this affect curriculum days, prerequisites,
    projects, stack or assessments?
6.  **Sources:** Which official documentation or reproducible evidence
    supports the change?

Keep pull requests focused. Split unrelated changes so reviewers can
reason about them independently.

## 10. Curriculum governance

The foundational documents have distinct responsibilities:

-   `README.md`: repository entry point and navigation.
-   `MASTER-CURRICULUM.md`: authoritative scope, sequence and day
    allocation.
-   `LEARNING-METHODOLOGY.md`: teaching and study approach.
-   `PROJECT-MAP.md`: project purposes, milestones and skill mapping.
-   `CONCEPT-DEPENDENCY-MAP.md`: prerequisites and concept order.
-   `TECH-STACK-STRATEGY.md`: selected technologies and version policy.
-   `ASSESSMENT-STRATEGY.md`: competency gates and graduation evidence.
-   `CONTRIBUTING.md`: contribution and maintenance standards.

If a change creates a conflict, resolve it explicitly in the
authoritative document rather than allowing duplicate descriptions to
drift. A short `CURRICULUM.md`, if maintained, should be an
overview/index only and should link to `MASTER-CURRICULUM.md`.

Generation rules live in `agent-spec/`, stable IDs and counts live in
`reference/curriculum-registry.json`, the day plan lives in
`reference/DAY-MAP.csv`, and both are produced by
`tools/generate_curriculum_plan.py`. Do not hand-edit generated
artifacts: edit the generator and regenerate. Source conflicts are
recorded in `reference/SOURCE-DECISIONS.md`, and automated checks live
in `tools/`. Change these together with any affected foundational
document.

## 11. Suggested commit messages

Use clear, action-oriented commit messages, for example:

``` text
docs: clarify PostgreSQL transaction lesson
feat: add booking concurrency lab
test: cover duplicate payment webhook delivery
fix: correct TypeScript narrowing example
chore: update verified dependency versions
```

## 12. Questions and issue reports

When reporting a problem, include: - The file and section. - What you
expected. - What happened instead. - Steps to reproduce, if
applicable. - Environment and versions for technical failures. -
Relevant error output with secrets and personal data removed.

Be respectful and assume good intent. The goal is to build a rigorous,
welcoming resource that helps learners become independent engineers.

## 13. Mandatory-topic preservation policy

The following 25 disciplines and 11 AI engineering topics are mandatory
curriculum requirements, not optional extras:

1. Product discovery and requirements engineering.
2. Domain modeling and business rules.
3. Accounting and financial domain fundamentals.
4. Accessibility and inclusive design.
5. Internationalization and localization.
6. Browser rendering and networking internals.
7. Data modeling and data governance.
8. Privacy engineering.
9. API contract design.
10. Contract and consumer-driven testing.
11. Feature flags.
12. Software supply chain security.
13. Chaos engineering.
14. FinOps and cloud cost optimization.
15. Data engineering foundations.
16. ML fundamentals and model evaluation.
17. AI governance and risk assessment.
18. AI data provenance.
19. Model serving and inference optimization.
20. Human-in-the-loop workflows.
21. MLOps fundamentals.
22. Model Context Protocol (MCP).
23. AI observability and tracing.
24. AI red teaming.
25. Data labeling and dataset quality.

Mandatory AI engineering topics:

- AT-01 Transformer and foundation-model fundamentals.
- AT-02 Model selection and benchmarking.
- AT-03 Fine-tuning and PEFT.
- AT-04 Retrieval evaluation.
- AT-05 Early LLM evaluation.
- AT-06 Multimodal engineering.
- AT-07 Inference optimization.
- AT-08 AI gateways and model routing.
- AT-09 Data pipeline operations.
- AT-10 Context and harness engineering.
- AT-11 User feedback and continuous improvement.

A contribution must not delete, downgrade, defer indefinitely, or
relabel any of these as optional. If a topic is moved, the contributor
must preserve its prerequisites, project/lab assignment, assessment
evidence and position in the learning sequence.

## 14. Required consistency updates

Any change affecting one of the mandatory topics must update all
impacted source-of-truth documents in the same contribution:

- `tools/generate_curriculum_plan.py` and the regenerated
  `reference/curriculum-registry.json`, `reference/DAY-MAP.csv`,
  `reference/MODULE-ALLOCATION.csv`, `CURRICULUM-INDEX.md` and
  traceability CSVs: scope, sequence and day/module placement.
- `MASTER-CURRICULUM.md`: mandatory scope, stages and day/module
  placement.
- `CONCEPT-DEPENDENCY-MAP.md`: prerequisite and downstream dependencies.
- `PROJECT-MAP.md`: project deliverable and evidence ownership.
- `TECH-STACK-STRATEGY.md`: tool choice, boundaries and version policy.
- `ASSESSMENT-STRATEGY.md`: observable artifact, test and pass criterion.
- `LEARNING-METHODOLOGY.md`: teaching sequence and lesson expectations.
- `README.md`: learner-facing mandatory-topic policy and navigation.

Do not silently solve a day-allocation conflict by removing an existing
subject. The integrated 430-day plan is one continuous journey: all
source-defined subjects, 25 disciplines, 11 AI topics and 12 projects
must remain present. Propose an explicit, reviewed allocation change in
`reference/SOURCE-DECISIONS.md` only when the curriculum owner requests
one.
