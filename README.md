# Full-Stack AI Engineer

A hands-on, competency-based learning path for becoming an engineer who
can discover business problems, build full-stack products, design
reliable backend and data systems, and deliver production-minded AI
applications.

> **The goal is demonstrated engineering competence---not merely
> finishing lessons or following one tutorial project.**

## At a glance

-   **Core curriculum:** 300 study days / 1,500 focused hours.
-   **30-Day Mandatory Extension:** 30 study days / 150 focused hours
    (required; not optional).
-   **Complete pathway:** 330 study days / 1,650 focused hours.
-   **Study rhythm:** approximately five focused hours per study day,
    with regular review and rest.
-   **Portfolio:** 12 projects spanning business software, databases,
    distributed systems, data engineering, ML and AI.
-   **Primary stack:** TypeScript, React, Next.js, Python, FastAPI,
    PostgreSQL, SQLAlchemy, Redis, Docker and selected cloud/AI tools.

The schedule is a planning framework, not a promise of employment or a
fixed calendar duration. Learners should advance when they can
demonstrate the required skills.

## Start here

Read these documents in order:

1.  **[LEARNING-METHODOLOGY.md](LEARNING-METHODOLOGY.md)** --- how to
    study, practise, revise and use the lessons.
2.  **[MASTER-CURRICULUM.md](MASTER-CURRICULUM.md)** --- the
    authoritative scope, modules, day allocation and extension topics.
3.  **[PROJECT-MAP.md](PROJECT-MAP.md)** --- which projects develop and
    demonstrate each skill.
4.  **[CONCEPT-DEPENDENCY-MAP.md](CONCEPT-DEPENDENCY-MAP.md)** --- what
    must be learned before what.
5.  **[TECH-STACK-STRATEGY.md](TECH-STACK-STRATEGY.md)** --- the
    selected tools and the reasons for using them.
6.  **[ASSESSMENT-STRATEGY.md](ASSESSMENT-STRATEGY.md)** --- practical
    gates, project rubrics and graduation evidence.
7.  **[CONTRIBUTING.md](CONTRIBUTING.md)** --- standards for improving
    lessons, labs, projects and documentation.

### Which document is authoritative?

`MASTER-CURRICULUM.md` is the source of truth for curriculum scope,
module order and day allocations. This `README.md` is the entry point.
If a short `CURRICULUM.md` is added later, it should be only a
learner-friendly overview and navigation page that links to the
master---not a second, competing curriculum.

## What you will learn

### Full-stack product engineering

-   HTML, CSS, JavaScript, TypeScript, React and Next.js.
-   Accessible, responsive interfaces and frontend testing.
-   Python, FastAPI, Pydantic, SQLAlchemy and Alembic.
-   SQL, relational modeling and PostgreSQL engineering.

### Professional backend and systems engineering

-   API contracts, authentication, authorization, security and testing.
-   Transactions, concurrency, indexes, query plans, backups and
    recovery.
-   Async programming, caching, queues, realtime communication and
    distributed systems.
-   Architecture, Docker, CI/CD, cloud infrastructure and observability.
-   Performance, capacity planning, SLOs, disaster recovery and system
    design.

### AI and data engineering

-   Direct LLM API integration, structured outputs, streaming and tool
    calling.
-   Data ingestion, transformation, quality, lineage and replay.
-   Embeddings, RAG, vector/hybrid retrieval, reranking and citations.
-   Agentic workflows with bounded tools, verification and human
    approval.
-   ML foundations, model evaluation, AI safety, governance and
    production operations.

## Project portfolio

The curriculum uses multiple projects so that no single application has
to teach every concept:

1.  Personal Finance Manager
2.  E-commerce Platform
3.  Booking Management System
4.  ERP / Multi-tenant SaaS
5.  Banking Ledger Simulator
6.  Realtime Collaboration Platform
7.  Document Intelligence / RAG
8.  Multi-Agent Research Assistant
9.  AI Customer Support SaaS
10. Production AI Platform
11. Data Pipeline and Knowledge Ingestion Lab
12. ML Experiment and Inference Service

Projects grow in stages: a small learning version, a professionally
engineered version, and a production-minded version. Some advanced
production features are introduced only when their prerequisites are
understood.

## Suggested repository structure

