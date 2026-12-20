# Quality Gates

## Artifact-state separation (mandatory)

Never infer delivery from a plan row, traceability row, folder name,
metadata flag or generated report. Track these dimensions independently:

| Dimension | Allowed states | Minimum evidence |
|---|---|---|
| Plan content | PLANNED / PLAN_AUTHORED | Canonical day-map row and source-backed outcomes/activity. |
| Lesson package | NOT_STARTED / DRAFTED / COMPLETE | Declared lesson path; README, resources, starter, solution, tests and all required lesson sections. |
| Lab | NOT_STARTED / DRAFTED / COMPLETE | Learner brief, starter, solution, executable tests and acceptance criteria. |
| Assessment | NOT_STARTED / DRAFTED / COMPLETE | Independent learner task, rubric, pass threshold, starter, solution and executable tests. |
| Project | NOT_STARTED / DRAFTED / COMPLETE | Project spec, requirements, domain model, architecture, milestones, implementation, tests, runbooks and defense rubric. |
| Technical verification | NOT_RUN / FAILED / PASSED | Exact command, environment/version, date, output and reviewer. |
| Pedagogical review | NOT_REVIEWED / REVIEW_REQUIRED / REVIEWED / APPROVED | Human reviewer, date, learner-level review notes and disposition. |
| Release | BLOCKED / READY | All required artifacts and gates verified; no unresolved critical blocker. |

The day-map `authoring_status=AUTHORED` refers only to authored
day-plan activity content. It is not a lesson-package status. Do not
count a day as a delivered lesson unless its declared `lesson_path`
exists and the complete lesson package passes the applicable checks.
Do not count a project or assessment as delivered merely because its ID
appears in traceability.

## Required assurance passes

Before scaling a module batch, complete and record each pass:

1. **Source fidelity:** extract every requirement from the eight
   authoritative documents and the operational agent specs; map it to
   specific lesson, practical, project and assessment evidence. Keep
   conflicts open until an authorized decision is recorded.
2. **Prerequisite readiness:** audit first introduction, guided
   competency, independent competency and production application
   separately. Identify hidden prerequisites and forward references.
3. **Beginner readiness:** define every new term before use; explain
   required commands and environment assumptions; provide a worked
   small example before a larger build; include expected output and
   repairable mistakes.
4. **Independent practice:** require a fresh problem that cannot be
   passed by copying the guided example or its solution. Provide
   instructor solutions separately.
5. **Workload feasibility:** account for all five focused hours with
   reading, guided work, independent work, testing, debugging, recall
   and breaks. A time estimate is not evidence that the work fits.
6. **Technical reproducibility:** run the setup and tests from a clean
   environment on supported operating systems; record exact versions,
   commands, output and known limitations.
7. **Project transfer:** identify the exact feature/milestone receiving
   the lesson's work, the prior artifact it extends, the test that
   proves transfer and the later reuse point.
8. **Assessment independence:** assess the stated outcomes using
   unseen or materially changed tasks, explicit rubrics, measurable
   pass thresholds and remediation/retest instructions.
9. **Human approval:** a named reviewer inspects instructional clarity,
   correctness, accessibility, workload and learner independence.
   Automated checks never grant this approval.
10. **Release reconciliation:** compare every manifest entry with the
    actual repository tree and its verification evidence. Missing
    artifacts remain blockers; placeholders do not satisfy the
    manifest.

## Source fidelity

- [ ] All eight sources read fully.
- [ ] One integrated 430-day journey retained (Stages A–I, 33 modules);
      no separate extension pathway.
- [ ] All 12 source projects retained with stable IDs and delivered in
      dependency order (P-011 before P-007; P-012 before P-010).
- [ ] All 25 mandatory disciplines mapped to teaching, practice,
      project application and assessment.
- [ ] All 11 AI engineering topics (AT-01–AT-11) mapped to
      introduction, guided and independent practice, project
      application and assessment.
- [ ] Prerequisite order and source stack respected.
- [ ] No silent source changes or scope loss; the 330→430 duration
      decision is recorded in `reference/SOURCE-DECISIONS.md`.
- [ ] Every source conflict recorded in `reference/SOURCE-DECISIONS.md`.

## Visual models and Mermaid compatibility

