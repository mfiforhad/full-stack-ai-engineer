# Full-Stack AI Engineer --- Concept Dependency Map

## 1. Ordering principles

1.  Foundations before abstractions: learn browser, HTTP, Python and SQL
    before frameworks hide them.
2.  Correctness before scale: transactions, validation and tests before
    replicas, sharding and Kubernetes.
3.  One layer at a time: understand browser → API → database before
    queues and agents.
4.  Direct AI before orchestration: provider APIs, structured output and
    tool calls before agent frameworks.
5.  Data before RAG tuning: ingestion, metadata and permissions before
    retrieval sophistication.
6.  Evaluation before production claims: define success/failure measures
    before tuning.
7.  Security is continuous: teach controls at the point of risk and
    revisit them systematically.
8.  Model understanding before model use: transformer/foundation-model
    fundamentals precede LLM API engineering, model selection and
    fine-tuning.
9.  Data before retrieval, retrieval before agents: a working data
    pipeline precedes RAG; retrieval evaluation precedes agent
    orchestration and production claims.
10. Measured serving before scale claims: inference optimization and
    serving come before gateways, routing and production AI operations.
11. Feedback closes the loop: user-feedback and continuous-improvement
    design follows evaluation, observability and governance.

## 2. High-level dependency graph

```mermaid
flowchart TD
 A[Computer literacy, terminal, Git] --> B[Programming logic and math]
 B --> C[Python]
 B --> D[HTML and CSS]
 C --> E[Data structures and algorithms]
 C --> DISC[Product discovery and domain]
 D --> F[JavaScript and TypeScript]
 F --> G[React and Next.js]
 A --> H[Internet and networking]
 H --> I[HTTP and API concepts]
 C --> I
 I --> J[FastAPI and Pydantic]
 DISC --> J
 J --> K[SQL and relational modeling]
 K --> L[PostgreSQL and SQLAlchemy]
 L --> M[Transactions and database internals]
 J --> N[Testing, auth and API security]
 G --> O[Frontend integration and E2E]
 L --> P[Async, Redis and messaging]
 P --> Q[Distributed systems]
 J --> R[Docker and deployment]
 R --> S[Cloud, CI/CD and infrastructure]
 K --> DE[Data engineering and pipelines]
 C --> TR[Transformer and foundation models]
 TR --> T[Direct LLM APIs]
 T --> EV[Early LLM evaluation]
 T --> U[Structured outputs and tool calling]
 T --> CTX[Context and harness engineering]
 DE --> W[Embeddings and RAG]
 T --> W
 W --> REV[Retrieval and answer evaluation]
 U --> X[Agents, MCP and workflow orchestration]
 CTX --> X
 W --> X
 EV --> X
 REV --> X
 TR --> MS[Model selection and benchmarking]
 MS --> FT[Fine-tuning and PEFT]
 TR --> MM[Multimodal engineering]
 FT --> SERVE[Inference optimization and serving]
 MM --> SERVE
 SERVE --> GW[AI gateways and routing]
 X --> Y[Production AI: evaluation, observability, governance and MLOps]
 GW --> Y
 EV --> Y
 S --> Y
 Y --> FB[User feedback and continuous improvement]
 M --> Z[Advanced system design]
 Q --> Z
 Y --> Z
```

