# Full-Stack AI Engineer --- Technology Stack Strategy

## 1. Strategy

Teach one coherent primary stack deeply. Alternatives are comparison
topics, not parallel mandatory tracks. The learner should understand the
underlying concepts well enough to change tools later. Pin exact
versions when authoring each release; do not freeze unverified "latest"
versions into long-lived lessons.

## 2. Primary stack

  -----------------------------------------------------------------------
  Layer                   Primary choice          Role
  ----------------------- ----------------------- -----------------------
  Backend language        Python                  APIs, data pipelines,
                                                  AI integration

  Frontend language       TypeScript              Safer
                                                  browser/application
                                                  code

  Markup/style            HTML, CSS, Tailwind CSS Semantic responsive UI

  Frontend                React + Next.js         Product UI

  UI primitives           shadcn/ui + Radix UI    Accessible components

  Data fetching/tables    TanStack Query/Table    Server state and tables

  Forms/validation        React Hook Form + Zod   Form state and schemas

  Motion/charts/icons     Motion, Recharts,       UI interaction and
                          Lucide                  visualization

  API                     FastAPI + Pydantic      Typed HTTP APIs

  ORM/migrations          SQLAlchemy + Alembic    Persistence and schema
                                                  evolution

  HTTP client             HTTPX                   Service integrations

  Main database           PostgreSQL              Transactional source of
                                                  truth

  Vector search           pgvector                Embedding similarity

  Cache/ephemeral state   Redis                   Cache, rate limits,
                                                  presence

  Search                  PostgreSQL FTS first;   Full-text/advanced
                          Elasticsearch when      search
                          justified               

  Object storage          S3-compatible storage   Uploads and large
                                                  objects

  Background jobs         Celery initially        Async task execution

  Messaging               RabbitMQ and Kafka      Broker workflows and
                          concepts                event streaming

  Testing                 pytest, Testcontainers, Unit to
                          Hypothesis,             E2E/property/API tests
                          Schemathesis,           
                          Playwright              

  Load testing            Locust or k6            Performance validation

  Containers              Docker + Compose        Reproducible
                                                  environments

  Reverse proxy           Nginx                   Routing and TLS
                                                  concepts

  CI/CD                   GitHub Actions          Automated
                                                  checks/deployments

  Cloud                   AWS as one deeply       Cloud fundamentals
                          taught provider         

  IaC/orchestration       Terraform, then         Reproducible
                          Kubernetes              infrastructure

  Secrets                 Cloud KMS/secrets       Secret lifecycle
                          manager; Vault concepts 

  Observability           OpenTelemetry           Logs, metrics, traces

  AI providers            OpenAI, Anthropic,      Direct model
                          Google APIs             integration

  AI workflows            Direct code first;      Stateful orchestration
                          LangGraph or Pydantic   
                          AI later                

  RAG/evaluation          pgvector, Ragas and/or  Retrieval and answer
                          DeepEval, custom golden quality
                          tests                   

  Model fundamentals      Tokenizer/attention      Model behavior and
                          inspection, provider     limits before use
                          model documentation      

  Model selection         Reproducible benchmark   Evidence-based model
                          harness on a golden set  choice

  Fine-tuning/PEFT        PyTorch ecosystem and    Adaptation only with a
                          PEFT/LoRA concepts       measured gap

  Multimodal              Provider vision/audio    Cross-modal features
                          APIs plus preprocessing  

  Serving                 FastAPI, batching,       Latency/throughput/
                          ONNX/vLLM concepts       cost measurement
                          where available          

  AI gateway/routing      Application-level        Provider fallback and
                          provider adapters        cost/quota control

  ML experiments          MLflow concepts         Experiment and artifact
                                                  tracking

  Environment             VS Code, Git, Dev       Consistent development
                          Containers              
  -----------------------------------------------------------------------

## 3. Selection and teaching order

### Frontend

