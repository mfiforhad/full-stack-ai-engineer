# Full-Stack AI Engineer — Master Curriculum

**Structure:** one integrated journey — Stages A–I, 33 modules, 430 study
days (2,150 focused hours at five hours per day), 12 projects and 25
mandatory disciplines.

**Status:** planning. `reference/curriculum-registry.json` is the
canonical machine-readable record; `reference/DAY-MAP.csv` is the
canonical day-by-day map. Both are produced by
`tools/generate_curriculum_plan.py` and checked by
`tools/validate_curriculum.py`.

This is a competency-based curriculum, not an employment guarantee.
Completion means demonstrating the ability to discover a business
problem, build a full-stack product, engineer its data and APIs,
secure/test/deploy/observe it, and deliver AI capabilities that are
evaluated, governed and controlled.

## Why an integrated 430-day design

The previous edition kept a 300-day core plus a separate 30-day
mandatory extension. The source requirements now also mandate 11 AI
engineering topics (transformers, model selection, fine-tuning/PEFT,
retrieval evaluation, early LLM evaluation, multimodal, inference
optimization, AI gateways, data-pipeline operations, context/harness
engineering, and user-feedback loops), each with a lesson, a lab, and
assessment evidence.

Compressing those topics into 330 days would have cut existing
subjects. Instead the extension material is folded into the mainline
where its prerequisites live (product discovery early, data pipelines
before RAG, ML foundations before model selection and serving,
governance with production AI) and 100 additional days are allocated.
No subject, discipline or project from the source set was removed. The
full rationale, alternatives and conflict record live in
`reference/SOURCE-DECISIONS.md`.

## Graduate competencies

A graduate can:

- Build accessible, localized, responsive interfaces with HTML, CSS,
  JavaScript, TypeScript, React and Next.js.
- Design relational schemas and operate PostgreSQL, including SQL,
  indexes, transactions, concurrency, backups and recovery.
- Build professional Python/FastAPI APIs with Pydantic, SQLAlchemy,
  Alembic, auth, authorization, tests and observability.
- Discover and model a business domain, design API contracts and prove
  contract compatibility.
- Engineer privacy, supply-chain security, feature flags, chaos drills
  and cost models into a running product.
- Build data pipelines and ML baselines and evaluate datasets, models
  and retrieval systems honestly.
- Integrate LLMs, tool calling, RAG, agents, MCP and evaluations
  safely, with provenance, human approval and observability.
- Serve and route models with measured latency, throughput and cost.
- Translate stakeholder needs into requirements, acceptance criteria
  and measurable outcomes.

## Stages

| Stage | Name | Modules | Days |
|---|---|---|---|
| A | Foundations and problem understanding | M01–M05 | 65 |
| B | Web and frontend engineering | M06–M09 | 61 |
| C | Data, databases, backend and domain engineering | M10–M13 | 68 |
| D | Professional software and distributed systems | M14–M16 | 48 |
| E | Data engineering and ML foundations | M17–M20 | 42 |
| F | LLM application engineering | M21–M22 | 28 |
| G | RAG and advanced AI systems | M23–M25 | 38 |
| H | Production AI engineering | M26–M31 | 56 |
| I | System design and capstones | M32–M33 | 24 |

## Modules — 33 modules, 430 days