- [ ] Useful visual models are authored as fenced Mermaid diagrams, using the diagram type best suited to the concept.
- [ ] Mermaid uses theme-neutral source: no hard-coded colors/backgrounds, `style`/`classDef` overrides, `themeVariables`, or inline HTML/CSS. The host renderer controls theme colors so diagrams remain readable in light, dark and mixed environments.
- [ ] Labels are concise and descriptive; layout is uncluttered, directional and readable; syntax uses portable Mermaid features.
- [ ] Each diagram has a nearby plain-language explanation and text equivalent; meaning is not conveyed by color alone.
- [ ] Mermaid rendering is checked in an available renderer when possible; if it cannot be checked, record that limitation rather than claiming verification.

## Lessons

- [ ] Required YAML metadata present, valid and matching the registry
      (`stage`, `module`, IDs); no `pathway`/`extension_group` keys.
- [ ] `review_status` is `NOT_REVIEWED` at authoring time; `reviewer` and
      `review_date` are empty and no automated run promotes content.
- [ ] `reference/DAY-MAP.csv` declares the `lesson_path`; the path and
      `resources.md`, `starter/`, `solution/`, `tests/` exist.
- [ ] Non-empty transfer metadata: `build_context`,
      `project_application`, `transfer_from`, `transfer_to`,
      `recall_prompts`, `integration_checkpoint`, `failure_experiment`.
- [ ] Context, measurable outcomes and prerequisites.
- [ ] Beginner-accessible, technically accurate explanation and
      vocabulary.
- [ ] Runnable examples or clearly labeled pseudocode.
- [ ] Guided work and independent challenge.
- [ ] Solutions separated and not revealed before attempt.
- [ ] Five-hour learning plan accounts for the session.
- [ ] Normal, invalid, boundary and failure cases; Unicode and aliasing
      where the lesson uses them.
- [ ] Debugging routine, common mistakes, explain-back and completion
      evidence.
- [ ] Transfer to the Next Build section consistent with metadata.
- [ ] Project links, assessment IDs and verified references (version and
      ISO verification date).
- [ ] Labs and assessment material are distinct from the lesson example
      and include starter, solution and runnable tests.
- [ ] The pilot review records pedagogical findings and defects; a
      remaining defect is not hidden by the word "done".

## Projects

- [ ] Exact source project identity and purpose, stable ID and correct
      delivery sequence/prerequisites.
- [ ] Learning, engineering and production-minded stages.
- [ ] Testable requirements, domain rules and data invariants.
- [ ] Stack strategy, tests, security/privacy and justified
      complexity.
- [ ] Cross-cutting engineering checklist completed with concrete
      evidence or a justified `not_applicable`.
- [ ] Dataset provenance/licensing and assessment evidence.

## AI engineering topics

- [ ] Each of AT-01–AT-11 has an introduction, guided practice,
      independent practice, project application and assessment gate.
- [ ] Model selection/benchmarking and retrieval evaluation are
      evidence-based (golden sets, baselines, contamination checks).
- [ ] Fine-tuning/PEFT is justified only after prompting/RAG/evaluation
      baselines.
- [ ] Serving and routing claims include measured latency/throughput/
      cost.
- [ ] Context/harness and feedback-loop designs are tested, not
      asserted.

## Code and safety

- [ ] Clean setup or limitations documented.
- [ ] Dependencies/versions documented.
- [ ] Formatting/lint/type checks/tests run where possible; actual
      results recorded.
- [ ] No secrets, private data or unsafe defaults.
- [ ] AI tools bounded, validated and least-privileged.
- [ ] Consequential AI actions require human approval.

## Automated integrity checks

Edit `tools/generate_curriculum_plan.py` and regenerate; never hand-edit
generated artifacts.

```bash
python tools/generate_curriculum_plan.py --check
python tools/generate_curriculum_plan.py
```

Run after every batch:

```bash
python tools/validate_curriculum.py --planned
python tools/validate_curriculum.py --authored
python -m unittest tools/test_validate_curriculum.py -v
```

Before declaring release completion, run:

```bash
python tools/validate_curriculum.py --strict
```

The validator must confirm:

- [ ] Registry schema is version 2 with no legacy extension/core keys.
- [ ] Counts derive from the registry: 430 days, 2,150 hours, 33
      modules, 12 projects, 25 disciplines, 11 AI topics.
- [ ] Exactly 430 unique, continuous day IDs `DAY-001`…`DAY-430`, with
      every module's row count matching the registry.
