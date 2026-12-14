# Full-Stack AI Engineer --- Master Curriculum

**Core pathway:** 300 study days (1,500 hours)\
**30-Day Mandatory Extension:** 30 study days (150 hours)\
**Complete pathway:** 330 study days (1,650 hours), at five focused
hours per study day.

The 30-Day Mandatory Extension is required to complete the full 330-day
curriculum. It is not optional and is not an elective.

This is a competency-based curriculum, not an employment guarantee.
Completion means demonstrating the ability to discover a business
problem, build a full-stack product, engineer its data and APIs,
secure/test/deploy/observe it, and deliver AI capabilities that are
evaluated and controlled.

## Graduate competencies

A graduate can: - Build accessible responsive interfaces with HTML, CSS,
JavaScript, TypeScript, React and Next.js. - Design relational schemas
and operate PostgreSQL, including SQL, indexes, transactions,
concurrency, backups and recovery. - Build professional Python/FastAPI
APIs with Pydantic, SQLAlchemy, Alembic, auth, authorization, tests and
observability. - Design modular systems and explain distributed-systems
trade-offs. - Deploy, monitor, load-test and recover applications. -
Integrate LLMs, tool calling, RAG, agents and evaluations safely. -
Build reliable data pipelines and understand foundational
machine-learning concepts. - Translate stakeholder needs into
requirements, acceptance criteria and measurable outcomes.

## Core curriculum --- 300 days

  ----------------------------------------------------------------------------------
                    \# Module                           Days Coverage
  -------------------- ---------------- -------------------- -----------------------
                     1 Computer and                        8 Files, processes,
                       engineering                           memory, terminal,
                       foundations                           editor, Git, debugging

                     2 Programming                        12 Variables, control
                       logic and                             flow, functions,
                       mathematics                           decomposition, logic,
                                                             basic statistics

                     3 Python                             21 Data types,
                       engineering                           collections, functions,
                                                             modules, exceptions,
                                                             typing, packaging,
                                                             testing

                     4 Data structures                    12 Complexity, arrays,
                       and algorithms                        maps, sets, stacks,
                                                             queues, trees, sorting,
                                                             searching

                     5 Internet,                           8 DNS, HTTP, TLS, TCP/IP
                       networking and                        concepts,
                       developer tools                       browser/server model,
                                                             CLI, Git

                     6 HTML, CSS and UI                   12 Semantic HTML, forms,
                       foundations                           responsive CSS,
                                                             accessibility, browser
                                                             rendering

                     7 JavaScript and                     18 Language fundamentals,
                       TypeScript                            DOM, async/event loop,
                                                             modules, types,
                                                             generics

                     8 React, Next.js                     22 Components, state,
                       and frontend                          routing, server/client
                       engineering                           model, forms, caching,
                                                             UI systems, E2E

                     9 SQL and                            17 ERD, normalization,
                       relational                            keys, constraints,
                       database design                       joins, transactions,
                                                             e-commerce schema

                    10 PostgreSQL,                        22 PostgreSQL, ORM,
                       SQLAlchemy and                        sessions, migrations,
                       FastAPI                               CRUD, validation, DI,
                                                             API fundamentals

                    11 Software                           14 Modular monolith,
                       architecture and                      layering, contracts,
                       professional API                      pagination, versioning,
                       engineering                           idempotency, ADRs

                    12 Testing,                           14 pytest, Testcontainers,
                       security and                          property/API tests,
                       quality                               auth, OWASP, threat
                       engineering                           modeling

                    13 Advanced                           16 B-tree/GIN/BRIN, query
                       database and                          plans, MVCC, WAL,
                       performance                           vacuum, locks,
                       engineering                           isolation, PITR

                    14 Async, messaging                   16 Event loop, async
                       and distributed                       DB/HTTP, Redis, Celery,
                       systems                               retries, DLQ,
                                                             WebSockets, SSE, CAP,
                                                             sagas

                    15 Cloud, DevOps                      16 Docker, Compose, Nginx,
                       and                                   HTTPS, CI/CD, cloud,
                       infrastructure                        secrets, Terraform,
                       engineering                           Kubernetes

                    16 LLM and                            16 Provider APIs,
                       generative AI                         prompting, structured
                       engineering                           outputs, tools,
                                                             streaming, context,
                                                             cost

                    17 RAG, agents and                    20 Ingestion, chunking,
                       advanced AI                           embeddings, pgvector,
                       systems                               hybrid retrieval,
                                                             reranking, citations,
                                                             agents

                    18 Production AI                      12 Golden sets,
                       engineering and                       quality/cost/latency,
                       evaluations                           tracing, guardrails,
                                                             fallback, monitoring

                    19 Advanced system                    12 Capacity, availability,
                       design and                            multi-tenancy,
                       enterprise                            replicas, partitioning,
                       architecture                          sharding, CQRS, DR

                    20 Capstone and                       12 Build, document, test,
                       professional                          secure, deploy,
                       engineering                           observe, load-test and
                       assessment                            defend a product

                       **Total**                     **300** 
  ----------------------------------------------------------------------------------