## 3. Critical dependency table

  -----------------------------------------------------------------------
  Concept                 Prerequisite            Next step
  ----------------------- ----------------------- -----------------------
  React                   HTML, CSS, JavaScript,  Components, state,
                          TypeScript              routing, Next.js

  Next.js server/client   HTTP, JS, React         Server/client
  model                   rendering               components, caching,
                                                  deployment

  FastAPI                 Python, functions,      Routing, Pydantic, DI,
                          types, HTTP, JSON       middleware

  SQLAlchemy              SQL, tables, keys,      ORM, sessions,
                          joins, transactions     relationships, async

  PostgreSQL tuning       SQL, schema, indexes    EXPLAIN, planner, MVCC,
                                                  locks, vacuum

  Authentication          HTTP, cookies, password JWT, refresh,
                          hashing, sessions       OAuth2/OIDC

  Authorization           Identity and resource   RBAC, ABAC, tenant
                          ownership               isolation, RLS

  Async Python            Functions, exceptions,  Event loop,
                          HTTP/DB basics          cancellation,
                                                  AsyncSession, HTTPX

  Redis/cache             Database correctness    TTL, invalidation,
                          and access patterns     coordination

  Queues                  Background work and     Celery, RabbitMQ/Kafka,
                          idempotency             retries, DLQ

  WebSockets/SSE          HTTP and frontend async Reconnect, presence,
                                                  delivery semantics

  Docker                  Processes, files,       Images, containers,
                          ports, environment      Compose
                          variables               

  Kubernetes              Containers, networking, Pods, services,
                          health checks           ingress, rollout

  Terraform               Cloud resources and     State, modules, plans,
                          environments            policy

  LLM APIs                HTTP, JSON,             Prompting, structured
                          Python/TypeScript,      output, streaming
                          errors                  

  Transformer and         Linear algebra and      Tokenization, attention,
  foundation models       probability basics,     pretraining, context
                          Python                  windows, fine-tuning

  Model selection         ML fundamentals,        Benchmark design,
                          task metrics            contamination checks,
                                                  baseline comparison

  Fine-tuning and PEFT    Model evaluation,       Adapters/LoRA, data
                          dataset quality         curation, regression
                                                  testing

  Context engineering     LLM APIs, prompting,    Harness design, tool
                          token limits            state, compaction,
                                                  retrieval-in-loop

  Retrieval evaluation    RAG, labeled queries,   Recall/faithfulness
                          metrics                 metrics, failure
                                                  diagnosis

  Multimodal              Transformers,           Vision/audio inputs,
                          embeddings, APIs        cross-modal grounding,
                                                  evaluation

  Inference optimization  Serving basics,         Batching, quantization,
                          measured latency        caching, throughput
                                                  and cost

  AI gateways/routing     Serving, cost/latency   Provider adapters,
                          telemetry               fallback, quotas,
                                                  migration

  User feedback           Evaluation,             Signal collection,
                          observability           triage, dataset
                                                  updates, reassessment

  Tool calling            Function schemas,       Safe execution,
                          validation, auth        workflow state,
                                                  approval

  RAG                     Data modeling,          Chunking, retrieval,
                          ingestion, search,      reranking, citations
                          embeddings              

  Agents                  LLM APIs, tools, state  Planning, memory,
                          machines, evaluation    bounded workflows

  ML evaluation           Basic statistics and    Metrics, leakage,
                          datasets                overfitting, tuning

  Production AI           Reliability,            Routing, guardrails,
                          observability,          monitoring, governance
                          evaluation, security    
  -----------------------------------------------------------------------

## 4. Learning chains

**Frontend:** computer/browser basics → semantic HTML → CSS
layout/responsive → JavaScript → TypeScript → DOM/fetch/async → React →
forms/data fetching/cache → Next.js → accessibility, performance,
Playwright and deployment.

**Backend:** Python → functions/modules/exceptions/types → HTTP/JSON →
SQL → relational modeling → PostgreSQL → FastAPI/Pydantic →
SQLAlchemy/Alembic → API contracts/errors → auth/authz → testing → async
→ cache/queues → observability/deployment.

**Database:** ERD → keys/constraints/normalization → joins/transactions
→ indexes → query plans → isolation/MVCC → locks/deadlocks → WAL/vacuum
→ backups/PITR → pooling → replicas/partitioning/sharding. Do not teach
sharding before schema/query design, measurement and simpler scaling
options.

