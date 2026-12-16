# Full-Stack AI Engineer

A hands-on, competency-based learning path for becoming an engineer who
can discover business problems, build full-stack products, design
reliable backend and data systems, and deliver production-minded AI
applications.

> **The goal is demonstrated engineering competence—not merely
> finishing lessons or following one tutorial project.**

## At a glance

- **Structure:** one integrated journey — Stages A–I, no separate
  extension pathway.
- **Scope:** 33 modules, 430 study days / 2,150 focused hours.
- **Study rhythm:** approximately five focused hours per study day,
  with regular review and rest.
- **Portfolio:** 12 projects spanning business software, databases,
  distributed systems, data engineering, ML and AI.
- **Disciplines:** 25 mandatory cross-cutting disciplines and 11
  mandatory AI engineering topics, each with lab and assessment
  evidence.
- **Primary stack:** TypeScript, React, Next.js, Python, FastAPI,
  PostgreSQL, SQLAlchemy, Redis, Docker and selected cloud/AI tools.

The schedule is a planning framework, not a promise of employment or a
fixed calendar duration. Learners advance when they can demonstrate the
required skills.

## Start here

Read these documents in order:

1. **[LEARNING-METHODOLOGY.md](LEARNING-METHODOLOGY.md)** — how to
   study, practise, revise and use the lessons.
2. **[MASTER-CURRICULUM.md](MASTER-CURRICULUM.md)** — the authoritative
   scope, stages, modules and day allocation.
3. **[PROJECT-MAP.md](PROJECT-MAP.md)** — which projects develop and
   demonstrate each skill.
4. **[CONCEPT-DEPENDENCY-MAP.md](CONCEPT-DEPENDENCY-MAP.md)** — what
   must be learned before what.
5. **[TECH-STACK-STRATEGY.md](TECH-STACK-STRATEGY.md)** — the selected
   tools and why they are used.
6. **[ASSESSMENT-STRATEGY.md](ASSESSMENT-STRATEGY.md)** — practical
   gates, project rubrics and graduation evidence.
7. **[CONTRIBUTING.md](CONTRIBUTING.md)** — standards for improving
   lessons, labs, projects and documentation.

### Which document is authoritative?

`reference/curriculum-registry.json` is the canonical machine-readable
record of counts, module ranges, prerequisites, disciplines, AI topics
and project sequencing. `reference/DAY-MAP.csv` is the canonical
day-by-day plan and is produced by
`tools/generate_curriculum_plan.py`. `MASTER-CURRICULUM.md` explains
that scope in prose. This `README.md` is the entry point and must not
become a second, competing curriculum.

## What you will learn

### Full-stack product engineering

- HTML, CSS, JavaScript, TypeScript, React and Next.js.
- Accessible, localized, responsive interfaces and frontend testing.
- Python, FastAPI, Pydantic, SQLAlchemy and Alembic.
- SQL, relational modeling and PostgreSQL engineering.

### Product, domain and professional backend engineering

- Product discovery, requirements, acceptance criteria and
  traceability.
- Domain modeling, business rules, accounting fundamentals and
  privacy-aware data design.
- API contracts, consumer-driven contract testing, authentication,
  authorization, security and testing.
- Transactions, concurrency, indexes, query plans, backups and
  recovery.
- Async programming, caching, queues, realtime communication and
  distributed systems.
- Architecture, Docker, CI/CD, cloud infrastructure, feature flags,
  supply-chain security, chaos drills, FinOps and observability.
- Performance, capacity planning, SLOs, disaster recovery and system
  design.

### AI and data engineering

- Data ingestion, transformation, quality, lineage, replay and
  pipeline operations.
- ML foundations, dataset quality, model selection, benchmarking and
  honest evaluation.
- Transformer and foundation-model fundamentals, direct LLM APIs,
  structured outputs, streaming and tool calling.
- Prompt and context/harness engineering.
- Embeddings, RAG, vector/hybrid retrieval, reranking, citations and
  retrieval evaluation.
- Fine-tuning/PEFT, multimodal engineering and model adaptation.
- Agents, Model Context Protocol, bounded tools, verification,
  human-in-the-loop approval and user-feedback loops.
- Inference optimization, model serving, AI gateways, routing,
  observability, governance, MLOps, red teaming and production
  operations.

## Project portfolio

Projects keep stable IDs and are delivered in dependency order so each
build funds the next:

| Seq | Project | Purpose |
|---|---|---|
| 1 | Personal Finance Manager (P-001) | Python, logic, data structures, persistence, tests |
| 2 | E-commerce Platform (P-002) | React/Next, FastAPI, PostgreSQL, orders, inventory, payment sandbox |
| 3 | Booking Management System (P-003) | transactions, concurrency, conflict prevention, idempotency |
| 4 | Banking Ledger Simulator (P-005) | double-entry accounting, ACID, MVCC, reconciliation (simulation only) |
| 5 | ERP / Multi-tenant SaaS (P-004) | business workflows, DDD, modular architecture, RBAC/ABAC, tenant isolation |
| 6 | Realtime Collaboration Platform (P-006) | WebSockets, SSE, Redis, queues, presence |
| 7 | Data Pipeline and Knowledge Ingestion Lab (P-011) | ETL/ELT, quality, lineage, replay, data contracts |
| 8 | ML Experiment and Inference Service (P-012) | dataset splits, baselines, metrics, serving, monitoring |
| 9 | Document Intelligence / RAG (P-007) | OCR, pgvector, hybrid retrieval, citations, permissions, evaluation |
| 10 | Multi-Agent Research Assistant (P-008) | LLM tools, bounded workflows, state, verification, human approval |
| 11 | AI Customer Support SaaS (P-009) | RAG, agents, streaming, multi-tenancy, handoff, evaluation |
| 12 | Production AI Platform (P-010) | model gateway, routing, Kubernetes, Terraform, OpenTelemetry, SLOs, DR |

P-011 precedes P-007 so retrieval is built on a working pipeline;
P-012 precedes P-010 so serving is measured before production AI
operations. Projects grow through a learning version, an engineering
version and a production-minded version.

## Suggested repository structure

```text
full-stack-ai-engineer/
├── README.md
├── MASTER-CURRICULUM.md
├── CURRICULUM-INDEX.md
├── LEARNING-METHODOLOGY.md
├── PROJECT-MAP.md
├── CONCEPT-DEPENDENCY-MAP.md
├── TECH-STACK-STRATEGY.md
├── ASSESSMENT-STRATEGY.md
├── CONTRIBUTING.md
├── book/
│   ├── 00-start-here/
│   ├── stage-a-foundations/
│   ├── stage-b-web-frontend/
│   └── .../
├── projects/
├── labs/
├── assessments/
├── reference/
│   ├── curriculum-registry.json
│   ├── DAY-MAP.csv
│   ├── MODULE-ALLOCATION.csv
│   ├── *-traceability.csv
│   ├── SOURCE-DECISIONS.md
│   └── [audit outputs]
├── agent-spec/
├── tools/
│   ├── generate_curriculum_plan.py
│   ├── validate_curriculum.py
│   └── test_validate_curriculum.py
└── .github/workflows/
```

Each daily lesson is self-contained and ends with **Transfer to the
Next Build**:

```text
day-001/
├── README.md
├── starter/
├── solution/
├── tests/
└── resources.md
```

Keep large project code in dedicated folders or repositories when that
makes the learning path easier to navigate. The book links to the exact
project milestone used by a lesson.

## How to use the course

1. Follow the stage and module order; deviate only through a documented
   remediation or alternative route defined by a lesson.
2. Complete the guided work, then attempt the independent challenge
   without copying the solution.
3. Run tests, inspect failures and explain what happened.
4. Complete the Transfer to the Next Build step and record the transfer
   metadata before moving on.
5. Commit meaningful work to Git regularly.
6. Use review days to rebuild features from memory and close gaps.
7. Do not move past a module gate simply because the calendar says to.
8. Keep a portfolio of code, design decisions, tests, reports and
   deployed demonstrations.

## Prerequisites

No professional programming experience is assumed. The early modules
introduce computer and developer fundamentals, programming logic, basic
mathematics and Python. Curiosity, consistency and willingness to debug
are essential.

## Safety and responsible practice

- Use synthetic or appropriately licensed data in exercises.
- Never commit API keys, passwords, private keys or production
  credentials.
- Use payment sandboxes; the banking project is a simulation, not a
  real financial system.
- Do not test against systems without permission.
- Treat AI output as untrusted until validated and evaluated.
- Protect personal data and enforce authorization at the server and
  data layers.
- Bound agent tools, schema-validate their inputs and require human
  approval for consequential actions.

## Validating the curriculum

The validator is dependency-free (standard library only) and never
fabricates content. Stable IDs, counts, module ranges, sequencing
constraints, 25 disciplines, 11 AI topics and 12 projects live in
`reference/curriculum-registry.json`.