HTML/CSS → JavaScript → TypeScript → React → Next.js → accessible
component primitives → TanStack Query/Table, React Hook Form/Zod →
Playwright. Build accessible UI behavior before relying on a component
library. Avoid teaching several frontend frameworks equally.

### Backend

Python/testing → HTTP and SQL → FastAPI/Pydantic → SQLAlchemy/Alembic →
API contracts/auth/idempotency/logging → async and background work.
Never hide SQL behind the ORM.

### Data

PostgreSQL is the primary deep database. Teach relational design and SQL
before MongoDB. Teach PostgreSQL full-text search before Elasticsearch.
Teach pgvector before a dedicated vector database. Use Redis for a
demonstrated cache/realtime/coordination need, not as the default source
of truth. MongoDB fundamentals should cover document modeling, indexes,
aggregation and fit.

### AI

Start with transformer/foundation-model fundamentals (tokenization,
attention, context windows, pretraining vs adaptation) so model
behavior is understood before it is used. Then use direct provider APIs
to understand messages, tokens, tools, streaming, errors and cost, and
establish an early evaluation set immediately. Compare providers behind
an interface only after direct integration works.

Teach parsing, chunking, metadata, embeddings, retrieval, reranking,
citations, retrieval evaluation and answer evaluation before adopting a
RAG framework. Add context/harness engineering before stateful
orchestration, then LangGraph/Pydantic AI when their abstractions help.
Use LlamaIndex selectively for ingestion/retrieval integrations.

Teach model selection and benchmarking before any fine-tuning claim.
Introduce PEFT/LoRA as an evidence-driven adaptation option after
prompting, RAG and evaluation baselines; full fine-tuning is a
comparison topic, not a default. Cover multimodal inputs after
text-only evaluation is solid. Measure serving latency/throughput/cost
before adding gateways, routing or production AI operations. Close the
loop with explicit user-feedback capture and dataset/model update
policy. Agents are a complexity/risk choice, not a default.

### Infrastructure

Docker/Compose before Kubernetes; one cloud provider deeply before
multi-cloud; Terraform before complex manual infrastructure; modular
monolith before microservices; Nginx/HTTPS basics before managed ingress
complexity. Teach Vault/KMS and cloud-native secret managers; never
store secrets in source or images.

## 4. Alternatives to recognize

  -----------------------------------------------------------------------
  Area                    Primary                 Alternatives to compare
  ----------------------- ----------------------- -----------------------
  Frontend                React/Next.js           Vue, Svelte, Remix
                                                  concepts

  Backend                 FastAPI                 Django, Flask, NestJS

  ORM                     SQLAlchemy              Django ORM, Prisma
                                                  concepts

  Relational DB           PostgreSQL              MySQL

  Document DB             MongoDB fundamentals    DynamoDB concepts

  Cache                   Redis                   Memcached

  Search                  PostgreSQL FTS /        OpenSearch
                          Elasticsearch           

  Queue                   Celery + RabbitMQ       RQ, Dramatiq
                          concepts                

  Streaming               Kafka concepts          Redpanda, managed
                                                  streams

  Vector                  pgvector                Qdrant, Weaviate,
                                                  Pinecone

  AI orchestration        Direct code, then       LlamaIndex, Haystack
                          LangGraph/Pydantic AI   

  Cloud                   AWS                     Azure/GCP concepts

  IaC                     Terraform               OpenTofu, Pulumi
                                                  concepts
  -----------------------------------------------------------------------

## 5. Version and documentation policy

-   Each course release lists tested versions for Python, Node,
    PostgreSQL, frontend/backend libraries, Docker and AI SDKs.
-   Use lockfiles and reproducible dependency installation.
-   Prefer official documentation for setup and API behavior.
-   Label fast-changing provider/API lessons with a "last verified"
    date.
-   Separate stable concepts from version-specific commands.
-   Update the stack matrix and affected lessons when breaking changes
    occur.