``` text
full-stack-ai-engineer/
├── README.md
├── MASTER-CURRICULUM.md
├── LEARNING-METHODOLOGY.md
├── PROJECT-MAP.md
├── CONCEPT-DEPENDENCY-MAP.md
├── TECH-STACK-STRATEGY.md
├── ASSESSMENT-STRATEGY.md
├── CONTRIBUTING.md
├── book/
│   ├── 00-start-here/
│   ├── 01-engineering-foundations/
│   ├── 02-programming-and-mathematics/
│   └── .../
├── projects/
├── labs/
├── assessments/
├── reference/
│   ├── curriculum-registry.json
│   ├── SOURCE-DECISIONS.md
│   └── [audit and traceability outputs]
├── agent-spec/
├── tools/
│   ├── validate_curriculum.py
│   └── test_validate_curriculum.py
└── .github/workflows/
```

Each daily lesson should be self-contained:

``` text
day-001/
├── README.md
├── starter/
├── solution/
├── tests/
└── resources.md
```

Keep large project code in dedicated folders or repositories when that
makes the learning path easier to navigate. The book should link to the
exact project milestone used by a lesson.

## How to use the course

1.  Follow the module order and complete the 30-Day Mandatory Extension;
    deviate only through a documented remediation or alternative route
    defined by a lesson.
2.  Complete the guided work, then attempt the independent challenge
    without copying the solution.
3.  Run tests, inspect failures and explain what happened.
4.  Commit meaningful work to Git regularly.
5.  Use review days to rebuild features from memory and close gaps.
6.  Do not move past a module gate simply because the calendar says to.
7.  Keep a portfolio of code, design decisions, tests, reports and
    deployed demonstrations.

## Prerequisites

No professional programming experience is assumed. The early modules
introduce computer and developer fundamentals, programming logic, basic
mathematics and Python. Curiosity, consistency and willingness to debug
are essential.

## Safety and responsible practice

-   Use synthetic or appropriately licensed data in exercises.
-   Never commit API keys, passwords, private keys or production
    credentials.
-   Use payment sandboxes; the banking project is a simulation, not a
    real financial system.
-   Do not test against systems without permission.
-   Treat AI output as untrusted until validated and evaluated.
-   Protect personal data and enforce authorization at the server and
    data layers.

## Validating the curriculum

Generated lessons and projects are checked against the source-of-truth
documents with a dependency-free Python validator. Stable IDs and the
non-negotiable counts (300 core + 30 mandatory extension, 12 projects,
25 disciplines) live in `reference/curriculum-registry.json`.

```bash
# Structural checks while content is being generated
python tools/validate_curriculum.py

# Final validation once the full 330-day curriculum exists
python tools/validate_curriculum.py --strict

# Validator tests
python -m unittest tools/test_validate_curriculum.py -v
```

`--auto` becomes strict only when the registry's `curriculum_status` is
`"complete"`. The GitHub Actions workflow runs the structural checks on
pull requests and pushes to `main`. See `tools/README.md` and
`agent-spec/QUALITY-GATES.md`. Known source contradictions are recorded in
`reference/SOURCE-DECISIONS.md` rather than silently resolved.

## Status

This repository is intended to be a maintained learning resource.
Technology-specific instructions must identify tested versions and a
verification date. Foundational concepts should remain stable even as
individual libraries and provider APIs change.

## Mandatory engineering disciplines

The pathway explicitly requires all 25 disciplines below. They are integrated into the existing modules, all 12 projects and the 30-Day Mandatory Extension; none is an optional extra:

- Product discovery and requirements engineering; domain modeling and business rules.
- Accounting and financial domain fundamentals.
- Accessibility and inclusive design; internationalization and localization.
- Browser rendering and networking internals.
- Data modeling and data governance; privacy engineering.
- API contract design; contract and consumer-driven testing.
- Feature flags; software supply-chain security; chaos engineering.
- FinOps and cloud cost optimization.
- Data engineering foundations; ML fundamentals and model evaluation; data labeling and dataset quality.
- AI governance and risk assessment; AI data provenance; model serving and inference optimization; human-in-the-loop workflows; MLOps fundamentals.
- Model Context Protocol (MCP); AI observability and tracing; AI red teaming.

Read `MASTER-CURRICULUM.md` for the authoritative prerequisite-ordered placement, `PROJECT-MAP.md` for required project evidence, and `ASSESSMENT-STRATEGY.md` for mandatory pass criteria. Completion requires demonstrated evidence for every topic, not merely reading about it.

### Mandatory-topic policy

Existing curriculum content, modules, project scope, day allocations and extension deliverables are retained. The 25 disciplines are additions and explicit learning outcomes. Contributors must not downgrade them to optional topics; see `CONTRIBUTING.md`.
