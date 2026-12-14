# Full-Stack AI Engineer --- Project Map

## Project strategy

Do not depend on one giant project. Every project introduces a different
business domain and engineering challenge. Build each in three passes:
**learning version** (small), **engineering version**
(validation/tests/security), and **production version**
(deployment/observability/performance/recovery).

Projects 11 and 12 are delivered inside the 30-Day Mandatory Extension,
which is required for completion of the full 330-day curriculum.

  --------------------------------------------------------------------------
                     \# Project          Main learning      Modules
                                         focus              
  --------------------- ---------------- ------------------ ----------------
                      1 Personal Finance Programming and    1--4
                        Manager          data structures    

                      2 E-commerce       Full-stack product 6--13
                        Platform         and relational     
                                         data               

                      3 Booking          Transactions and   9--14
                        Management       concurrency        
                        System                              

                      4 ERP /            Business           10--15, 19
                        Multi-tenant     workflows,         
                        SaaS             architecture,      
                                         authorization      

                      5 Banking Ledger   Accounting         9--14, 19
                        Simulator        correctness and    
                                         database internals 

                      6 Realtime         Async, messaging   7--8, 14--15
                        Collaboration    and realtime       
                        Platform                            

                      7 Document         Data ingestion and 14--18
                        Intelligence /   retrieval          
                        RAG                                 

                      8 Multi-Agent      LLM tools and      16--18
                        Research         bounded workflows  
                        Assistant                           

                      9 AI Customer      Integrated AI      8--18, 19
                        Support SaaS     product            
                                         engineering        

                     10 Production AI    Enterprise         13--20
                        Platform         operations and     
                                         system design      

                     11 Data Pipeline    Data engineering   Mandatory
                        and Knowledge    for AI             Extension B
                        Ingestion Lab                       

                     12 ML Experiment    Machine-learning   Mandatory
                        and Inference    foundations        Extension C
                        Service                             
  --------------------------------------------------------------------------

## 1. Personal Finance Manager

**Problem:** Record income/expenses, categorize transactions and
summarize spending.\
**Build:** command-line entry/listing; categories/date filters/monthly
totals; file persistence/import-export; validation and tests.\
**Evidence:** correct calculations for empty/invalid/edge-case data,
unit tests, README and explanation of data structures.\
**Keep scope:** no web framework at first; the purpose is programming
fluency.

## 2. E-commerce Platform

**Problem:** Merchant publishes products, manages carts, accepts orders
and tracks inventory.\
**Build:** responsive catalogue; ERD for
users/products/categories/carts/orders/order-items/inventory; FastAPI
CRUD; PostgreSQL constraints; cart/checkout; payment sandbox; webhook
verification; idempotent order creation; audit logs; deployment.\
**Evidence:** E2E browse-to-order tests; concurrent inventory tests;
product price snapshots on order; payment webhook idempotency; threat
model and deployment notes.

## 3. Booking Management System

**Problem:** Reserve limited-capacity slots without double booking.\
**Build:** resources/availability/bookings; transaction-safe booking;
concurrency harness; cancellation/expiry; notifications; SSE/WebSocket
updates; load tests.\
**Evidence:** concurrent attempts cannot overbook; duplicate requests do
not duplicate bookings; learner explains isolation/locking choices.

## 4. ERP / Multi-tenant SaaS

**Problem:** Multiple organizations manage customers, staff, inventory
or operations in one hosted product.\
**Build:** stakeholder brief and workflow map; domain model;
tenant-aware schema; RBAC/ABAC; isolation tests; audit trail;
subscription simulation; feature flags; support/admin tooling.\
**Evidence:** tests prove tenant A cannot access tenant B; server-side
authorization; ADRs explain boundaries.

## 5. Banking Ledger Simulator

**Problem:** Simulate money movement while preserving accounting
correctness. Educational simulation only.\
**Build:** debit/credit rules; accounts and journal entries; balanced
transfer transaction; idempotency; concurrent transfers; reconciliation
and immutable audit.\
**Evidence:** every journal transaction balances; no valid transfer
creates/destroys money; duplicate requests do not duplicate transfers.
Never connect to real funds or banking rails.

## 6. Realtime Collaboration Platform

