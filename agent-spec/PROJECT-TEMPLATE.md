---
project_id: P-NNN
title: "[Exact source project name]"
status: PLANNED              # NOT_STARTED | PLANNED | DRAFTED | REVIEWED | VERIFIED | BLOCKED
# all three stages are required by PROJECT-MAP.md
stages:
  - learning
  - engineering
  - production
mandatory_disciplines: []    # list of D-NNN IDs
related_days: []             # list of DAY-NNN IDs
sequence: 1                  # delivery order 1-12 from reference/project-traceability.csv
prerequisites: []            # project IDs that must be delivered first
---

# Project NN --- \[Exact source project name\]

> **Metadata is machine-read** by `tools/validate_curriculum.py`. It parses the
> YAML front matter at the very top of `PROJECT-SPEC.md`. The twelve project IDs
> are fixed in `reference/curriculum-registry.json`; never renumber or reuse
> them. Delivery order is `sequence` (1–12), not the numeric suffix of the ID:
> P-011 is delivered before P-007 and P-012 before P-010. Exact project scope is
> governed by `PROJECT-MAP.md`.

## 1. Identity and traceability

Project ID, exact source-map entry, delivery sequence, prerequisites, related
modules/days and mandatory disciplines. Must agree with the YAML metadata and
`reference/project-traceability.csv`.

## 2. Problem brief

Problem, intended users and context.

## 3. Learning outcomes

Observable capabilities the learner will demonstrate.

## 4. Scope and non-goals

In-scope, explicit exclusions, assumptions and constraints.

## 5. Requirements

Functional requirements with stable `FR-NNN` IDs; non-functional requirements
with `NFR-NNN` IDs and testable acceptance criteria.

## 6. Domain model

Glossary, entities/value objects/aggregates where appropriate, business rules,
invariants, state transitions and rejection behavior. Include accounting rules
where relevant.

## 7. Data design

ERD/model, keys, constraints, relationships, indexes, ownership,
retention/deletion, lineage, synthetic/licensed datasets and migration strategy.

## 8. Architecture and technology

Architecture diagram and stack rationale following `TECH-STACK-STRATEGY.md`;
ADRs for consequential choices.

## 9. API/event contracts

Schemas, errors, versioning, idempotency, authorization and compatibility tests
where applicable.

## 10. Security, privacy and responsible AI

Threats, trust boundaries, permissions, secrets, privacy, audit, misuse and
human approval.

## 11. Cross-cutting engineering checklist

Every applicable project must consider each concern below. Mark the row
honestly; a project is not required to implement a concern that is not
technically justified, but it must justify exclusion. Do not force a technology
into a project merely to tick a box.

- **Applies:** `yes` or `no`.
- **Status:** `planned`, `implemented`, `verified`, or `not_applicable`.
- **Evidence / justification:** for `implemented` and `verified`, give a concrete
  artifact, test name/command and result. For `not_applicable`, state why the
  concern does not apply. "N/A" alone is not sufficient.

| # | Concern | Discipline ID(s) | Applies | Status | Evidence / justification |
|---|---|---|---|---|---|
| 1 | Accessibility and inclusive design | D-004 | yes/no | planned | |
| 2 | Internationalization and localization | D-005 | yes/no | planned | |
| 3 | Feature flags and rollback | D-011 | yes/no | planned | |
| 4 | Software supply-chain security and SBOM | D-012 | yes/no | planned | |
| 5 | Chaos engineering and recovery | D-013 | yes/no | planned | |
| 6 | FinOps and cost optimization | D-014 | yes/no | planned | |
| 7 | Data governance and provenance | D-007, D-018 | yes/no | planned | |
| 8 | Privacy engineering | D-008 | yes/no | planned | |
| 9 | AI risk assessment and red teaming | D-017, D-024 | yes/no | planned | |
| 10 | Human-in-the-loop approval | D-020 | yes/no | planned | |
| 11 | AI observability and tracing | D-023 | yes/no | planned | |

A `verified` row requires reproducible evidence, not a claim. The strict
validator reports checklist rows that are still `planned` when the project is
marked `VERIFIED`.

## 12. Three stages

### A --- Learning version

Goal, included features, excluded complexity, milestones, acceptance criteria
and tests.

### B --- Engineering version

Validation, correctness, data integrity, testing, security/privacy and
milestones.

### C --- Production-minded version

Justified deployment, CI/CD, observability/SLOs, load/performance,
failure/recovery, cost and runbooks.

## 13. Milestone plan

| Milestone ID | Name | Prerequisites | Outcomes | Deliverables | Acceptance evidence |
|---|---|---|---|---|---|
| | | | | | |

## 14. Test strategy

Unit, integration, contract, E2E, security, performance and resilience tests as
appropriate.

## 15. Repository deliverables

Expected files; separate starter code, tests, fixtures and instructor
solutions.

## 16. Assessment

Map source project rubric and pass rules; include demo and an unseen
change/defense.

## 17. Defense questions

Business value, invariants, architecture, failure, security/privacy,
performance/cost and trade-offs.

## 18. References

Official sources with version/date verification.