-   Verify features and versions during course authoring; never invent
    version numbers.

## 6. Repository and environment conventions

``` text
full-stack-ai-engineer/
├── README.md
├── MASTER-CURRICULUM.md
├── PROJECT-MAP.md
├── CONCEPT-DEPENDENCY-MAP.md
├── TECH-STACK-STRATEGY.md
├── ASSESSMENT-STRATEGY.md
├── agent-spec/            # generation and validation specifications
├── book/                 # module and day lessons
├── projects/              # project milestones
├── labs/
├── assessments/
├── reference/             # registry, decisions, audit and traceability
├── tools/                 # dependency-free curriculum validator
└── .github/workflows/
```

Daily lesson folder:

``` text
day-001/
├── README.md
├── starter/
├── solution/
├── tests/
└── resources.md
```

Use Git from week one; Python virtual environments and lockfiles; Node
lockfiles; `.env.example` placeholders only; Docker Compose when local
services are needed; Dev Containers as a reproducibility aid, not a
prerequisite. Use synthetic/public datasets with clear licenses and
privacy boundaries.

## 7. Technology decision record

For each major choice, record the problem, selection criteria, chosen
tool, alternatives, operational/learning costs, migration/exit
considerations, and date/versions verified. Every technology must earn
its place.

## 8. Mandatory engineering disciplines: tool choices and boundaries

These choices extend the primary stack. They are learning tools, not a requirement to adopt every vendor product in production.