**Problem:** Users collaborate in shared rooms and receive timely
updates.\
**Build:** room/message model; WebSockets; presence/reconnect;
background notifications; Redis or broker fan-out; load/failure tests.\
**Evidence:** reconnect and delivery semantics documented; duplicate
messages handled safely; learner explains transport guarantees.

## 7. Document Intelligence / RAG

**Problem:** Organization needs permission-aware answers grounded in
documents.\
**Build:** upload/storage; parsing/OCR; chunking and metadata;
embeddings/pgvector; citations; hybrid search/reranking;
permissions/deletion; evaluation set.\
**Evidence:** citations link to source passages; unauthorized content is
not retrieved; updates/deletion propagate; retrieval and answer failure
report.

## 8. Multi-Agent Research Assistant

**Problem:** Research task requires bounded subtasks, tools and
verification.\
**Build:** direct LLM structured response; safe tools with schemas;
explicit workflow/state; evidence verification; human approval;
quality/latency/cost evaluation.\
**Evidence:** tool inputs validated, least-privilege tools, execution
limits, failed calls and unsupported claims surfaced. Multiple agents
are used only if they outperform a simpler workflow.

## 9. AI Customer Support SaaS

**Problem:** Businesses need a knowledge-grounded assistant with safe
human escalation.\
**Build:** tenant-aware dashboard; permission-aware RAG; streaming;
citations; escalation queue; evaluation dashboard; quotas/cost limits;
provider fallback; deployment.\
**Evidence:** tenant isolation, low-confidence escalation, measured
quality/cost/latency, documented PII and retention policy.

## 10. Production AI Platform

**Problem:** Product teams need shared reliable model access and AI
workflows.\
**Build:** model gateway/provider adapters; quotas and usage accounting;
queue-based jobs; container deployment; Terraform/Kubernetes;
OpenTelemetry; SLOs; load/failure/recovery drills.\
**Evidence:** provider outage behavior tested; tenant cost attribution;
SLOs/alerts documented; recovery procedure exercised.

## 11. Data Pipeline and Knowledge Ingestion Lab

**Problem:** Inconsistent files and records must become trustworthy
searchable data.\
**Build:** source data contracts; batch ingestion from fixtures/API;
normalize/validate/deduplicate; incremental checkpoints; idempotent
replay; schema evolution; lineage/freshness/quality metrics; feed RAG
index.\
**Evidence:** invalid rows quarantined with reasons; reruns do not
duplicate; schema changes handled intentionally; reproducible quality
report.

## 12. ML Experiment and Inference Service

**Problem:** Select/train a simple model, measure quality and expose it
safely.\
**Build:** define task; dataset split; baseline; compare models; analyze
metrics/errors/thresholds; package inference behind FastAPI; measure
latency/throughput.\
**Evidence:** split and metrics justified; results reproducible;
limitations documented; API validates input and reports errors.

## Cross-project requirements

Apply when relevant: - Product brief, users, workflows, stories,
acceptance criteria and outcome metrics. - ERD/data contracts,
migrations, quality, retention, provenance and access rules. - API
contracts, validation, auth, idempotency, pagination and structured
logs. - Responsive accessible UI with loading/error/empty states and E2E
tests. - Threat model, least privilege, secret handling, dependency
hygiene and audit. - Docker/CI/CD, health checks, observability, SLOs,
rollback and runbook. - Timeout/retry policy, graceful degradation,
backup/restore and failure tests. - For AI: golden evaluation set,
citations where appropriate, prompt/model versions, cost/latency, safety
controls and human escalation.

## Portfolio evidence target

At least 8 substantial documented projects; 3 deployed applications; one
substantial AI product; one database/concurrency project; one data
pipeline; one ML experiment; architecture document; threat model;
load-test report; operational runbook and recovery drill. Depth and
reasoning matter more than project count.

## Mandatory topic-to-project integration (additive; all existing project scope remains)

The following assignments make the 25 additional disciplines concrete across the existing 12 projects. A project need not independently implement every topic; the portfolio collectively must cover all topics, and the cross-project standards below apply wherever relevant.