**Distributed systems:** single process → modular monolith → service
calls/timeouts → background jobs → idempotent consumers → Redis →
brokers/delivery semantics → outbox/inbox → retries/DLQ →
consistency/sagas → multi-instance deployment → service boundaries.
Microservices are not the default.

**AI:** HTTP client/JSON → linear algebra/probability intuition →
transformer and foundation-model fundamentals → direct provider API →
prompts/context → structured output → streaming → early evaluation set →
tools → context/harness engineering → embeddings →
ingestion/chunking → vector retrieval → hybrid/reranking →
retrieval evaluation → citations/access control → workflow/agent
state → MCP → human approval → model selection/benchmarking →
fine-tuning/PEFT → multimodal → inference optimization/serving →
gateways/routing → monitoring/cost/safety/governance → user feedback
and continuous improvement. Fine-tuning is taught only after prompting,
RAG and evaluation, and is chosen on measured evidence.

**Data engineering:** sources/formats/ownership → data contracts → batch
ingestion → transformation → validation → deduplication/idempotency →
schema evolution → metadata/lineage → orchestration/checkpoints →
streaming → quality/freshness → RAG indexing/re-indexing.

**ML:** problem definition → features/labels → baseline → dataset split
→ training/inference → classification/regression → metrics →
leakage/overfitting → error analysis → reproducibility → embeddings →
fine-tuning concepts → inference serving.

## 5. Just-in-time introduction map

  -----------------------------------------------------------------------
  Build milestone                     Introduce
  ----------------------------------- -----------------------------------
  First Python scripts                Variables, control flow, functions,
                                      errors, debugging, Git

  First web page                      Semantics, CSS box model,
                                      responsive layout, accessibility

  First browser/server request        HTTP, JSON, CORS, status codes

  First CRUD endpoint                 Pydantic validation, SQL,
                                      constraints, API errors

  First login                         Hashing, sessions/cookies, auth vs
                                      authorization, CSRF/XSS

  First tenant feature                Tenant identity, server-side
                                      authorization, RLS concepts,
                                      isolation tests

  First order/booking                 Transactions, constraints,
                                      idempotency, concurrency

  First slow endpoint                 Profiling, query plan, indexes;
                                      cache only after measurement

  First background job                Queue, retries, idempotency, DLQ,
                                      observability

  First realtime feature              WebSocket/SSE, reconnect, presence,
                                      delivery semantics

  First deployment                    Docker, env config, secrets, HTTPS,
                                      health checks, CI

  First AI call                       Tokens, context, provider errors,
                                      structured output, cost/latency

  First AI evaluation set             Golden cases, early LLM
                                      evaluation, regression baseline

  First model comparison              Transformer fundamentals, model
                                      selection, benchmark and
                                      contamination checks

  First fine-tuning decision          PEFT/LoRA, dataset curation,
                                      regression evaluation

  First context harness               Prompt assembly, tool state,
                                      compaction, retrieval-in-loop

  First RAG feature                   Ingestion, chunking, embeddings,
                                      retrieval, citations, permissions

  First retrieval evaluation          Labeled queries, recall and
                                      faithfulness metrics, failure
                                      analysis

  First multimodal feature            Vision/audio inputs, cross-modal
                                      grounding, evaluation

  First served model                  Batching, quantization, latency/
                                      throughput/cost measurement

  First AI gateway                    Provider adapters, routing,
                                      fallback, quotas, migration

  First agent tool                    Schema, least privilege,
                                      validation, limits, human approval

  First production AI release         Golden set, regression evaluation,
                                      traces, fallback, monitoring

  First user-feedback loop            Signal triage, dataset updates,
                                      re-evaluation, rollout decisions
  -----------------------------------------------------------------------

## 6. Recurring concepts

-   Testing grows from unit tests to integration, concurrency, contract,
    E2E, load and failure tests.
-   Security grows from validation to auth, authorization, tenant
    isolation, supply chain, AI tool risks and incident response.