| Discipline | Primary approach / tools | Required engineering understanding |
|---|---|---|
| Product discovery and requirements | Markdown briefs, workflow diagrams, story maps, issue tracker | Discovery evidence, requirements traceability, acceptance criteria, prioritization and outcome metrics; no tool substitutes for user research. |
| Domain modeling | Domain glossary, UML/state diagrams, ADRs; Python/TypeScript domain layer | Entities, value objects, aggregates, invariants, domain events, bounded contexts and business-rule tests. |
| Accounting | Decimal arithmetic in Python, PostgreSQL NUMERIC/DECIMAL | Currency/precision, chart of accounts, debit/credit, journal/ledger, reconciliation and immutable posting. |
| Accessibility | Semantic HTML, browser accessibility tree, Playwright plus manual keyboard/screen-reader checks | Automated scans are useful but cannot prove inclusive usability. |
| Internationalization | ICU message patterns or equivalent, translation catalogs, Intl APIs | Locale formatting, plural rules, Unicode, RTL, translation workflow and locale-aware tests. |
| Browser/network internals | Browser DevTools Performance/Network panels; HTTP tooling | Rendering pipeline, event loop, DNS/TCP/TLS/HTTP, caching, connection behavior and performance diagnosis. |
| Data governance | PostgreSQL metadata/catalogs, data contracts, lineage metadata and documented ownership | Ownership, stewardship, classification, quality, retention, lineage, provenance and deletion controls. |
| Privacy engineering | Threat modeling, data inventory, access controls, retention jobs, audit logs | Minimize data, limit purpose/access, protect logs, propagate deletion to derived systems and verify outcomes. |
| API contracts | OpenAPI, JSON Schema, Pydantic | Contract-first design, compatibility, error semantics, versioning and deprecation. |
| Consumer-driven testing | Pact-style consumer/provider contract testing; Schemathesis for schema-driven API exploration | Consumer expectations, provider verification, compatibility in CI; keep integration/E2E tests too. |
| Feature flags | Small application-level flag abstraction; managed flag platform only if justified | Targeting, percentage rollout, kill switch, audit, stale-flag cleanup and secure server-side evaluation. |
| Supply-chain security | Lockfiles, Dependabot/Renovate concepts, secret/dependency scanners, Syft/CycloneDX SBOM, artifact signing/verification, image scanning | Dependency provenance, SBOM, build integrity, artifact trust and vulnerability response. |
| Chaos engineering | Controlled fault injection, Toxiproxy/chaos tooling in isolated environments | Hypothesis, blast radius, abort conditions, graceful degradation, recovery and remediation. |
| FinOps | Cloud billing exports/cost explorer, tags, budgets, usage metrics and dashboards | Cost allocation, unit economics, forecasting, optimization and quality/performance trade-offs. |
| Data engineering | Python, SQL, PostgreSQL, object storage, Celery; contracts and lineage metadata | Batch/stream processing, idempotency, schema evolution, quality, provenance and replay. |
| Labeling/dataset quality | Versioned datasets and annotation guidelines; review/QA scripts | Label definitions, sampling, bias, inter-annotator agreement, leakage and versioned splits. |
| ML/MLOps | scikit-learn, MLflow concepts, model artifact registry and FastAPI serving | Reproducible experiments, evaluation, registry, deployment, drift, rollback and lifecycle governance. |
| Transformer/foundation models | Tokenizer inspection, attention/context-window exercises, official model documentation | Architecture intuition, tokenization, context limits, pretraining vs adaptation and model limitations. |
| Model selection/benchmarking | Golden-set harness, contamination checks, baseline comparison | Benchmark design, fair comparison, contamination, cost/quality trade-offs and documented selection. |
| Fine-tuning/PEFT | PyTorch ecosystem and PEFT/LoRA concepts; dataset curation and regression tests | When adaptation is justified, parameter-efficient methods, overfitting/leakage and rollback. |
| Multimodal | Provider vision/audio APIs, preprocessing and evaluation fixtures | Cross-modal grounding, modality failure modes, evaluation and cost. |
| Serving/inference | FastAPI, batching, quantization/ONNX/vLLM concepts where verified | Latency, throughput, memory, batching, quantization trade-offs and fallbacks. |
| AI gateways/routing | Application-level provider adapters, quotas, fallback logic | Routing policy, provider failure, cost/quality trade-offs and migration. |
| User feedback | Feedback capture, triage queue, labeled feedback sets, evaluation dashboards | Signal quality, bias, privacy, dataset updates, offline/online validation and reassessment. |
| Model serving/inference | FastAPI, CPU/GPU profiling, batching and quantization where supported | Throughput, latency, memory, concurrency, batching, quantization trade-offs and safe fallbacks. |
| MCP | Official MCP SDKs for Python/TypeScript, schema validation and explicit auth boundary | Host/client/server, tools/resources/prompts, transport, capability negotiation, authorization, consent and audit. |
| AI observability | OpenTelemetry traces and structured events; evaluation dashboards | Correlate model, prompt, retrieval, MCP/tool calls, tokens, latency, cost, failures and quality without leaking sensitive content. |
| AI governance/red teaming | Risk register, model/system cards, misuse cases, evaluation harness and human approval queue | Intended use, impact, risk owners, red-team cases, escalation, incident response and reassessment. |
| AI provenance | Versioned model/prompt/config, document IDs/versions, source permissions and trace IDs | Reconstruct which model, prompt, data and tools produced an output and whether the user was authorized. |

## 9. Selection rules for the added tools

- Prefer standards and portable artifacts (OpenAPI, JSON Schema, SBOM formats, OpenTelemetry) over vendor lock-in.
- Use a minimal home-grown feature-flag implementation for learning; do not build a distributed flag platform before the need is demonstrated.
- Run chaos experiments in local, test or explicitly authorized staging environments with measurable abort conditions.
- Treat MCP tool descriptions and model-generated tool arguments as untrusted input; validate, authorize and bound every operation server-side.
- Keep personal data and secrets out of traces, prompts, fixtures and datasets unless explicitly required and protected.
- Do not claim an accessibility audit is complete based only on automated tooling.
- Do not claim MLOps competence from a notebook alone: include versioned data, reproducible runs, deployment, monitoring and rollback.