### Core allocation note (resolves C-001)

The per-module table sums to the required **300** core days. Modules 3 and 9
each carry one additional **consolidation and gate day** (Module 3: 20 → 21;
Module 9: 16 → 17) because those modules absorb the heaviest mandatory
additions relative to their length and act as prerequisite gates for later
work. All other module totals are unchanged; no module was shortened and no
topic was removed. The educational rationale, alternatives considered and
validation evidence are recorded in `reference/SOURCE-DECISIONS.md` (C-001).
The 30-Day Mandatory Extension remains exactly 30 days (6 + 10 + 10 + 4), for
330 total days at 1,650 hours.

### Required topic coverage

**Foundations and programming:** CPU/RAM/storage/processes/filesystems;
shell and package managers; Git branches/merges/code review; debugging
and documentation; Python iterators, generators, decorators, context
managers, dataclasses, typing, protocols, environments and packaging;
Big-O intuition, recursion, trees, heaps and graphs.

**Frontend:** semantic HTML, CSS cascade/box model/flexbox/grid,
responsive design, accessibility (keyboard, focus, labels, contrast,
reduced motion), JavaScript closures/promises/async-await/event
loop/fetch, TypeScript narrowing/generics, React
composition/state/effects/forms, Next.js routing and server/client
components, Tailwind, TanStack Query/Table, React Hook Form, Zod,
shadcn/ui/Radix, Motion, Recharts, Lucide, Playwright, SEO basics,
i18n/localization and RTL.

**SQL and PostgreSQL:** ERD, cardinality, normalization, constraints,
joins, subqueries, CTEs, window functions, views/materialized views,
triggers, transactions; B-tree, GIN, BRIN, composite/partial/covering
indexes, EXPLAIN/ANALYZE, planner statistics, MVCC, WAL,
vacuum/autovacuum, row locks, deadlocks, isolation, roles, RLS, backups,
restore drills and PITR.

**Backend and security:** SQLAlchemy models/relationships/sessions/unit
of work/async sessions/pooling; Alembic; FastAPI routing, Pydantic,
dependency injection, middleware, errors, pagination/filtering/sorting,
request IDs, structured logs, API versioning/deprecation, idempotency;
password hashing, cookies/sessions/JWT/refresh, OAuth2/OIDC concepts,
RBAC/ABAC, CSRF, XSS, SQL injection, SSRF, least privilege,
audit/privacy, rate limits, payment sandbox and webhook verification.

**Testing and operations:** unit/integration/E2E, pytest,
Testcontainers, Hypothesis, Schemathesis, contract testing, Playwright;
Docker, Compose, Nginx, HTTPS, CI/CD, zero-downtime migrations, Dev
Containers; Redis cache/invalidation/TTL, Celery, RabbitMQ, Kafka
concepts, retries, DLQs, outbox/inbox, WebSockets, SSE, presence;
OpenTelemetry logs/metrics/traces, SLOs/SLIs, alerts, Locust/k6,
profiling, PgBouncer, replicas, partitioning, sharding, WAL archiving,
RPO/RTO and recovery drills.

**AI and architecture:** direct OpenAI/Anthropic/Google APIs,
tokens/context, structured output, streaming, tool calling, retries/rate
limits/cost; RAG
parsing/OCR/chunking/metadata/embeddings/pgvector/hybrid
search/reranking/citations/permission-aware retrieval/deletion; agents
with state, bounded planning, verification, memory, human approval and
safe tools; evaluation, prompt/model versioning, guardrails, prompt
injection, red teaming, fallback, model routing, cost controls; Clean
Architecture, DDD foundations, modular monoliths, ADRs, CAP, sagas,
CQRS, microservices only when justified, FinOps and DR.

