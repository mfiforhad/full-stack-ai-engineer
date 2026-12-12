# Project Generation Specification

## Portfolio lock

Preserve all 12 source projects: 1. Personal Finance Manager 2.
E-commerce Platform 3. Booking Management System 4. ERP / Multi-tenant
SaaS 5. Banking Ledger Simulator 6. Realtime Collaboration Platform 7.
Document Intelligence / RAG 8. Multi-Agent Research Assistant 9. AI
Customer Support SaaS 10. Production AI Platform 11. Data Pipeline and
Knowledge Ingestion Lab 12. ML Experiment and Inference Service

The source `PROJECT-MAP.md` governs each project's detailed scope and
skill mapping.

## Three stages for every project

**Learning version:** smallest useful implementation, central concept,
minimal dependencies, clear manual tests.

**Engineering version:** validation, business rules, data integrity,
migrations, appropriate tests, error handling, maintainable structure,
security/privacy and contracts where relevant.

**Production-minded version:** deployment/CI/CD, observability/SLOs,
performance/load, failure/recovery, cost visibility and runbooks only
where justified.

## Project specification requirements

Use `PROJECT-TEMPLATE.md`. Include identity/source mapping, learning
outcomes, problem/users, scope/non-goals, functional and non-functional
requirements, domain vocabulary/business rules/invariants, data model,
architecture/stack rationale, API/event contracts where applicable,
security/privacy/threat analysis, prerequisites, milestones, acceptance
criteria, test strategy, data provenance/licensing, operations/cost,
assessment rubric, demo/defense questions and verified references.

## Implementation artifacts

As appropriate: README, PROJECT-SPEC, architecture/ERD/ADRs/API/threat
docs, frontend/backend/infra, tests/fixtures, migrations/seeds,
`.env.example` placeholders, runbook, assessment and changelog. Do not
force every project to use every technology.

## Safety

Use synthetic data. Banking Ledger Simulator is a simulation, never a
real bank. Payment flows use sandbox/test mode and verified webhooks. AI
agents use bounded tools, schema validation, least privilege, execution
limits, audit and human approval for consequential actions. RAG respects
permissions, deletion and provenance. ML documents splits, leakage,
baselines, evaluation and inference limitations.
