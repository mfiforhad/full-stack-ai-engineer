# Source Audit

```yaml
audit_date: 2026-12-15
auditor: "tools/generate_curriculum_plan.py (generated audit; human review pending)"
sources_read:
  - MASTER-CURRICULUM.md
  - PROJECT-MAP.md
  - CONCEPT-DEPENDENCY-MAP.md
  - TECH-STACK-STRATEGY.md
  - ASSESSMENT-STRATEGY.md
  - LEARNING-METHODOLOGY.md
  - CONTRIBUTING.md
  - README.md
status: PARTIAL
status_reason: planning and day-context are traced; lesson bodies and project specs are not generated in this batch
open_conflicts: see reference/SOURCE-DECISIONS.md
```

## Scope

This audit maps the eight authoritative sources to the integrated
430-day plan. Conflicts are recorded in
`reference/SOURCE-DECISIONS.md`; this document is generated so its counts,
day references and coverage always match the planning artifacts.
It does not claim that lessons or project specifications are complete.
Do not hand-edit: run `python tools/generate_curriculum_plan.py`.

## Per-source audit

| Source | Scope | Revision | Requirement IDs | Mapped days | Conflicts | Reviewer | Status |
|---|---|---|---|---:|---|---|---|
| MASTER-CURRICULUM.md | scope, sequence, day allocation and stage boundaries | read in full for this refactor | MC-01;MC-02;MC-03;MC-04;MC-05;MC-06;MC-07;MC-08 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| PROJECT-MAP.md | project identity, purpose, milestones and skill mapping | read in full for this refactor | PM-01;PM-02;PM-03;PM-04;PM-05;PM-06;PM-07;PM-08 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| CONCEPT-DEPENDENCY-MAP.md | prerequisite ordering between concepts and modules | read in full for this refactor | CD-01;CD-02;CD-03;CD-04;CD-05;CD-06;CD-07;CD-08;CD-09;CD-10;CD-11;CD-12 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| TECH-STACK-STRATEGY.md | technology choices and sequencing | read in full for this refactor | TS-01;TS-02;TS-03;TS-04 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| ASSESSMENT-STRATEGY.md | evidence, gates and pass criteria | read in full for this refactor | AS-01;AS-02;AS-03;AS-04 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| LEARNING-METHODOLOGY.md | teaching cycle and transfer requirement | read in full for this refactor | LM-01;LM-02;LM-03;LM-04 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| CONTRIBUTING.md | code, documentation, safety and review rules | read in full for this refactor | CO-01;CO-02;CO-03;CO-04 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |
| README.md | overview and navigation only; not a competing authority | read in full for this refactor | RD-01 | 430 | see reference/SOURCE-DECISIONS.md | pending | TRACED |

## Authoring status

- Authored days (lesson activity text present): **20**
- Planned days (objective and concepts present, activity text pending): **410**

## Non-negotiable counts

| Requirement | Value | Evidence |
|---|---:|---|
| Total study days | 430 | `DAY-MAP.csv` continuous DAY-001..DAY-430 |
| Focused hours | 2,150 | 430 x 5 |
| Modules | 33 | `MODULE-ALLOCATION.csv` module rows |
| Projects | 12 | `project-traceability.csv` rows |
| Project milestones | 55 | `curriculum-registry.json` project_milestones |
| Disciplines | 25 | `topic-traceability.csv` rows |
| AI engineering topics | 11 | `new-topics-traceability.csv` rows |

## 1. Discipline coverage

Day rows below are day-level requirement evidence; module membership alone does not
count as coverage. Authored-day counts show how many of those days already have
lesson activity text.

| Discipline | Name | Taught days | Authored days | First introduction | Assessments | Projects |
|---|---|---:|---:|---|---:|---:|
| D-001 | Product discovery and requirements engineering | 14 | 0 | DAY-054 | 2 | 2 |
| D-002 | Domain modeling and business rules | 21 | 0 | DAY-038 | 5 | 4 |
| D-003 | Accounting and financial domain fundamentals | 10 | 4 | DAY-016 | 4 | 4 |
| D-004 | Accessibility and inclusive design | 18 | 0 | DAY-074 | 3 | 2 |
| D-005 | Internationalization and localization | 14 | 0 | DAY-022 | 3 | 3 |
| D-006 | Browser rendering and networking internals | 41 | 0 | DAY-066 | 3 | 2 |
| D-007 | Data modeling and data governance | 39 | 0 | DAY-127 | 5 | 8 |
| D-008 | Privacy engineering | 23 | 0 | DAY-140 | 5 | 6 |
| D-009 | API contract design | 23 | 0 | DAY-145 | 2 | 4 |
| D-010 | Contract and consumer-driven testing | 6 | 0 | DAY-187 | 2 | 3 |
| D-011 | Feature flags | 5 | 0 | DAY-237 | 1 | 1 |
| D-012 | Software supply chain security | 21 | 4 | DAY-004 | 4 | 4 |
| D-013 | Chaos engineering | 18 | 0 | DAY-217 | 2 | 5 |
| D-014 | FinOps and cloud cost optimization | 22 | 0 | DAY-234 | 6 | 5 |
| D-015 | Data engineering foundations | 22 | 0 | DAY-243 | 2 | 3 |
| D-016 | ML fundamentals and model evaluation | 55 | 3 | DAY-018 | 8 | 6 |
| D-017 | AI governance and risk assessment | 10 | 0 | DAY-393 | 3 | 4 |
| D-018 | AI data provenance | 19 | 0 | DAY-206 | 6 | 7 |
| D-019 | Model serving and inference optimization | 28 | 0 | DAY-269 | 6 | 3 |
| D-020 | Human-in-the-loop workflows | 20 | 0 | DAY-305 | 2 | 3 |
| D-021 | MLOps fundamentals | 9 | 0 | DAY-268 | 3 | 3 |
| D-022 | Model Context Protocol (MCP) | 5 | 0 | DAY-343 | 1 | 2 |
| D-023 | AI observability and tracing | 13 | 0 | DAY-302 | 3 | 3 |
| D-024 | AI red teaming | 8 | 0 | DAY-301 | 2 | 3 |
| D-025 | Data labeling and dataset quality | 16 | 0 | DAY-247 | 4 | 6 |

