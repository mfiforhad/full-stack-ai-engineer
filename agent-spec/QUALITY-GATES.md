# Quality Gates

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

## Lessons

- [ ] Required YAML metadata present, valid and matching the registry
      (`stage`, `module`, IDs); no `pathway`/`extension_group` keys.
- [ ] Non-empty transfer metadata: `build_context`,
      `project_application`, `transfer_from`, `transfer_to`,
      `recall_prompts`, `integration_checkpoint`, `failure_experiment`.
- [ ] Context, measurable outcomes and prerequisites.
- [ ] Beginner-accessible, technically accurate explanation and
      vocabulary.
- [ ] Runnable examples or clearly labeled pseudocode.
- [ ] Guided work and independent challenge.
- [ ] Solutions separated and not revealed before attempt.
- [ ] Normal, invalid, boundary and failure cases.
- [ ] Debugging, common mistakes, explain-back and completion
      evidence.
- [ ] Transfer to the Next Build section consistent with metadata.
- [ ] Project links, assessment IDs and verified references.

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
- [ ] Every day has non-empty transfer metadata and a valid
      assessment/lab/project reference.
- [ ] Exactly 12 projects with unique contiguous sequence 1–12, valid
      acyclic prerequisites, P-011 before P-007 and P-012 before P-010.
- [ ] Registry sequencing constraints are ordered and present in the
      day map.
- [ ] All 25 disciplines and all 11 AI topics resolve to lessons,
      practicals, projects and assessments.
- [ ] All required metadata fields are present.
- [ ] No duplicate stable IDs.
- [ ] Internal Markdown links resolve.
- [ ] Generated documents follow the templates.
- [ ] No deliverable in `OUTPUT-MANIFEST.md` is silently missing in
      strict mode.

Strict mode may only pass when every generated deliverable exists and
`curriculum_status` is `"complete"` in
`reference/curriculum-registry.json`. Do not set it early to silence
warnings.

## Final integrity

- [ ] Exactly 430 unique day IDs, continuous DAY-001…DAY-430.
- [ ] Exactly 12 project specifications.
- [ ] Project milestones link to days and prerequisites.
- [ ] Every mandatory discipline and AI topic has lesson, practical and
      assessment evidence.
- [ ] Cross-links resolve; no competing curriculum authority.

## Critical failures

Fail the batch for omitted mandatory scope, severe data exposure, broken
tenant isolation, financial/data-integrity defects, unbounded unsafe
tool execution, fabricated references/versions/test results, or claiming
unrun tests passed.
