# Source Audit

```yaml
audit_date: 2026-12-14
auditor: "opencode authoring agent"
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

This audit bridges the eight authoritative source documents to the 330-day planning index. It records the C-001 day-allocation defect and its resolution, the C-002 path decision, and the C-003 lesson-type vocabulary decision. The machine-readable companions are `reference/DAY-MAP.csv`, `reference/MODULE-ALLOCATION.csv`, `reference/topic-traceability.csv`, `reference/project-traceability.csv` and `reference/requirement-traceability.csv`.

## Non-negotiable counts (verified)

| Requirement | Value | Evidence |
|---|---:|---|
| Core study days | 300 | `MODULE-ALLOCATION.csv` core rows sum |
| Extension days | 30 | 6 + 10 + 10 + 4 |
| Total days | 330 | `DAY-MAP.csv` continuous DAY-001..DAY-330 |
| Focused hours | 1,650 | 330 x 5 |
| Projects | 12 | `project-traceability.csv` rows |
| Disciplines | 25 | `topic-traceability.csv` rows |

## 1. Discipline coverage summary

| Discipline ID | Name | Study days | First introduction | Practical labs | Assessments | Projects | Status |
|---|---|---:|---|---|---:|---:|---|
| D-001 | Product discovery and requirements engineering | 32 | DAY-153 | 27 | 3 | 6 | PLANNED |
| D-002 | Domain modeling and business rules | 82 | DAY-021 | 66 | 6 | 8 | PLANNED |
| D-003 | Accounting and financial domain fundamentals | 80 | DAY-009 | 63 | 6 | 8 | PLANNED |
| D-004 | Accessibility and inclusive design | 64 | DAY-062 | 51 | 4 | 7 | PLANNED |
| D-005 | Internationalization and localization | 65 | DAY-022 | 52 | 5 | 8 | PLANNED |
| D-006 | Browser rendering and networking internals | 61 | DAY-054 | 48 | 5 | 9 | PLANNED |
| D-007 | Data modeling and data governance | 69 | DAY-114 | 57 | 7 | 9 | PLANNED |
| D-008 | Privacy engineering | 79 | DAY-037 | 64 | 8 | 9 | PLANNED |
| D-009 | API contract design | 49 | DAY-131 | 39 | 4 | 7 | PLANNED |
| D-010 | Contract and consumer-driven testing | 43 | DAY-167 | 34 | 4 | 8 | PLANNED |
| D-011 | Feature flags | 44 | DAY-197 | 35 | 3 | 8 | PLANNED |
| D-012 | Software supply chain security | 71 | DAY-001 | 57 | 5 | 9 | PLANNED |
| D-013 | Chaos engineering | 40 | DAY-197 | 32 | 3 | 8 | PLANNED |
| D-014 | FinOps and cloud cost optimization | 40 | DAY-213 | 33 | 3 | 8 | PLANNED |
| D-015 | Data engineering foundations | 22 | DAY-289 | 19 | 2 | 7 | PLANNED |
| D-016 | ML fundamentals and model evaluation | 35 | DAY-009 | 28 | 4 | 9 | PLANNED |
| D-017 | AI governance and risk assessment | 40 | DAY-265 | 34 | 4 | 8 | PLANNED |
| D-018 | AI data provenance | 79 | DAY-197 | 65 | 7 | 10 | PLANNED |
| D-019 | Model serving and inference optimization | 22 | DAY-289 | 18 | 2 | 7 | PLANNED |
| D-020 | Human-in-the-loop workflows | 36 | DAY-245 | 30 | 3 | 7 | PLANNED |
| D-021 | MLOps fundamentals | 26 | DAY-289 | 22 | 3 | 7 | PLANNED |
| D-022 | Model Context Protocol (MCP) | 32 | DAY-229 | 27 | 3 | 7 | PLANNED |
| D-023 | AI observability and tracing | 28 | DAY-265 | 24 | 3 | 7 | PLANNED |
| D-024 | AI red teaming | 28 | DAY-265 | 24 | 3 | 7 | PLANNED |
| D-025 | Data labeling and dataset quality | 52 | DAY-245 | 43 | 4 | 9 | PLANNED |

## 2. Project traceability

| Project ID | Name | Source modules | Related days | Milestones | Disciplines | Status |
|---|---|---|---:|---:|---:|---|
| P-001 | Personal Finance Manager | M01;M02;M03;M04;M05 | 61 | 3 | 7 | PLANNED |
| P-002 | E-commerce Platform | M05;M06;M07;M08;M09;M10;M11;M12;M13;M15;M20 | 171 | 3 | 25 | PLANNED |
| P-003 | Booking Management System | M09;M10;M11;M12;M13;M14;M20 | 111 | 3 | 25 | PLANNED |
| P-004 | ERP / Multi-tenant SaaS | M10;M11;M12;M13;M15;M19;M20;EXT-A | 112 | 3 | 25 | PLANNED |
| P-005 | Banking Ledger Simulator | M09;M10;M12;M13;M14;M19 | 97 | 3 | 13 | PLANNED |
| P-006 | Realtime Collaboration Platform | M07;M08;M14;M15 | 72 | 3 | 9 | PLANNED |
| P-007 | Document Intelligence / RAG | M14;M15;M16;M17;M18;M20 | 92 | 3 | 25 | PLANNED |
| P-008 | Multi-Agent Research Assistant | M16;M17;M18 | 48 | 3 | 10 | PLANNED |
| P-009 | AI Customer Support SaaS | M08;M12;M15;M16;M17;M18;M19;M20;EXT-A;EXT-D | 134 | 3 | 25 | PLANNED |
| P-010 | Production AI Platform | M13;M15;M16;M18;M19;M20;EXT-D | 88 | 3 | 25 | PLANNED |
| P-011 | Data Pipeline and Knowledge Ingestion Lab | EXT-B | 10 | 3 | 4 | PLANNED |
| P-012 | ML Experiment and Inference Service | EXT-C | 10 | 3 | 4 | PLANNED |

## 3. Requirement traceability

52 requirement rows are recorded in `reference/requirement-traceability.csv` (20 core modules, 4 extension groups, 12 projects and sequencing constraints).

## 4. Prerequisite and sequencing check

- SQL before ORM: DAY-130 precedes DAY-131.
- JavaScript/TypeScript before React/Next.js: DAY-091 precedes DAY-092.
- Docker before Kubernetes: DAY-219 precedes DAY-224.
- Modular monolith before microservices: DAY-153 precedes DAY-281.
- Direct LLM APIs before agent frameworks: DAY-236 precedes DAY-245.
- Foundational Python before async programming: DAY-041 precedes DAY-197.
- Relational fundamentals before PostgreSQL internals: DAY-130 precedes DAY-181.
- API fundamentals before contract testing: DAY-152 precedes DAY-170.
- Basic testing before contract testing: DAY-040 precedes DAY-170.
- Data foundations before data engineering extension: DAY-130 precedes DAY-307.
- ML foundations before advanced MLOps: DAY-326 precedes DAY-329.
- Basic AI app development before AI governance: DAY-244 precedes DAY-265.

## 5. Gaps and conflicts

| Gap/conflict ID | Description | Decision | Status |
|---|---|---|---|
| C-001 | Core module table summed to 298 vs stated 300 | Added one consolidation/gate day to Module 3 (21) and Module 9 (17); core total 300 | RESOLVED |
| C-002 | Planning artifact paths differed between task brief and agent-spec | Adopt root `CURRICULUM-INDEX.md` and `reference/` machine-readable files; update manifest/workflow | RESOLVED |
| C-003 | Lesson-type vocabulary differed | Canonical five types; retain legacy aliases | RESOLVED |
| R-001 | Older optional-extension wording | Normalized to 30-Day Mandatory Extension | RESOLVED |

## 6. Completion criteria

- [x] All eight source documents read and cited.
- [x] Exactly 300 core + 30 extension days allocated.
- [x] Extension 6 + 10 + 10 + 4.
- [x] All 12 projects present and mapped.
- [x] All 25 disciplines have lesson, practical, assessment and project rows.
- [x] Prerequisite edges consistent with the dependency map.
- [x] Every conflict recorded with an ID and status.
- [x] No invented IDs; IDs resolve in the registry.

Run `python tools/validate_curriculum.py --structural` to re-check this audit's
machine-readable companions.