## 2. AI engineering topic coverage

| Topic | Name | Primary module | Introduction | Guided | Independent | Project application | Assessment | Reinforcement days |
|---|---|---|---|---|---|---|---|---|
| AT-01 | Transformer and foundation-model fundamentals | M19 | DAY-271 | DAY-274 | DAY-277 | P-012:M-02 | A-019 | DAY-282;DAY-293;DAY-353 |
| AT-02 | Model selection and benchmarking | M20 | DAY-279 | DAY-296 | DAY-303 | P-012:M-03 | A-021 | DAY-376;DAY-382 |
| AT-03 | Fine-tuning and PEFT | M26 | DAY-351 | DAY-353 | DAY-355 | P-012:M-04 | A-026 | DAY-373;DAY-395 |
| AT-04 | Retrieval evaluation | M24 | DAY-329 | DAY-331 | DAY-334 | P-007:M-03 | A-024 | DAY-387 |
| AT-05 | Early LLM evaluation | M21 | DAY-286 | DAY-287 | DAY-297 | P-009:M-01 | A-021 | DAY-329;DAY-387;DAY-404 |
| AT-06 | Multimodal engineering | M27 | DAY-359 | DAY-360 | DAY-365 | P-009:M-06 | A-027 | DAY-370 |
| AT-07 | Inference optimization | M28 | DAY-367 | DAY-369 | DAY-377 | P-010:M-01 | A-028 | DAY-384;DAY-396 |
| AT-08 | AI gateways and model routing | M29 | DAY-379 | DAY-382 | DAY-383 | P-010:M-02 | A-029 | DAY-389 |
| AT-09 | Data pipeline operations | M17 | DAY-243 | DAY-245 | DAY-249 | P-011:M-01 | A-017 | DAY-313;DAY-329 |
| AT-10 | Context and harness engineering | M22 | DAY-305 | DAY-311 | DAY-312 | P-008:M-02 | A-022 | DAY-343;DAY-389 |
| AT-11 | User feedback and continuous improvement | M31 | DAY-401 | DAY-404 | DAY-405 | P-009:M-09 | A-031 | DAY-423 |

## 3. Project traceability

| Seq | Project | Prerequisites | Milestones | Related days |
|---:|---|---|---:|---:|
| 1 | P-001 Personal Finance Manager | - | 3 | 45 |
| 2 | P-002 E-commerce Platform | P-001 | 8 | 99 |
| 3 | P-003 Booking Management System | P-002 | 4 | 50 |
| 4 | P-005 Banking Ledger Simulator | P-001, P-002 | 4 | 21 |
| 5 | P-004 ERP / Multi-tenant SaaS | P-002, P-003 | 4 | 44 |
| 6 | P-006 Realtime Collaboration Platform | P-002 | 4 | 43 |
| 7 | P-011 Data Pipeline and Knowledge Ingestion Lab | P-002 | 3 | 14 |
| 8 | P-012 ML Experiment and Inference Service | P-011 | 5 | 42 |
| 9 | P-007 Document Intelligence / RAG | P-011 | 3 | 24 |
| 10 | P-008 Multi-Agent Research Assistant | P-007 | 3 | 30 |
| 11 | P-009 AI Customer Support SaaS | P-007, P-008 | 9 | 89 |
| 12 | P-010 Production AI Platform | P-012, P-009 | 5 | 46 |

## 4. Content conservation

`reference/content-conservation.csv` maps **329 of 330** original
authored outcomes to integrated days at outcome granularity. Each row carries the
old objective, the new day IDs, a mapping status and a concept overlap.
- `OLD-221` (DAY-221, Kubernetes: pods, services and rollout): NOT_YET_MAPPED - Kubernetes-specific orchestration has no dedicated integrated day; container/deployment safety is covered but orchestration depth is unresolved. See SOURCE-DECISIONS.md.

`reference/duration-justification.csv` gives one justified row per day added beyond
the original 330-day source plan and sums to 430 days.

## 5. Requirement traceability

`reference/requirement-traceability.csv` records every substantive source requirement
with day-level evidence, a resolution state and an explicit review status. README.md
is traced as navigation only. Resolution counts:

- `NAVIGATION_ONLY`: 1
- `PLANNED`: 44

No requirement is marked VERIFIED; reviewer fields are empty until human review.

## 6. Conflict status

C-001 (core day-table arithmetic), C-002 (artifact paths), C-003 (lesson-type
vocabulary), C-004 (430-day integrated duration) and C-005 (project resequencing)
are recorded in `reference/SOURCE-DECISIONS.md`. No source requirement was removed
or downgraded.