| # | Module | Days | Day range |
|---|---|---|---|
| M01 | Computer and engineering foundations | 8 | DAY-001–008 |
| M02 | Programming logic and mathematics | 12 | DAY-009–020 |
| M03 | Python engineering | 21 | DAY-021–041 |
| M04 | Data structures and algorithms | 12 | DAY-042–053 |
| M05 | Product discovery, requirements and domain foundations | 12 | DAY-054–065 |
| M06 | Internet, networking and developer tools | 8 | DAY-066–073 |
| M07 | HTML, CSS and accessible UI foundations | 12 | DAY-074–085 |
| M08 | JavaScript and TypeScript | 18 | DAY-086–103 |
| M09 | React, Next.js and frontend engineering | 23 | DAY-104–126 |
| M10 | SQL, relational design and data governance | 18 | DAY-127–144 |
| M11 | PostgreSQL, SQLAlchemy and FastAPI | 22 | DAY-145–166 |
| M12 | Software architecture and professional API engineering | 14 | DAY-167–180 |
| M13 | Testing, security and privacy engineering | 14 | DAY-181–194 |
| M14 | Advanced database and performance engineering | 16 | DAY-195–210 |
| M15 | Async, messaging and distributed systems | 16 | DAY-211–226 |
| M16 | Cloud, DevOps and infrastructure engineering | 16 | DAY-227–242 |
| M17 | Data engineering and pipeline operations | 14 | DAY-243–256 |
| M18 | ML foundations, evaluation and data quality | 14 | DAY-257–270 |
| M19 | Transformer and foundation-model fundamentals | 8 | DAY-271–278 |
| M20 | Model selection and benchmarking | 6 | DAY-279–284 |
| M21 | LLM and generative AI engineering | 20 | DAY-285–304 |
| M22 | Context and harness engineering | 8 | DAY-305–312 |
| M23 | RAG and retrieval engineering | 16 | DAY-313–328 |
| M24 | Retrieval and answer evaluation | 8 | DAY-329–336 |
| M25 | Agents, MCP and human-in-the-loop | 14 | DAY-337–350 |
| M26 | Fine-tuning, PEFT and model adaptation | 8 | DAY-351–358 |
| M27 | Multimodal AI engineering | 8 | DAY-359–366 |
| M28 | Inference optimization and model serving | 12 | DAY-367–378 |
| M29 | AI gateways and model routing | 8 | DAY-379–386 |
| M30 | Production AI: evaluation, observability, governance and MLOps | 14 | DAY-387–400 |
| M31 | User feedback and continuous improvement | 6 | DAY-401–406 |
| M32 | Advanced system design and enterprise architecture | 12 | DAY-407–418 |
| M33 | Capstone and professional engineering assessment | 12 | DAY-419–430 |

**Total: 430 days / 2,150 hours.** Module totals follow the registry;
the exact per-day plan is `reference/DAY-MAP.csv`.

## Required sequencing (hard prerequisites)

These are enforced by the registry and the validator, not merely
suggested in prose:

- Product discovery (DAY-054) before professional API/architecture
  claims (DAY-167).
- JavaScript/TypeScript (DAY-104) before React/Next.js (DAY-127).
- SQL and transactions (DAY-127) before ORM-dependent work (DAY-145).
- API/database fundamentals (DAY-145) before advanced database
  internals (DAY-195).
- Docker (DAY-227) before Kubernetes-tier infrastructure (DAY-407).
- Modular-monolith boundaries (DAY-167) before distributed scaling
  design (DAY-407).
- Data-pipeline operations (DAY-243) before RAG (DAY-313).
- ML fundamentals (DAY-257) before model selection (DAY-279).
- Transformer/foundation-model fundamentals (DAY-271) before LLM API
  engineering (DAY-285).
- Direct LLM APIs and early evaluation (DAY-285) before agents
  (DAY-337), and context/harness engineering (DAY-305) before agents.
- Retrieval evaluation (DAY-329), fine-tuning criteria (DAY-351) and
  measured inference optimization (DAY-367) before production AI
  operations (DAY-387).

## The 25 mandatory disciplines

Every discipline maps to a first introduction, guided practice,
independent practice, a project application and an assessment. The table shows the module where each discipline is first introduced;
many are deepened in later modules. Exact per-discipline milestones are in
`reference/topic-traceability.csv`.

| Discipline | Introduced in |
|---|---|
| D-001 Product discovery and requirements engineering | M05 |
| D-002 Domain modeling and business rules | M03 |
| D-003 Accounting and financial domain fundamentals | M02 |
| D-004 Accessibility and inclusive design | M07 |
| D-005 Internationalization and localization | M07 |
| D-006 Browser rendering and networking internals | M06 |
| D-007 Data modeling and data governance | M10 |
| D-008 Privacy engineering | M11 |
| D-009 API contract design | M11 |
| D-010 Contract and consumer-driven testing | M13 |
| D-011 Feature flags | M15 |
| D-012 Software supply chain security | M01 |
| D-013 Chaos engineering | M15 |
| D-014 FinOps and cloud cost optimization | M16 |
| D-015 Data engineering foundations | M17 |
| D-016 ML fundamentals and model evaluation | M02 |
| D-017 AI governance and risk assessment | M30 |
| D-018 AI data provenance | M15 |
| D-019 Model serving and inference optimization | M18 |
| D-020 Human-in-the-loop workflows | M22 |
| D-021 MLOps fundamentals | M18 |
| D-022 Model Context Protocol (MCP) | M21 |
| D-023 AI observability and tracing | M25 |
| D-024 AI red teaming | M25 |
| D-025 Data labeling and dataset quality | M17 |

## The 11 mandatory AI engineering topics