-   Observability grows from useful logs to metrics/traces, SLOs and AI
    quality/cost telemetry.
-   Data correctness grows from constraints to transaction invariants,
    migration discipline, lineage and permission-aware retrieval.
-   Architecture grows from functions/modules to layered design, modular
    monoliths and justified distributed workflows.

## 7. Readiness gates

-   Before frameworks: build/debug small programs independently.
-   Before ORM: write joins, constraints and transactions in SQL.
-   Before distributed systems: explain modular boundaries and identify
    a measured need.
-   Before agents: validate tools, handle failures and evaluate outputs.
-   Before production RAG: prove permissions, deletion, citations,
    freshness and retrieval quality.
-   Before agents: validate tools, handle failures, evaluate outputs and
    design the context harness.
-   Before fine-tuning: establish prompt/RAG baselines, evaluate them and
    show the measured gap fine-tuning must close.
-   Before gateways/routing: measure serving latency, throughput and cost.
-   Before scaling: observe and load-test the current architecture.

## 7. Additional mandatory dependency chains

These chains extend the existing graph; they do not replace or reorder any existing prerequisite.

### Product discovery → requirements → domain → delivery
Problem framing and stakeholder evidence → workflow observation → domain vocabulary → functional/non-functional requirements → acceptance criteria → prioritization/MVP → domain model and invariants → data model/API contract → implementation → traceability and outcome review.

### Accounting and financial correctness
Arithmetic/decimal precision/currency → accounting equation and chart of accounts → debit/credit semantics → journal and ledger → balanced posting invariant → transactional posting/idempotency → reconciliation and reversals → concurrency/property tests. Never use binary floating-point for authoritative money calculations.

### Browser, rendering and network
Computer/browser process model → URL/DNS → TCP/TLS → HTTP request/response/caching → HTML parsing and DOM → CSS parsing and CSSOM → style calculation → layout → paint → compositing → JavaScript event loop/render scheduling → hydration and application rendering → performance/network waterfall diagnosis.

### Accessibility and localization
Semantic HTML and document structure → keyboard/focus/name/role/value → forms and validation/error announcement → screen-reader and contrast testing → accessible component patterns → localization-ready content → locale formats/pluralization/Unicode → language routing and RTL layout → localized end-to-end tests.

### Data governance and privacy engineering
Data inventory and purpose → ownership/stewardship → classification/sensitivity → data contract and quality rules → access control/minimization → retention schedule → deletion/export/correction workflows → lineage/provenance → audit and verification. Privacy requirements must shape schema, logs, analytics, backups and derived indexes—not just the privacy policy.

### API contracts and consumer-driven testing
HTTP/JSON/schema fundamentals → OpenAPI-first contract → validation/error semantics → compatibility and versioning policy → provider contract tests → consumer expectations → provider verification in CI → backward-compatible evolution/deprecation. Contract tests complement, not replace, integration and end-to-end tests.

### Progressive delivery and software supply chain
Git and dependency management → lockfiles and dependency hygiene → CI build provenance → secret/dependency scanning → SBOM → artifact/image scanning → signing and verification → deployment policy → feature flags → percentage/canary rollout → telemetry-based promotion/rollback → kill switch and audit.

### Chaos and reliability
Failure modes and dependency graph → timeouts/retries/idempotency → health checks and graceful degradation → SLO/error budget → controlled fault hypothesis → blast-radius limits and abort conditions → fault injection → recovery measurement → remediation and repeatable game day. Do not perform uncontrolled experiments against production.

### FinOps
Cloud resource and usage fundamentals → tagging/ownership → budgets and alerts → allocation by service/tenant/workload → unit economics (cost/request, cost/order, cost/AI task) → forecast/capacity → optimize and verify quality/latency trade-offs.

