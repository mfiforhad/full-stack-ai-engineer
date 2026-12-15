# Project Generation Specification

## Portfolio lock

Preserve all 12 source projects, with stable IDs from
`reference/curriculum-registry.json`, delivered in dependency order:

1. Personal Finance Manager (`P-001`)
2. E-commerce Platform (`P-002`)
3. Booking Management System (`P-003`)
4. ERP / Multi-tenant SaaS (`P-004`)
5. Banking Ledger Simulator (`P-005`)
6. Realtime Collaboration Platform (`P-006`)
7. Document Intelligence / RAG (`P-007`)
8. Multi-Agent Research Assistant (`P-008`)
9. AI Customer Support SaaS (`P-009`)
10. Production AI Platform (`P-010`)
11. Data Pipeline and Knowledge Ingestion Lab (`P-011`, sequence 7)
12. ML Experiment and Inference Service (`P-012`, sequence 8)

Delivery sequence is data, not the numeric ID: P-011 precedes P-007 (sequence
9) so retrieval is built on a working pipeline, and P-012 precedes P-010
(sequence 12) so serving is measured before production AI operations. Do not
renumber, merge, drop or replace a project. The source `PROJECT-MAP.md` governs
each project's detailed scope and skill mapping.

## Three stages for every project

**Learning version:** smallest useful implementation, central concept, minimal
dependencies, clear manual tests.

**Engineering version:** validation, business rules, data integrity, migrations,
appropriate tests, error handling, maintainable structure, security/privacy and
contracts where relevant.

**Production-minded version:** deployment/CI/CD, observability/SLOs,
performance/load, failure/recovery, cost visibility and runbooks only where
justified.

`PROJECT-TEMPLATE.md` requires the metadata fields `project_id`, `title`,
`status`, `stages`, `mandatory_disciplines`, `related_days`, `sequence` and
`prerequisites`. Sequence must be unique 1–12 and prerequisites must have lower
sequences.

## Cross-cutting engineering checklist

Every `PROJECT-SPEC.md` must include the 11-item checklist in
`PROJECT-TEMPLATE.md`:

1. Accessibility and inclusive design
2. Internationalization and localization
3. Feature flags and rollback
4. Software supply-chain security and SBOM
5. Chaos engineering and recovery
6. FinOps and cost optimization
7. Data governance and provenance
8. Privacy engineering
9. AI risk assessment and red teaming
10. Human-in-the-loop approval
11. AI observability and tracing

Mark each row with `applies` (yes/no) and `status`
(planned/implemented/verified/not_applicable). `not_applicable` needs a written
justification. `implemented` and `verified` need concrete evidence (artifact,
test command/result). Do not force a technology into a project when it is not
technically justified.

## Project specification requirements

Use `PROJECT-TEMPLATE.md`. Include identity/source mapping, learning outcomes,
problem/users, scope/non-goals, functional and non-functional requirements,
domain vocabulary/business rules/invariants, data model, architecture/stack
rationale, API/event contracts where applicable, security/privacy/threat
analysis, prerequisites, milestones, acceptance criteria, test strategy, data
provenance/licensing, operations/cost, assessment rubric, demo/defense questions
and verified references.

## Implementation artifacts

As appropriate: README, PROJECT-SPEC, architecture/ERD/ADRs/API/threat docs,
frontend/backend/infra, tests/fixtures, migrations/seeds, `.env.example`
placeholders, runbook, assessment and changelog. Do not force every project to
use every technology.

## Safety

Use synthetic data. Banking Ledger Simulator is a simulation, never a real bank.
Payment flows use sandbox/test mode and verified webhooks. AI agents use bounded
tools, schema validation, least privilege, execution limits, audit and human
approval for consequential actions. RAG respects permissions, deletion and
provenance. ML documents splits, leakage, baselines, evaluation and inference
limitations.

## Validation

Run `python tools/validate_curriculum.py --planned` and
`python tools/validate_curriculum.py --authored` after generating a project
and `--strict` for release validation. Strict mode requires exactly 12
`PROJECT-SPEC.md` files, resolved references and the correct delivery order. A
project marked `VERIFIED` must have application checklist rows marked
`verified` with evidence.