| ID | Topic | Primary module | Primary project |
|---|---|---|---|
| AT-01 | Transformer and foundation-model fundamentals | M19 | P-012 |
| AT-02 | Model selection and benchmarking | M20 | P-012 |
| AT-03 | Fine-tuning and PEFT | M26 | P-012 |
| AT-04 | Retrieval evaluation | M24 | P-007 |
| AT-05 | Early LLM evaluation | M21 | P-009 |
| AT-06 | Multimodal engineering | M27 | P-009 |
| AT-07 | Inference optimization | M28 | P-010 |
| AT-08 | AI gateways and model routing | M29 | P-010 |
| AT-09 | Data pipeline operations | M17 | P-011 |
| AT-10 | Context and harness engineering | M22 | P-008 |
| AT-11 | User feedback and continuous improvement | M31 | P-009 |

Per-topic milestones are in `reference/new-topics-traceability.csv`.
A topic is introduced, practiced, applied in its project and assessed
at the module gate; reinforcement modules revisit it later.

## Multi-project portfolio

Projects keep their stable IDs but are delivered in dependency order
(`reference/project-traceability.csv`):

| Seq | Project | Purpose | Prerequisites |
|---|---|---|---|
| 1 | P-001 Personal Finance Manager | Python, logic, data structures, persistence, tests | — |
| 2 | P-002 E-commerce Platform | React/Next, FastAPI, PostgreSQL, orders, inventory, payment sandbox | P-001 |
| 3 | P-003 Booking Management System | transactions, concurrency, conflict prevention, idempotency | P-002 |
| 4 | P-005 Banking Ledger Simulator | double-entry accounting, ACID, MVCC, reconciliation (simulation only) | P-003 |
| 5 | P-004 ERP / Multi-tenant SaaS | business workflows, DDD, modular architecture, RBAC/ABAC, tenant isolation | P-002, P-003 |
| 6 | P-006 Realtime Collaboration Platform | WebSockets, SSE, Redis, queues, presence | P-002 |
| 7 | P-011 Data Pipeline and Knowledge Ingestion Lab | ETL/ELT, quality, lineage, replay, data contracts | P-002 |
| 8 | P-012 ML Experiment and Inference Service | dataset splits, baselines, metrics, serving, monitoring | P-011 |
| 9 | P-007 Document Intelligence / RAG | OCR, pgvector, hybrid retrieval, citations, permissions, evaluation | P-011 |
| 10 | P-008 Multi-Agent Research Assistant | LLM tools, bounded workflows, state, verification, human approval | P-007 |
| 11 | P-009 AI Customer Support SaaS | RAG, agents, streaming, multi-tenancy, handoff, evaluation | P-007, P-008 |
| 12 | P-010 Production AI Platform | model gateway, routing, Kubernetes, Terraform, OpenTelemetry, SLOs, DR | P-012, P-009 |

Ordering constraints: P-011 is delivered before P-007 so retrieval is
built on a working pipeline; P-012 before P-010 so serving and
inference optimization are measured before production AI operations.

## Daily teaching pattern

**Problem → Learn → Build → Test → Break → Improve → Explain → Transfer**

Suggested five-hour day: 45m problem/concept; 90m guided
implementation; 75m independent challenge; 45m tests/debugging; 30m
notes and retrieval practice; 15m Git checkpoint. Every sixth study day
is integration, revision, code review and assessment; take a regular
rest day.

Every lesson ends with **Transfer to the Next Build**: an explicit
statement of what was built, which project milestone it feeds, what it
depends on (`transfer_from`), what it unlocks (`transfer_to`), recall
prompts for spaced retrieval, an integration checkpoint, and a
deliberate failure experiment. These are also machine-readable fields
in `reference/DAY-MAP.csv` and in each generated lesson's front matter.

Teach just in time: concurrency when bookings collide, security when
authentication is built, evaluation when an AI feature can fail — then
revisit at greater depth. Never assume command-line, Git, math or
programming knowledge. Teach SQL before ORM, JavaScript before React,
Docker before Kubernetes, modular monolith before microservices, direct
LLM APIs before agent frameworks, and evaluation before production
claims. Use safe sandboxes for payments and banking.

## Graduation quality gates

A module passes only when the learner can explain concepts, implement
independently, test edge cases, diagnose a defect, discuss
security/performance/failure modes, document the work, and show where
it transfers to the next build. Each module gate is one assessment
(A-001–A-033). The rubric and portfolio requirements are in
`ASSESSMENT-STRATEGY.md`.

A topic is not complete because it appears in a reading list. Each
mandatory topic needs: (1) a plain-language explanation, (2) a
prerequisite-aware implementation or analysis lab, (3) tests or
verifiable evidence, (4) a failure/abuse/edge-case discussion, and
(5) an assessment mapped in `ASSESSMENT-STRATEGY.md`. The pathway is
not complete while any mandatory-topic assessment is missing or below
its pass criterion.