## 30-Day Mandatory Extension

These subjects are mandatory. They receive dedicated time and are not
compressed into the 300-day core. The 30-Day Mandatory Extension must be
completed to finish the full 330-day curriculum.

  --------------------------------------------------------------------------
  Mandatory Extension                           Days Deliverable
  --------------------- ---------------------------- -----------------------
  A. Product and                                   6 Product brief, workflow
  business engineering                               map, user stories,
                                                     acceptance criteria,
                                                     prioritised backlog

  B. Data engineering                             10 Ingestion/transform
  for AI                                             pipeline with data
                                                     contracts, quality,
                                                     lineage and replay

  C. Machine-learning                             10 Reproducible ML
  foundations                                        experiment, evaluation
                                                     report and inference
                                                     API

  D. AI governance and                             4 Risk register,
  model operations                                   provenance/versioning
                                                     checklist, release and
                                                     monitoring plan

  **Total**                                   **30** 
  --------------------------------------------------------------------------

### A. Product and business engineering --- 6 days

1.  Stakeholders, user interviews, observation and problem framing.
2.  Business processes, workflow diagrams, domain vocabulary and pain
    points.
3.  Requirements, user stories, acceptance criteria and non-functional
    requirements.
4.  Prioritisation, MVP, scope, roadmap, assumptions and risk.
5.  Product metrics, analytics events, feedback and experimentation.
6.  Product review: trace requirements to tests and shipped behavior.

### B. Data engineering for AI --- 10 days

1.  Data lifecycle, source ownership, formats, permissions and
    contracts.
2.  Batch ingestion from files, APIs and object storage.
3.  ETL/ELT, transformation, normalization, deduplication and
    idempotency.
4.  Validation, schema evolution, failure handling and quarantine.
5.  Metadata, lineage, provenance, retention and deletion.
6.  Orchestration, scheduling, retries, checkpoints and replay.
7.  Streaming, event time, late events, ordering and delivery semantics.
8.  Quality, freshness, completeness, drift and anomaly monitoring.
9.  Build an ingestion pipeline that feeds a knowledge index.
10. Test, document and report pipeline recovery and data quality.

### C. Machine-learning foundations --- 10 days

1.  Features, labels, examples, training and inference.
2.  Supervised/unsupervised learning; classification/regression.
3.  Train/validation/test splits, leakage and reproducibility.
4.  Baselines, loss and optimization intuition.
5.  Overfitting, underfitting, regularization and generalization.
6.  Confusion matrix, precision, recall, F1, ROC-AUC and thresholds.
7.  Embeddings and similarity: strengths and limitations.
8.  Fine-tuning vs prompting vs RAG; transfer learning concepts.
9.  Inference: batching, latency, throughput, GPU/CPU, memory and
    quantization.
10. Reproducible experiment, evaluation report and inference API.

### D. AI governance and model operations --- 4 days

1.  Intended use, risk, misuse cases and human accountability.
2.  Data/model/prompt provenance, versioning, approvals and audit.
3.  Red-team prompt injection, data leakage, unsafe tools and
    over-trust.
4.  Release gates, monitoring, incident response, rollback and
    re-evaluation.

## Multi-project portfolio

1.  Personal Finance Manager --- Python, logic, data structures,
    persistence and tests.
2.  E-commerce Platform --- React/Next, FastAPI, PostgreSQL, ERD,
    orders, inventory and payment sandbox.
3.  Booking Management System --- transactions, concurrency, conflict
    prevention, idempotency and realtime.
4.  ERP / Multi-tenant SaaS --- business workflows, DDD, modular
    architecture, RBAC/ABAC, tenant isolation and audit.
5.  Banking Ledger Simulator --- double-entry accounting, ACID, MVCC,
    locks, idempotency and reconciliation (simulation only).
6.  Realtime Collaboration Platform --- WebSockets, SSE, Redis, queues,
    presence and delivery semantics.
7.  Document Intelligence / RAG --- OCR, ingestion, pgvector, hybrid
    retrieval, citations, permissions and evaluation.
8.  Multi-Agent Research Assistant --- LLM tools, bounded workflows,
    state, verification and human approval.
9.  AI Customer Support SaaS --- RAG, agents, streaming, multi-tenancy,
    handoff, evaluation and cost controls.