| Project | Required additions and evidence |
|---|---|
| 1. Personal Finance Manager | Product problem statement and user workflow; domain terms for income, expense, category and transfer; decimal-safe amounts, currency and rounding; privacy classification and data export/deletion; tests for business rules. |
| 2. E-commerce Platform | Product discovery, requirements and MVP; accessible/localized storefront and checkout; domain model for price snapshots, inventory, order/payment states, tax/shipping rules; API contract and consumer tests; feature-flagged checkout rollout; SBOM and secure CI pipeline; cost per order and privacy lifecycle. |
| 3. Booking Management System | Domain invariants for capacity, reservation, expiry and cancellation; explicit API contracts and consumer-driven tests; chaos scenarios for database/network/queue faults; feature-flagged booking workflow; recovery and cost-per-booking evidence. |
| 4. ERP / Multi-tenant SaaS | Bounded contexts, aggregates and tenant business rules; accounting-aware workflows where applicable; data ownership/governance; privacy-by-design and tenant data deletion; localization/RTL; feature flags, audit logs and FinOps cost allocation per tenant. |
| 5. Banking Ledger Simulator | Mandatory accounting fundamentals: chart of accounts, journal entries, double-entry, debit/credit, balanced posting, immutable ledger, reconciliation, reversals, decimal precision and idempotency; never connect to real funds. Add domain invariants and concurrency/property tests. |
| 6. Realtime Collaboration Platform | Browser/network lifecycle and reconnect behavior; accessible keyboard and screen-reader interaction; API/event contracts; chaos tests for broker/network outage and duplicate delivery; feature flags and tracing across message flow. |
| 7. Document Intelligence / RAG | Data governance, source ownership, classification, retention, deletion and lineage; labeling/annotation quality for evaluation data; AI data provenance from source/document version to retrieved chunk/citation; privacy-aware retrieval and permission tests. |
| 8. Multi-Agent Research Assistant | MCP server/client integration with least-privilege tools and authorization; human-in-the-loop approval and escalation; AI tracing across model/tool calls; red-team prompt injection and unsafe tool tests; provenance for claims and sources. |
| 9. AI Customer Support SaaS | AI governance/risk assessment, human escalation, model/prompt/retrieval provenance, model evaluation and dataset quality; AI observability; privacy controls; feature-flagged model/prompt rollout; FinOps cost per conversation/tenant. |
| 10. Production AI Platform | MLOps lifecycle and model registry; model serving/inference optimization; MCP interoperability/security; supply-chain security and signed artifacts; chaos experiments; AI tracing/red teaming; FinOps budgets, quotas and cost attribution. |
| 11. Data Pipeline and Knowledge Ingestion Lab | Data contracts, ownership/stewardship, classification, lineage, provenance, retention/deletion, schema evolution, labeling workflow and dataset quality; idempotent replay and quality/freshness dashboard. |
| 12. ML Experiment and Inference Service | Annotation guidelines and label quality; dataset versioning and leakage prevention; model evaluation and error analysis; model registry, deployment, drift monitoring and rollback; batching/quantization/throughput and inference cost report. |

## Cross-project mandatory engineering evidence

For every applicable project, add these artifacts without deleting existing deliverables:

- **Discovery:** problem statement, stakeholder/user evidence, workflow map, assumptions, requirements, acceptance criteria, non-functional requirements, prioritized scope and success metrics.
- **Domain:** ubiquitous language/glossary, domain model, business-rule catalogue, invariants, state transitions and examples of invalid transitions.
- **Data:** ERD/data contracts, owner/steward, classification, quality rules, lineage/provenance, retention/deletion and access policy.
- **API:** OpenAPI contract, compatibility policy, error schema, contract tests and consumer/provider verification where independent consumers exist.
- **UX:** accessibility checklist and keyboard/screen-reader evidence; locale/translation and RTL evidence when supported by the product.
- **Delivery/security:** feature-flag plan, rollout/kill-switch evidence, dependency scan, SBOM and artifact provenance where CI builds artifacts.
- **Operations:** fault hypothesis, controlled chaos test, recovery/rollback notes, tracing, SLO/SLI and cost attribution/unit economics.
- **AI/ML where applicable:** dataset/label quality report, model/prompt/source versions, evaluation report, risk assessment, red-team cases, human review policy and AI trace sample.

## Required project coverage matrix

The portfolio is complete only when every mandatory topic has at least one named project, lab or capstone artifact and a passing assessment. Use the assignments above as the default ownership map; record any reassignment explicitly in the project README and assessment index.