```bash
# Structural checks while content is being generated
python tools/validate_curriculum.py

# Require complete, consistent planning artifacts (current planning gate)
python tools/validate_curriculum.py --planned

# Require real instructional content for every AUTHORED day
python tools/validate_curriculum.py --authored

# Final release validation once every lesson and project exists
python tools/validate_curriculum.py --strict

# Regenerate planning artifacts after editing the generator
python tools/generate_curriculum_plan.py --check
python tools/generate_curriculum_plan.py

# Validator tests
python -m unittest tools/test_validate_curriculum.py -v
```

`--auto` selects strict only when the registry's `curriculum_status` is
`"complete"`, planned for `"planning"`/`"planned"`, and structural
otherwise. The GitHub Actions workflow runs the tests and the
appropriate validation mode on pull requests and pushes to `main`. See
`tools/README.md` and `agent-spec/QUALITY-GATES.md`. Known source
contradictions are recorded in `reference/SOURCE-DECISIONS.md` rather
than silently resolved.

## Status

This repository is intended to be a maintained learning resource. The
integrated plan is complete; generated lessons, labs, assessments and
project code are authored incrementally and checked against the
registry. Technology-specific instructions must identify tested
versions and a verification date. Foundational concepts should remain
stable even as individual libraries and provider APIs change.

Current validated state (2026-12-16, `validate_curriculum.py --planned`
and `--authored`: 0 errors, 2 expected pending-content warnings):

- **Days:** 25 authored days and 405 planned days in `DAY-MAP.csv`. All 25
  authored days carry explicit `NOT_REVIEWED` status with blank reviewer
  metadata; no day is `REVIEWED` or `APPROVED`.
- **M03 pilot:** DAY-021 to DAY-025 are authored end to end with lesson
  folders, resources, starter/solution code, runnable tests, labs
  `LAB-021` to `LAB-025` and assessment `A-003`.
- **Requirement evidence:** 44 of 45 requirements have day-level
  evidence rows and `RD-01` is `NAVIGATION_ONLY`.
  `reference/requirement-evidence.csv` has 228 rows: 192 `PLANNED`, 31
  `AUTHORED`, 5 `ASSESSED`, 0 `VERIFIED`.
- **Conservation:** 330 baseline outcomes are accounted for: 212
  `REORDERED`, 74 `MERGED`, 40 `PRESERVED`, 2 `EXPANDED`, 1 `SPLIT`,
  and 1 `NOT_YET_MAPPED` (`OLD-221`, Kubernetes). The split outcome
  `OLD-251` maps to `DAY-322` and `DAY-323`.
- **Source audit:** 18 documents are audited in
  `reference/source-audit.csv` (8 authoritative sources plus 10
  `agent-spec` documents): 10 `INSPECTED`, 7 `REQUIREMENTS_MAPPED`, and
  1 `CONFLICTS_UNRESOLVED` (open decision `C-006` in
  `reference/SOURCE-DECISIONS.md`). No source is `REVIEWED_APPROVED`,
  so `SOURCE-AUDIT.md` remains `PARTIAL`.
- **Not yet generated:** the remaining 405 lessons and all project
  specifications under `projects/`; `--strict` is not yet expected to
  pass. The pilot review in
  [`reference/PILOT-REVIEW-M03.md`](reference/PILOT-REVIEW-M03.md) records
  the first batch's defects and next steps.

Human review is required to move content or evidence to `REVIEWED`,
`APPROVED` or `VERIFIED`; validator runs never approve content.

## Mandatory engineering disciplines

The pathway explicitly requires all 25 disciplines below. They are
integrated into the modules, all 12 projects and every assessment gate;
none is an optional extra:

- Product discovery and requirements engineering; domain modeling and
  business rules.
- Accounting and financial domain fundamentals.
- Accessibility and inclusive design; internationalization and
  localization.
- Browser rendering and networking internals.
- Data modeling and data governance; privacy engineering.
- API contract design; contract and consumer-driven testing.
- Feature flags; software supply-chain security; chaos engineering.
- FinOps and cloud cost optimization.
- Data engineering foundations; ML fundamentals and model evaluation;
  data labeling and dataset quality.
- AI governance and risk assessment; AI data provenance; model serving
  and inference optimization; human-in-the-loop workflows; MLOps
  fundamentals.
- Model Context Protocol (MCP); AI observability and tracing; AI red
  teaming.

Read `MASTER-CURRICULUM.md` for the prerequisite-ordered placement,
`PROJECT-MAP.md` for required project evidence, and
`ASSESSMENT-STRATEGY.md` for mandatory pass criteria. Completion
requires demonstrated evidence for every topic, not merely reading
about it.

### Mandatory-topic policy

The 25 disciplines, the 11 AI engineering topics and all 12 projects
are mandatory learning outcomes. Contributors must not downgrade them
to optional topics; see `CONTRIBUTING.md`.