10. Production AI Platform --- model gateway, provider routing,
    Kubernetes, Terraform, OpenTelemetry, SLOs and DR.
11. Data Pipeline and Knowledge Ingestion Lab --- ETL/ELT, quality,
    lineage, replay and data contracts.
12. ML Experiment and Inference Service --- dataset splits, baselines,
    metrics, model serving and monitoring.

## Daily teaching pattern

**Problem → Learn → Build → Test → Break → Improve → Explain**

Suggested five-hour day: 45m problem/concept; 90m guided implementation;
75m independent challenge; 45m tests/debugging; 30m notes/retrieval
practice; 15m Git checkpoint. Every sixth study day is integration,
revision, code review and assessment; take a regular rest day.

Each lesson states prerequisites, outcomes, why the concept matters,
plain-language explanation, small examples, guided build, independent
task, tests, common errors, completion criteria, review questions and
Git checkpoint.

Teach just in time: concurrency when bookings collide, security when
authentication is built, and evaluation when an AI feature can fail.
Revisit each at greater depth later. Never assume command-line, Git,
math or programming knowledge. Use concrete examples before equations.
Teach SQL before ORM, JavaScript before React, Docker before Kubernetes,
modular monolith before microservices, direct LLM APIs before agent
frameworks. Use safe sandboxes for payments and banking.

## Graduation quality gates

A module passes only when the learner can explain concepts, implement
independently, test edge cases, diagnose a defect, discuss
security/performance/failure modes and document the work. The assessment
rubric and portfolio requirements are in `ASSESSMENT-STRATEGY.md`.

## Mandatory integrated-topic register (additive curriculum update)

**Policy:** Every topic below is mandatory. None is an optional extra, elective, or “nice to know” item. The existing 300-day core, its module/day allocations, the 30-Day Mandatory Extension, all existing subjects, and all 12 projects remain in place. The additions below are taught in prerequisite order and assessed through the existing module gates and project milestones. Where a topic is introduced in the core and deepened in the extension, both encounters are required.

### Prerequisite-ordered placement in the existing 300-day core