- [ ] Each day is honestly marked `AUTHORED` or `PLANNED`: authored days
      have real non-empty instructional content (observable outcomes,
      aligned practical/testing/failure/assessment/recall/integration
      evidence, no duplicates or copied templates); planned days carry
      explicit `PLANNED - ...` activity markers and no generic filler.
- [ ] Every content/evidence row has an explicit review state.
      `NOT_REVIEWED`/`REVIEW_REQUIRED` carry no reviewer metadata;
      `REVIEWED`/`APPROVED` require a named human reviewer and ISO
      `review_date`; planned content is never approved. Validator runs
      never grant approval.
- [ ] Prerequisite day IDs are explicit and ordered (no implicit
      previous-day or assessment fallback, no forward references, no
      cycles); transfers point to a later day or milestone with a valid
      concept and reason; no unjustified next-day transfer.
- [ ] Every day has transfer metadata once authored and a valid
      assessment/lab/project reference; un-authored transfer fields may
      be empty only while the day remains `PLANNED`.
- [ ] Exactly 12 projects with unique contiguous sequence 1–12, valid
      acyclic prerequisites, P-011 before P-007 and P-012 before P-010.
- [ ] Registry `project_milestones` use canonical IDs, valid
      modules/day ranges/disciplines, exactly one latest `completion`
      milestone per project, at most one earliest prerequisite-free
      `preparation` milestone, acyclic earlier-module/earlier-day
      prerequisites, and back every project prerequisite and discipline
      claim with evidence.
- [ ] Registry sequencing constraints are ordered and present in the
      day map.
- [ ] All 25 disciplines and all 11 AI topics resolve to day-level
      lessons, practicals, projects and assessments; every AI-topic
      reinforcement is after its introduction.
- [ ] `content-conservation.csv` accounts for all 330 original outcomes
      at outcome level, with rationale and evidence for any unmapped or
      defective outcome.
- [ ] `duration-justification.csv` contains the 330-day base, every
      added day `DAY-331`…`DAY-430` with evidence, no duplicate day rows
      and a total matching the registry.
- [ ] `requirement-traceability.csv` and `requirement-evidence.csv` use
      explicit resolution statuses with day-level evidence; every
      declared discipline/project has evidence on a day that teaches or
      applies it; `AUTHORED` rows cite authored days with real content;
      `PLANNED` rows fabricate no outcomes; `ASSESSED`/`VERIFIED` rows
      have assessment ids and verification evidence; `VERIFIED` rows
      have a reviewed verifier.
- [ ] `SOURCE-AUDIT.md` and `source-audit.csv` name all eight authoritative
      sources plus the ten `agent-spec` documents, record evidence-backed
      mapped days and explicit review states, remain honest about
      `PARTIAL` status, and are never marked `COMPLETE` while any source
      is unapproved, any requirement is unverified or any lesson is
      missing.
- [ ] All required metadata fields are present.
- [ ] No duplicate stable IDs.
- [ ] Internal Markdown links resolve.
- [ ] Generated documents follow the templates.
- [ ] The phase-order check and the separately recorded phase-overlap
      defect are both visible and honestly tracked; do not claim overlap
      validation exists before it is implemented.
- [ ] No deliverable in `OUTPUT-MANIFEST.md` is silently missing in
      strict mode.

Strict mode may only pass when every generated deliverable exists and
`curriculum_status` is `"complete"` in
`reference/curriculum-registry.json`. Do not set it early to silence
warnings.

## Final integrity

- [ ] Exactly 430 unique day IDs, continuous DAY-001…DAY-430.
- [ ] Exactly 12 project specifications.
- [ ] Project milestones link to days and prerequisites, including the
      corrected prerequisite graph (P-011→P-007, P-012→P-010 and their
      supporting milestones).
- [ ] Every mandatory discipline and AI topic has day-level lesson,
      practical and assessment evidence.
- [ ] Content conservation is resolved at outcome level, including the
      open DAY-221 Kubernetes decision in `reference/SOURCE-DECISIONS.md`.
- [ ] Cross-links resolve; no competing curriculum authority.

## Critical failures

Fail the batch for omitted mandatory scope, severe data exposure, broken
tenant isolation, financial/data-integrity defects, unbounded unsafe
tool execution, fabricated references/versions/test results, or claiming
unrun tests passed.
