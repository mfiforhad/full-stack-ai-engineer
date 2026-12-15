# Source Audit

```yaml
audit_date: 2026-12-15
auditor: "tools/generate_curriculum_plan.py (generated summary)"
sources_read:
  - MASTER-CURRICULUM.md
  - PROJECT-MAP.md
  - CONCEPT-DEPENDENCY-MAP.md
  - TECH-STACK-STRATEGY.md
  - ASSESSMENT-STRATEGY.md
  - LEARNING-METHODOLOGY.md
  - CONTRIBUTING.md
  - README.md
status: COMPLETE
open_conflicts: 0
```

## Scope

This audit maps the eight authoritative sources to the integrated
430-day plan. Conflicts are recorded in
`reference/SOURCE-DECISIONS.md`; this document is generated so its counts,
day references and coverage always match the planning artifacts.
Do not hand-edit: run `python tools/generate_curriculum_plan.py`.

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

| Discipline | Name | Taught days | First introduction | Labs | Assessments | Projects |
|---|---|---:|---|---:|---:|---:|
| D-001 | Product discovery and requirements engineering | 14 | DAY-054 | 14 | 2 | 2 |
| D-002 | Domain modeling and business rules | 21 | DAY-038 | 21 | 5 | 4 |
| D-003 | Accounting and financial domain fundamentals | 10 | DAY-016 | 10 | 4 | 4 |
| D-004 | Accessibility and inclusive design | 18 | DAY-074 | 18 | 3 | 2 |
| D-005 | Internationalization and localization | 14 | DAY-022 | 14 | 3 | 3 |
| D-006 | Browser rendering and networking internals | 41 | DAY-066 | 41 | 3 | 2 |
| D-007 | Data modeling and data governance | 39 | DAY-127 | 39 | 5 | 8 |
| D-008 | Privacy engineering | 23 | DAY-140 | 23 | 5 | 6 |
| D-009 | API contract design | 23 | DAY-145 | 23 | 2 | 4 |
| D-010 | Contract and consumer-driven testing | 6 | DAY-187 | 6 | 2 | 3 |
| D-011 | Feature flags | 5 | DAY-237 | 5 | 1 | 1 |
| D-012 | Software supply chain security | 21 | DAY-004 | 21 | 4 | 4 |
| D-013 | Chaos engineering | 18 | DAY-217 | 18 | 2 | 5 |
| D-014 | FinOps and cloud cost optimization | 22 | DAY-234 | 22 | 6 | 5 |
| D-015 | Data engineering foundations | 22 | DAY-243 | 22 | 2 | 3 |
| D-016 | ML fundamentals and model evaluation | 55 | DAY-018 | 55 | 8 | 6 |
| D-017 | AI governance and risk assessment | 10 | DAY-393 | 10 | 3 | 4 |
| D-018 | AI data provenance | 19 | DAY-206 | 19 | 6 | 7 |
| D-019 | Model serving and inference optimization | 28 | DAY-269 | 28 | 6 | 3 |
| D-020 | Human-in-the-loop workflows | 20 | DAY-305 | 20 | 2 | 3 |
| D-021 | MLOps fundamentals | 9 | DAY-268 | 9 | 3 | 3 |
| D-022 | Model Context Protocol (MCP) | 5 | DAY-343 | 5 | 1 | 2 |
| D-023 | AI observability and tracing | 13 | DAY-302 | 13 | 3 | 3 |
| D-024 | AI red teaming | 8 | DAY-301 | 8 | 2 | 3 |
| D-025 | Data labeling and dataset quality | 15 | DAY-266 | 15 | 4 | 5 |

## 2. AI engineering topic coverage

| Topic | Name | Primary module | Introduction | Guided | Independent | Project application | Assessment | Reinforcement |
|---|---|---|---|---|---|---|---|---|
| AT-01 | Transformer and foundation-model fundamentals | M19 | DAY-271 | DAY-274 | DAY-277 | P-012:M-02 | A-019 | M20;M21;M26 |
| AT-02 | Model selection and benchmarking | M20 | DAY-279 | DAY-296 | DAY-303 | P-012:M-03 | A-021 | M28;M29 |
| AT-03 | Fine-tuning and PEFT | M26 | DAY-351 | DAY-353 | DAY-355 | P-012:M-04 | A-026 | M28;M30 |
| AT-04 | Retrieval evaluation | M24 | DAY-329 | DAY-331 | DAY-334 | P-007:M-03 | A-024 | M30 |
| AT-05 | Early LLM evaluation | M21 | DAY-286 | DAY-287 | DAY-297 | P-009:M-01 | A-021 | M24;M30;M31 |
| AT-06 | Multimodal engineering | M27 | DAY-359 | DAY-360 | DAY-365 | P-009:M-06 | A-027 | M28 |
| AT-07 | Inference optimization | M28 | DAY-367 | DAY-369 | DAY-377 | P-010:M-01 | A-028 | M29;M30 |
| AT-08 | AI gateways and model routing | M29 | DAY-379 | DAY-382 | DAY-383 | P-010:M-02 | A-029 | M30 |
| AT-09 | Data pipeline operations | M17 | DAY-243 | DAY-245 | DAY-249 | P-011:M-01 | A-017 | M23;M24 |
| AT-10 | Context and harness engineering | M22 | DAY-305 | DAY-311 | DAY-312 | P-008:M-02 | A-022 | M25;M30 |
| AT-11 | User feedback and continuous improvement | M31 | DAY-401 | DAY-404 | DAY-405 | P-009:M-09 | A-031 | M33 |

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
| 8 | P-012 ML Experiment and Inference Service | P-011 | 5 | 48 |
| 9 | P-007 Document Intelligence / RAG | P-011 | 3 | 24 |
| 10 | P-008 Multi-Agent Research Assistant | P-007 | 3 | 30 |
| 11 | P-009 AI Customer Support SaaS | P-007, P-008 | 9 | 101 |
| 12 | P-010 Production AI Platform | P-012, P-009 | 5 | 52 |

## 4. Content conservation

`reference/content-conservation.csv` records all 24 original core/extension blocks as retained. The 330-day original total is mapped into the integrated plan; `reference/duration-justification.csv` sums to 430 days.

## 5. Requirement traceability

`reference/requirement-traceability.csv` covers every substantive source document, 
with README.md traced as navigation only. Generated lessons and project specs 
remain pending and are not claimed as complete.

## 6. Conflict status

C-001 (core day-table arithmetic), C-002 (artifact paths), C-003 (lesson-type 
vocabulary), C-004 (430-day integrated duration) and C-005 (project resequencing) 
are recorded and resolved in `reference/SOURCE-DECISIONS.md`. No source requirement 
was removed or downgraded.