| Existing module | Mandatory additions and explicit outcomes |
|---|---|
| 1. Computer and engineering foundations | Software supply-chain vocabulary: source, dependency, lockfile, build artifact, registry, SBOM and provenance; safe developer workstation and secret-handling foundations. |
| 2. Programming logic and mathematics | Accounting arithmetic, percentages, rates, rounding, precision and basic probability/statistics needed for financial calculations and ML evaluation. |
| 3. Python engineering | Data validation, deterministic transformations, structured logging, testable business rules and safe dependency management. |
| 4. Data structures and algorithms | Domain concepts as entities/value objects; rule evaluation, invariants and state transitions; data structures for ledgers, audit events and workflow state. |
| 5. Internet, networking and developer tools | Browser/server request lifecycle; DNS, TCP, TLS, HTTP caching, cookies, connection reuse, latency and failure; browser rendering pipeline including parsing, DOM/CSSOM, style, layout, paint, compositing, event loop and critical rendering path. |
| 6. HTML, CSS and UI foundations | Accessibility and inclusive design as engineering requirements: semantic structure, keyboard-only operation, focus order/visibility, screen-reader names, contrast, error identification, reduced motion, responsive zoom and assistive-technology testing. Internationalization foundations: locale-aware dates/numbers/currency, Unicode, language metadata, translation-ready content and RTL layout. |
| 7. JavaScript and TypeScript | Browser event loop/rendering interaction, fetch/network failure states, abort/cancellation, cache behavior, locale APIs, Unicode-safe string handling and client-side accessibility behavior. |
| 8. React, Next.js and frontend engineering | Accessible component and form patterns; localization architecture, translation catalogs, pluralization, locale routing, RTL; performance diagnosis across rendering, hydration, caching and network waterfall. |
| 9. SQL and relational database design | Domain modeling and business rules: entities, value objects, aggregates, invariants, lifecycle/state transitions, domain events and bounded contexts. Data governance: ownership, stewardship, classification, quality, retention, lineage, provenance and deletion. Financial domain schema: chart of accounts, journal, debit/credit, posting, reconciliation, currency and immutable entries. |
| 10. PostgreSQL, SQLAlchemy and FastAPI | Accounting-safe decimal/money representation, balanced journal transactions, idempotent posting, auditability and reconciliation; API schema and validation foundations; privacy-aware data access and retention/deletion implementation. |
| 11. Software architecture and professional API engineering | Product discovery and requirements traceability in a real product brief; OpenAPI-first API contract design, compatibility/versioning, error semantics, pagination, idempotency and schema evolution; domain services and explicit business-rule boundaries. |
| 12. Testing, security and quality engineering | Contract tests and consumer-driven contract workflow (provider verification, consumer expectations, compatibility); privacy engineering (data minimization, purpose limitation, consent/notice where applicable, access, retention, deletion, export, audit and privacy threat modeling); dependency/SBOM/artifact integrity checks and secure build pipeline. |
| 13. Advanced database and performance engineering | Governance controls in the database lifecycle; data lineage and change history; financial integrity under concurrency; privacy-preserving logs and analytics; backup, retention and deletion verification. |
| 14. Async, messaging and distributed systems | Feature flags and progressive delivery for distributed releases; chaos engineering foundations including controlled fault injection, resilience hypotheses, graceful degradation, recovery and rollback; contract compatibility across asynchronous consumers; event/data provenance. |
| 15. Cloud, DevOps and infrastructure engineering | Software supply-chain security in CI/CD: dependency and secret scanning, SBOM generation, artifact signing/verification, image scanning, build provenance and policy gates. FinOps: tagging, budgets, allocation, unit economics, cost per tenant/request/AI interaction, forecasting and optimization. Feature flag operations, canary/percentage rollout, kill switch and audit. |
| 16. LLM and generative AI engineering | Model Context Protocol (MCP): host/client/server concepts, tools/resources/prompts, transport and lifecycle, schemas, authorization, trust boundaries and safe server implementation. AI data provenance foundations: model/prompt versions, input sources and permissions. |
| 17. RAG, agents and advanced AI systems | Dataset and document provenance, source versioning, permission-aware retrieval, deletion propagation, labeling/annotation quality and dataset versioning; human-in-the-loop review, approval, escalation and audit. |
| 18. Production AI engineering and evaluations | AI governance and risk assessment; AI observability/tracing across model, prompt, retrieval and tool spans; red teaming for prompt injection, leakage, unsafe tool use and misuse; model quality/cost/latency monitoring and escalation. |
| 19. Advanced system design and enterprise architecture | Chaos/recovery game days, failure-domain analysis, FinOps/capacity trade-offs, data governance operating model, privacy-by-design and AI risk ownership. |
| 20. Capstone and professional engineering assessment | End-to-end evidence: product discovery → requirements → domain and data model → accessible/localized product → API/consumer contracts → privacy/security → supply-chain controls → feature-flagged rollout → observability/chaos/recovery → cost model → data/AI provenance and governance where AI is used. |

### 30-Day Mandatory Extension: preserve the existing 6 + 10 + 10 + 4 allocation

The extension remains exactly 30 days. Its existing deliverables and day counts are retained; the following required outcomes are added inside those days rather than replacing existing content.

- **A. Product and business engineering (6 days):** add structured discovery methods, stakeholder interview synthesis, assumption mapping, jobs/workflows, functional and non-functional requirements, acceptance criteria, prioritization rationale, MVP boundaries and traceability. Domain vocabulary and business-rule discovery must be included.
- **B. Data engineering for AI (10 days):** add governance roles/ownership, classification, data contracts, lineage and provenance, retention/deletion propagation, annotation guidelines, label quality, inter-annotator agreement, dataset versioning and quality gates.
- **C. Machine-learning foundations (10 days):** add dataset quality and labeling bias, representative sampling, leakage controls, model selection and evaluation limitations, calibration/threshold decisions, reproducible model artifacts, serving/inference optimization and measurable latency/throughput/cost.
- **D. AI governance and model operations (4 days):** expand to documented AI risk assessment, intended-use boundaries, provenance/model cards, MLOps lifecycle (experiment tracking, registry, deployment, monitoring, drift, rollback), AI tracing/observability, red-team report, human oversight and MCP security review.

### Required completion rule

A topic is not complete because it appears in a reading list. Each mandatory topic needs: (1) a plain-language explanation, (2) a prerequisite-aware implementation or analysis lab, (3) tests or verifiable evidence, (4) a failure/abuse/edge-case discussion, and (5) an assessment mapped in `ASSESSMENT-STRATEGY.md`. A learner may not mark the pathway complete while any mandatory-topic assessment is missing or below its pass criterion.