### Data engineering, labeling and dataset quality
Source ownership → data contracts → ingestion → validation/normalization/deduplication → lineage/provenance → labeling instructions → annotation review/inter-annotator agreement → dataset versioning/splits → quality and bias checks → reproducible training/evaluation dataset.

### ML, MLOps and model serving
Problem framing → labels/features → baseline and split → evaluation metrics/error analysis → reproducible experiment → artifact/model registry → deployment/serving → latency/throughput/memory optimization → monitoring/drift → rollback/retraining governance.

### MCP and AI operations
HTTP/JSON, schemas, auth and tool safety → direct model tool calling → MCP host/client/server roles → tools/resources/prompts and transport → authorization and trust boundaries → approval/limits/audit → traces across model/retrieval/MCP tool calls → evaluation and red-team exercises.

### AI governance, provenance and human oversight
Intended use and stakeholders → risk classification and misuse cases → data/model/prompt/source provenance → evaluation and red-team plan → human review thresholds and escalation → release approval → production monitoring/incident response → rollback and periodic reassessment.

### Transformer and model knowledge
Probability/linear-algebra intuition → tokens and embeddings → attention → pretraining vs fine-tuning → context window and positions → model families and capabilities/limits → benchmark design and contamination → model-selection decisions.

### Context and harness engineering
Prompt templates → conversation and tool state → context budgets and truncation/compaction → retrieval-in-loop → deterministic harness/control flow → failure recovery → evaluation of the harness itself.

### Fine-tuning and adaptation
Prompt/RAG baselines → dataset curation and licensing → parameter-efficient methods (LoRA/adapters) → training/eval splits → regression and safety evaluation → deployment, versioning and rollback. Full fine-tuning is introduced only after PEFT and only with a measured justification.

### Multimodal engineering
Unimodal transformers → image/audio input pipelines → cross-modal embeddings → grounding and citations → modality-specific failure modes → evaluation and cost.

### Model serving, inference and routing
Serving basics (API, batching, concurrency) → measured latency/throughput/memory → quantization/caching → cost per request → gateway/provider adapters → fallback and routing policy → migration and observability.

### User feedback and continuous improvement
Evaluation metrics → feedback capture (explicit/implicit) → triage and labeling → dataset and prompt/model updates → offline then online validation → rollout, monitoring and reassessment.

## 8. Mandatory topic gates and downstream use

| Topic group | Must be understood before |
|---|---|
| Discovery and requirements | Project scope, acceptance tests and capstone implementation |
| Domain modeling/business rules | Financial ledger, booking, ERP and order workflows |
| Accounting fundamentals | Banking Ledger Simulator and any money-moving workflow |
| Browser/network internals | Frontend performance and production troubleshooting |
| Accessibility/i18n | Reusable UI components and product release |
| Governance/privacy | Realistic data ingestion, analytics, RAG indexing and retention design |
| API contracts/consumer testing | Independent frontend/service integration and version evolution |
| Feature flags/supply chain | Progressive production release |
| Chaos engineering | Reliability game days and production resilience claims |
| FinOps | Cloud/AI capacity and optimization decisions |
| Data labeling/quality | Valid ML evaluation and model claims |
| Transformer/foundation models | LLM APIs, model selection, fine-tuning and multimodal claims |
| Early LLM evaluation | Any LLM feature before refinement; agent and production gates |
| Context/harness engineering | Agent orchestration and production LLM reliability |
| Model selection/benchmarking | Model choice, cost decisions and fine-tuning need |
| Fine-tuning/PEFT | Any adaptation claim; production model changes |
| Multimodal engineering | Any non-text product feature |
| Inference optimization/serving | Production serving and latency/throughput/cost claims |
| AI gateways/routing | Multi-provider production architecture |
| User feedback loops | Continuous-improvement and retraining claims |
| MLOps/model serving | Production model deployment |
| MCP | AI tool interoperability and governed tool execution |
| AI provenance/observability/red teaming | Production AI release and incident investigation |
