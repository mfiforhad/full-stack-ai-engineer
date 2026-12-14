#!/usr/bin/env python3
"""Generate the integrated Full-Stack AI Engineer planning artifacts.

This module is the single source of truth for the redesigned, integrated
curriculum. It replaces the former "300-day core + 30-day mandatory
extension" split with one continuous sequenced journey. It also places the
eleven mandatory AI engineering topics and the twelve portfolio projects in
prerequisite order.

Design notes
------------
* The curriculum is competency based. Day counts are a planning estimate, not
  the competency standard.
* 330 days was treated as a starting target, not a ceiling. The integrated
  design needs more carefully sequenced days because the former extension had
  to be merged into the mainline and eleven new AI engineering topics needed
  first-class placement, practice and assessment. The total is therefore
  larger than 330; the exact number is computed from the module plan below.
* Every day carries transfer metadata: build_context, project_application,
  transfer_from, transfer_to, recall_prompts, integration_checkpoint and
  failure_experiment.
* Planning concerns are separated from generated artifacts so the validator
  can distinguish "planned" from "missing/generated".

Run:  python tools/generate_curriculum_plan.py
      python tools/generate_curriculum_plan.py --check   (no writes; verify)
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

FOCUSED_HOURS_PER_DAY = 5
SCHEMA_VERSION = 2

STAGES: dict[str, str] = {
    "A": "Foundations and problem understanding",
    "B": "Web and frontend engineering",
    "C": "Data, databases, backend and domain engineering",
    "D": "Professional software and distributed systems",
    "E": "Data engineering and ML foundations",
    "F": "LLM application engineering",
    "G": "RAG and advanced AI systems",
    "H": "Production AI engineering",
    "I": "System design and capstones",
}

DISCIPLINES: list[tuple[str, str]] = [
    ("D-001", "Product discovery and requirements engineering"),
    ("D-002", "Domain modeling and business rules"),
    ("D-003", "Accounting and financial domain fundamentals"),
    ("D-004", "Accessibility and inclusive design"),
    ("D-005", "Internationalization and localization"),
    ("D-006", "Browser rendering and networking internals"),
    ("D-007", "Data modeling and data governance"),
    ("D-008", "Privacy engineering"),
    ("D-009", "API contract design"),
    ("D-010", "Contract and consumer-driven testing"),
    ("D-011", "Feature flags"),
    ("D-012", "Software supply chain security"),
    ("D-013", "Chaos engineering"),
    ("D-014", "FinOps and cloud cost optimization"),
    ("D-015", "Data engineering foundations"),
    ("D-016", "ML fundamentals and model evaluation"),
    ("D-017", "AI governance and risk assessment"),
    ("D-018", "AI data provenance"),
    ("D-019", "Model serving and inference optimization"),
    ("D-020", "Human-in-the-loop workflows"),
    ("D-021", "MLOps fundamentals"),
    ("D-022", "Model Context Protocol (MCP)"),
    ("D-023", "AI observability and tracing"),
    ("D-024", "AI red teaming"),
    ("D-025", "Data labeling and dataset quality"),
]

# Eleven mandatory AI engineering topics. The tuple fields are:
# id, name, teaching module, day offset inside that module, primary project,
# reinforcement modules, short rationale.
NEW_TOPICS: list[dict[str, Any]] = [
    {"id": "AT-01", "name": "Transformer and foundation-model fundamentals",
     "module": "M19", "offset": 0, "project": "P-012",
     "reinforce": ["M20", "M21", "M26"], "rationale": "Practical model understanding before selection and adaptation."},
    {"id": "AT-02", "name": "Model selection and benchmarking",
     "module": "M20", "offset": 0, "project": "P-012",
     "reinforce": ["M21", "M28", "M29"], "rationale": "Evidence-based choices instead of marketing claims."},
    {"id": "AT-03", "name": "Fine-tuning and PEFT",
     "module": "M26", "offset": 0, "project": "P-012",
     "reinforce": ["M28", "M30"], "rationale": "Adapt only after comparing prompting, retrieval and fine-tuning."},
    {"id": "AT-04", "name": "Retrieval evaluation",
     "module": "M24", "offset": 0, "project": "P-007",
     "reinforce": ["M21", "M30"], "rationale": "Measure retrieval quality separately from generated-answer quality."},
    {"id": "AT-05", "name": "Early LLM evaluation",
     "module": "M21", "offset": 10, "project": "P-009",
     "reinforce": ["M24", "M30", "M31"], "rationale": "Evaluation must start with the first LLM API work."},
    {"id": "AT-06", "name": "Multimodal engineering",
     "module": "M27", "offset": 0, "project": "P-009",
     "reinforce": ["M23", "M28"], "rationale": "Practical image, document, audio and video handling."},
    {"id": "AT-07", "name": "Inference optimization",
     "module": "M28", "offset": 0, "project": "P-010",
     "reinforce": ["M12", "M20"], "rationale": "Measured latency, throughput, memory and cost trade-offs."},
    {"id": "AT-08", "name": "AI gateways and model routing",
     "module": "M29", "offset": 0, "project": "P-010",
     "reinforce": ["M21", "M30"], "rationale": "Provider abstraction, routing, fallback and budgets."},
    {"id": "AT-09", "name": "Data pipeline operations",
     "module": "M17", "offset": 0, "project": "P-011",
     "reinforce": ["M23", "M24"], "rationale": "Reliable, monitored pipelines before dependent RAG."},
    {"id": "AT-10", "name": "Context and harness engineering",
     "module": "M22", "offset": 0, "project": "P-008",
     "reinforce": ["M25", "M30"], "rationale": "Context, state and tool boundaries before complex agents."},
    {"id": "AT-11", "name": "User feedback and continuous improvement",
     "module": "M31", "offset": 0, "project": "P-009",
     "reinforce": ["M30", "M33"], "rationale": "Turn production feedback into controlled improvement."},
]

# Project identity and prerequisite-ordered sequence. Stable P-IDs are never
# renumbered; the "sequence" field defines delivery order.
PROJECTS: list[dict[str, Any]] = [
    {"id": "P-001", "name": "Personal Finance Manager", "sequence": 1, "prerequisites": [],
     "stage": "A", "focus": "Programming, data structures, persistence, explicit financial rules.",
     "modules": ["M01", "M02", "M03", "M04"]},
    {"id": "P-002", "name": "E-commerce Platform", "sequence": 2, "prerequisites": ["P-001"],
     "stage": "B", "focus": "Full-stack product, accessible/localized storefront, relational data and APIs.",
     "modules": ["M05", "M06", "M07", "M08", "M09", "M11", "M12", "M13"]},
    {"id": "P-003", "name": "Booking Management System", "sequence": 3, "prerequisites": ["P-002"],
     "stage": "C", "focus": "Transactions, concurrency, conflict prevention and idempotency.",
     "modules": ["M10", "M11", "M12", "M14", "M15"]},
    {"id": "P-005", "name": "Banking Ledger Simulator", "sequence": 4, "prerequisites": ["P-003"],
     "stage": "C", "focus": "Accounting correctness, double-entry ledger, immutable records and reconciliation.",
     "modules": ["M10", "M11", "M13", "M14", "M32"]},
    {"id": "P-004", "name": "ERP / Multi-tenant SaaS", "sequence": 5, "prerequisites": ["P-002", "P-003"],
     "stage": "C", "focus": "Domain workflows, modular architecture, multi-tenancy, authorization and audit.",
     "modules": ["M05", "M11", "M12", "M13", "M16", "M32"]},
    {"id": "P-006", "name": "Realtime Collaboration Platform", "sequence": 6, "prerequisites": ["P-002"],
     "stage": "D", "focus": "WebSockets, SSE, presence, messaging and delivery semantics.",
     "modules": ["M07", "M08", "M09", "M15"]},
    {"id": "P-011", "name": "Data Pipeline and Knowledge Ingestion Lab", "sequence": 7, "prerequisites": ["P-002"],
     "stage": "E", "focus": "Reliable ingestion, quality, lineage, replay and monitoring that feeds RAG.",
     "modules": ["M17"]},
    {"id": "P-012", "name": "ML Experiment and Inference Service", "sequence": 8, "prerequisites": ["P-011"],
     "stage": "E", "focus": "Dataset splits, baselines, evaluation, model selection, serving and inference measurement.",
     "modules": ["M18", "M19", "M20", "M26", "M28"]},
    {"id": "P-007", "name": "Document Intelligence / RAG", "sequence": 9, "prerequisites": ["P-011"],
     "stage": "G", "focus": "Ingestion, chunking, embeddings, hybrid retrieval, citations, permissions and retrieval evaluation.",
     "modules": ["M23", "M24"]},
    {"id": "P-008", "name": "Multi-Agent Research Assistant", "sequence": 10, "prerequisites": ["P-007"],
     "stage": "G", "focus": "LLM tools, bounded workflows, context, state, verification, MCP and human approval.",
     "modules": ["M21", "M22", "M25"]},
    {"id": "P-009", "name": "AI Customer Support SaaS", "sequence": 11, "prerequisites": ["P-007", "P-008"],
     "stage": "H", "focus": "RAG, agents, streaming, feedback, privacy, multi-tenancy, evaluation and observability.",
     "modules": ["M09", "M13", "M16", "M21", "M22", "M23", "M24", "M25", "M27", "M29", "M30", "M31", "M32"]},
    {"id": "P-010", "name": "Production AI Platform", "sequence": 12, "prerequisites": ["P-012", "P-009"],
     "stage": "H", "focus": "Gateway, routing, serving, observability, governance, security, deployment and cost.",
     "modules": ["M16", "M19", "M20", "M26", "M27", "M28", "M29", "M30", "M31", "M32"]},
]


def D(title: str, concepts: str, objective: str = "") -> dict[str, Any]:
    return {
        "title": title,
        "concepts": [c.strip() for c in concepts.split(";") if c.strip()],
        "objective": objective,
    }


# ---------------------------------------------------------------------------
# Integrated module and day plan
# ---------------------------------------------------------------------------

MODULES: list[dict[str, Any]] = [
    {
        "id": "M01", "stage": "A", "name": "Computer and engineering foundations",
        "disciplines": ["D-012"], "projects": ["P-001"],
        "focus": "mental models of hardware, files, shell, Git, debugging and safe secrets",
        "days": [
            D("How a computer runs a program", "CPU;RAM;storage;process;operating system", "Build a correct mental model of CPU, memory, storage and processes."),
            D("Files, paths and permissions", "absolute path;relative path;file permission;hidden file", "Navigate and manipulate files safely, including permissions."),
            D("Terminal and shell fundamentals", "shell;command;argument;exit code;pipe", "Use a shell to inspect and chain commands predictably."),
            D("Editors, environments and reproducible setup", "editor;virtual environment;dependency;lockfile", "Create an isolated, reproducible development environment."),
            D("Git as a safety net", "repository;commit;branch;merge;diff", "Use version control to make change safe and reversible."),
            D("Review and integration - foundations", "debugging routine;stack trace;secret handling", "Consolidate and independently apply the first five days."),
            D("Debugging routines and safe secret handling", "debugger;breakpoint;environment variable;secret scanning", "Apply a repeatable debugging routine and keep secrets out of history."),
            D("Module gate - foundations", "reproducibility;version control;debugging;secret hygiene", "Demonstrate independent competence across the foundations outcomes."),
        ],
    },
    {
        "id": "M02", "stage": "A", "name": "Programming logic and mathematics",
        "disciplines": ["D-003", "D-016"], "projects": ["P-001"],
        "focus": "variables, control flow, decomposition, invariants, money precision and basic statistics",
        "days": [
            D("Variables, types and expressions", "variable;type;expression;assignment", "Use variables and expressions safely across common data types."),
            D("Conditions and loops", "boolean;conditional;loop;accumulator", "Express decisions and repetition with clear termination conditions."),
            D("Functions and decomposition", "function;parameter;return value;pure function", "Break a problem into small, testable functions."),
            D("Logical reasoning and invariants", "invariant;precondition;postcondition;edge case", "State and check invariants that must hold during a computation."),
            D("Collections, iteration and aggregation", "list;dictionary;aggregation;grouping", "Group and summarise data with collections and aggregation."),
            D("Review and integration - programming logic", "algorithm;trace;decomposition", "Consolidate and independently apply the logic outcomes."),
            D("Algorithms and step-by-step reasoning", "algorithm;pseudocode;trace;complexity intuition", "Describe and trace an algorithm before coding it."),
            D("Percentages, rates and rounding", "percentage;rate;rounding;binary floating point", "Compute percentages, rates and rounding with an explicit policy."),
            D("Decimal money and precision", "decimal;currency;bankers rounding;rounding policy", "Represent money with decimal types and justify precision choices."),
            D("Basic probability and statistics", "mean;median;variance;sample;distribution", "Summarise data and reason about uncertainty from first principles."),
            D("Review and integration - mathematics", "regression;evaluation;statistics", "Revisit the mathematical tools used later in ML evaluation."),
            D("Module gate - programming logic and mathematics", "correctness;edge cases;precision;statistics", "Demonstrate independent competence at the M02 gate."),
        ],
    },
    {
        "id": "M03", "stage": "A", "name": "Python engineering",
        "disciplines": ["D-002", "D-012"], "projects": ["P-001"],
        "focus": "safe data handling, testable business rules, packaging, logging and Python engineering discipline",
        "days": [
            D("Python data types and truthiness", "int;float;str;bool;None;truthiness", "Use Python types and truthiness correctly in validation code."),
            D("Strings, Unicode and formatting", "string;Unicode;encoding;f-string", "Parse and format text safely including non-ASCII content."),
            D("Lists, tuples and comprehensions", "list;tuple;slice;comprehension", "Transform sequences with clear, side-effect-free code."),
            D("Dictionaries and sets", "dict;set;key;hashing", "Index, deduplicate and look up records efficiently."),
            D("Review and integration - Python basics", "mutation;aliasing;immutability", "Consolidate core Python data handling."),
            D("Functions, arguments and scope", "positional argument;keyword argument;default argument;scope;closure", "Design function interfaces and avoid scope pitfalls."),
            D("Modules, packages and imports", "module;package;import;namespace", "Structure code into importable modules with clear boundaries."),
            D("Exceptions and error handling", "exception;try/except;raise;custom exception", "Handle failures precisely without swallowing errors."),
            D("Context managers and resources", "context manager;with statement;resource leak", "Release files and connections reliably under failure."),
            D("Iterators and generators", "iterator;generator;lazy evaluation", "Process large sequences without unnecessary memory use."),
            D("Review and integration - Python structure", "decorator;closure;generator", "Consolidate structure and abstraction in Python."),
            D("Decorators and higher-order functions", "decorator;higher-order function;wrapping", "Add cross-cutting behavior without duplicating code."),
            D("Dataclasses and typing", "dataclass;type hint;Optional;TypedDict", "Model data with typed, explicit structures."),
            D("Protocols and interfaces", "Protocol;duck typing;interface;dependency inversion", "Depend on interfaces instead of concrete implementations."),
            D("File I/O, JSON and CSV", "file I/O;JSON;CSV;round-trip", "Persist and reload structured data without loss."),
            D("Dates, times and timezones", "date;datetime;timezone;ISO 8601", "Handle and format dates and times correctly across locales."),
            D("Virtual environments and packaging", "venv;requirements;pyproject;lockfile", "Reproduce an environment and package a project."),
            D("pytest and testable business rules", "pytest;fixture;parametrization;business rule", "Write focused tests for business rules."),
            D("Structured logging and deterministic transformations", "structured log;log level;determinism;idempotent transformation", "Emit useful logs and keep transformations deterministic."),
            D("Review and integration - Python engineering", "packaging;testing;logging", "Consolidate the Python engineering outcomes."),
            D("Module gate - Python engineering", "typing;testing;packaging;logging", "Demonstrate independent competence at the M03 gate."),
        ],
    },
    {
        "id": "M04", "stage": "A", "name": "Data structures and algorithms",
        "disciplines": ["D-002"], "projects": ["P-001"],
        "focus": "complexity, core data structures, domain entities and invariants",
        "days": [
            D("Complexity and Big-O intuition", "complexity;Big-O;time;space", "Reason about cost before optimizing."),
            D("Arrays and dynamic arrays", "array;dynamic array;contiguous memory", "Choose and use array-backed structures correctly."),
            D("Maps and hash tables", "hash table;collision;load factor", "Explain and apply hash-based lookup."),
            D("Sets and uniqueness", "set;membership;deduplication", "Use sets for uniqueness and fast membership."),
            D("Review and integration - core structures", "array;map;set", "Consolidate core structures with practical tasks."),
            D("Stacks and queues", "stack;queue;deque;LIFO;FIFO", "Apply stacks and queues to realistic problems."),
            D("Recursion", "recursion;base case;call stack", "Write and reason about recursive solutions."),
            D("Trees and traversal", "tree;binary tree;traversal;recursion", "Traverse hierarchical data safely."),
            D("Heaps and priority queues", "heap;priority queue;heapify", "Use priority queues for scheduling problems."),
            D("Sorting and searching", "sorting;binary search;stability", "Select and justify sorting and searching approaches."),
            D("Graphs, domain entities and value objects", "graph;entity;value object;invariant", "Model domain concepts as structured data."),
            D("Module gate - data structures and algorithms", "complexity;structures;domain modeling", "Demonstrate independent competence at the M04 gate."),
        ],
    },
    {
        "id": "M05", "stage": "A", "name": "Product discovery, requirements and domain foundations",
        "disciplines": ["D-001", "D-002"], "projects": ["P-002", "P-004"],
        "focus": "discovering the problem, requirements, domain language, business rules and MVP scope before building",
        "days": [
            D("Why product discovery comes before code", "stakeholder;problem framing;assumption", "Explain why discovery precedes substantial project design."),
            D("Stakeholder interviews and observation", "interview;observation;synthesis", "Collect and synthesise user evidence without leading questions."),
            D("Problem framing and assumptions", "problem statement;assumption map;success metric", "Frame a problem and record assumptions explicitly."),
            D("Business processes and workflow maps", "workflow;process;pain point", "Map a real workflow and locate its pain points."),
            D("Domain vocabulary and glossary", "ubiquitous language;glossary;bounded context", "Build a shared domain vocabulary."),
            D("Review and integration - discovery", "evidence;synthesis;problem statement", "Consolidate discovery evidence into a brief."),
            D("Requirements: functional and non-functional", "functional requirement;non-functional requirement;constraint", "Write testable requirements and NFRs."),
            D("User stories and acceptance criteria", "user story;acceptance criterion;definition of done", "Write stories with testable acceptance criteria."),
            D("Domain modeling: entities, value objects, aggregates", "entity;value object;aggregate;aggregate root", "Model domain concepts before choosing tables."),
            D("Business rules, invariants and state transitions", "business rule;invariant;state machine;invalid transition", "Capture rules and reject invalid transitions."),
            D("Prioritisation, MVP and roadmap", "prioritisation;MVP;scope;risk", "Choose an MVP and justify what is excluded."),
            D("Module gate - product brief and domain model", "requirements traceability;outcome metric;domain model", "Demonstrate discovery-to-requirements traceability at the gate."),
        ],
    },
    {
        "id": "M06", "stage": "B", "name": "Internet, networking and developer tools",
        "disciplines": ["D-006"], "projects": ["P-002"],
        "focus": "how a request travels from browser to server and how to diagnose it",
        "days": [
            D("How the internet moves a request", "URL;DNS;packet;route", "Trace a request from URL to response."),
            D("DNS and domain names", "DNS;record;resolution;TTL", "Explain and inspect DNS resolution."),
            D("TCP, TLS and secure connections", "TCP;TLS;handshake;certificate", "Explain connection setup and secure transport."),
            D("HTTP request and response lifecycle", "HTTP method;status code;header;body", "Read and reason about HTTP messages."),
            D("Caching, cookies and connection reuse", "cache;cookie;connection reuse;cache-control", "Explain caching and state on the web."),
            D("Review and integration - networking", "request lifecycle;latency;failure", "Diagnose a request/response failure end to end."),
            D("Browser rendering pipeline and critical path", "DOM;CSSOM;layout;paint;compositing", "Explain the browser rendering pipeline and critical path."),
            D("Module gate - end-to-end request tracing", "DNS;TCP;TLS;HTTP;rendering", "Demonstrate end-to-end request and render diagnosis."),
        ],
    },
    {
        "id": "M07", "stage": "B", "name": "HTML, CSS and accessible UI foundations",
        "disciplines": ["D-004", "D-005", "D-006"], "projects": ["P-002"],
        "focus": "semantic, accessible, responsive and localization-ready interfaces",
        "days": [
            D("Semantic HTML and document structure", "semantic HTML;landmark;heading;document outline", "Build a semantic, navigable document."),
            D("Forms, labels and validation basics", "form;label;input;native validation", "Build accessible forms with correct labels."),
            D("CSS cascade, box model and layout", "cascade;specificity;box model;layout", "Explain and control the CSS cascade and box model."),
            D("Flexbox and grid", "flexbox;grid;alignment;responsive unit", "Lay out responsive interfaces with flexbox and grid."),
            D("Responsive design and fluid layout", "responsive;media query;fluid layout;zoom", "Build layouts that work across screens and zoom."),
            D("Accessibility: keyboard, focus and names/roles", "keyboard;focus order;accessible name;role", "Make core flows keyboard-operable with correct names and roles."),
            D("Accessibility: contrast, errors and reduced motion", "contrast;error announcement;reduced motion;assistive technology", "Handle contrast, errors and motion preferences."),
            D("Internationalization: Unicode and locale formats", "Unicode;locale;date format;currency format", "Format dates, numbers and currency per locale."),
            D("RTL layout and translation-ready content", "RTL;logical property;translation catalog;pluralization", "Prepare content and layout for translation and RTL."),
            D("Assistive-technology and accessibility testing", "screen reader;accessibility tree;manual audit;automated scan", "Test accessibility with tools plus manual checks."),
            D("Review and integration - accessible UI", "semantics;focus;i18n;responsive", "Consolidate an accessible, localized page."),
            D("Module gate - accessible and localized UI", "a11y;i18n;responsive testing", "Demonstrate an accessible, localized interface at the gate."),
        ],
    },
    {
        "id": "M08", "stage": "B", "name": "JavaScript and TypeScript",
        "disciplines": ["D-004", "D-005", "D-006"], "projects": ["P-002", "P-006"],
        "focus": "language fundamentals, the event loop, typed browser code and client accessibility",
        "days": [
            D("JavaScript fundamentals", "var;let;const;type coercion", "Write predictable JavaScript with correct scoping."),
            D("Functions, scope and closures", "function;scope;closure;this", "Use closures and scope intentionally."),
            D("The DOM and events", "DOM;event;event listener;event delegation", "Manipulate the DOM and handle events safely."),
            D("Promises and async/await", "promise;async;await;error propagation", "Coordinate asynchronous work without callback chaos."),
            D("Review and integration - language basics", "closure;async;event", "Consolidate JavaScript language behavior."),
            D("The event loop and rendering interaction", "event loop;microtask;macrotask;render scheduling", "Explain how async work interacts with rendering."),
            D("Fetch, network states and cancellation", "fetch;AbortController;loading state;error state", "Handle loading, error and cancellation states."),
            D("Modules and bundling concepts", "ES module;import;bundle;tree shaking", "Structure and bundle browser code."),
            D("TypeScript types and narrowing", "type;interface;union;narrowing", "Model data safely with TypeScript types."),
            D("Review and integration - TypeScript basics", "typing;narrowing;interfaces", "Consolidate typed browser code."),
            D("TypeScript generics and utility types", "generic;utility type;type inference", "Write reusable, type-safe abstractions."),
            D("Locale APIs and Unicode-safe strings", "Intl;locale compare;normalization", "Handle localized and Unicode-safe text in the browser."),
            D("Client-side accessibility behavior", "aria;focus management;live region", "Implement accessible dynamic behavior."),
            D("Error handling and browser resilience", "try/catch;global error;retry", "Recover gracefully from browser failures."),
            D("Testing JavaScript with Vitest", "Vitest;unit test;mock;coverage", "Test browser logic with a modern runner."),
            D("Review and integration - browser engineering", "testing;accessibility;i18n", "Consolidate browser engineering outcomes."),
            D("Build tooling and type checking", "tsc;build;lint;bundle", "Enforce type checking and builds."),
            D("Module gate - TypeScript browser engineering", "types;testing;accessibility", "Demonstrate typed, tested browser code at the gate."),
        ],
    },
    {
        "id": "M09", "stage": "B", "name": "React, Next.js and frontend engineering",
        "disciplines": ["D-004", "D-005", "D-006"], "projects": ["P-002", "P-006", "P-009"],
        "focus": "component architecture, accessible patterns, localization, data fetching and performance",
        "days": [
            D("React components and JSX", "component;JSX;props", "Build small components with clear props."),
            D("Props, state and composition", "state;props;composition;lifting state", "Manage state and compose components."),
            D("Lists, keys and conditional rendering", "key;list;conditional rendering", "Render lists safely and correctly."),
            D("Effects and lifecycle", "effect;dependency array;cleanup", "Use effects without leaks or loops."),
            D("Review and integration - React basics", "state;effects;composition", "Consolidate React fundamentals."),
            D("Forms and controlled inputs", "controlled input;form state;validation", "Build accessible controlled forms."),
            D("Accessible component patterns", "accessible pattern;aria;focus trap", "Build reusable accessible components."),
            D("Localization architecture and translation catalogs", "i18n;translation catalog;message id", "Structure localized React applications."),
            D("Pluralization and locale routing", "pluralization;locale routing;fallback locale", "Handle plurals and locale-based routing."),
            D("RTL in React", "RTL;logical CSS;direction", "Build components that work in RTL."),
            D("Data fetching with TanStack Query", "server state;query;cache;invalidation", "Manage server state and caching."),
            D("Review and integration - data and i18n", "query;locale;accessibility", "Consolidate data fetching and localization."),
            D("Tables with TanStack Table", "table;sorting;filtering;pagination", "Build accessible data tables."),
            D("Forms with React Hook Form and Zod", "schema validation;form library;error mapping", "Validate forms with shared schemas."),
            D("UI primitives with shadcn/ui and Radix", "primitive;headless UI;focus management", "Assemble accessible UI primitives."),
            D("Motion, charts and icons", "motion;reduced motion;chart;icon accessibility", "Add visual feedback without harming accessibility."),
            D("Next.js routing and layouts", "route;layout;nested layout", "Structure a Next.js application."),
            D("Server and client components", "server component;client component;boundary", "Choose server/client boundaries deliberately."),
            D("Next.js caching and rendering strategies", "static rendering;dynamic rendering;cache;revalidation", "Select rendering and caching strategies."),
            D("Frontend performance and network waterfall", "performance;waterfall;lazy loading;bundle size", "Diagnose and improve frontend performance."),
            D("E2E testing with Playwright", "Playwright;user journey;accessibility assertion", "Protect critical user journeys with E2E tests."),
            D("SEO basics", "metadata;crawlability;semantic markup", "Apply sound SEO basics."),
            D("Module gate - accessible, localized frontend", "components;a11y;i18n;performance", "Demonstrate a production-minded frontend at the gate."),
        ],
    },
    {
        "id": "M10", "stage": "C", "name": "SQL, relational design and data governance",
        "disciplines": ["D-002", "D-003", "D-007"], "projects": ["P-002", "P-003", "P-005"],
        "focus": "relational modeling, SQL, transactions, financial schema and governed data",
        "days": [
            D("Relational model and ERDs", "relation;entity;relationship;ERD;cardinality", "Model a domain as relations with an ERD."),
            D("Keys, constraints and normalization", "primary key;foreign key;unique;normalization", "Design keys and constraints that protect integrity."),
            D("SQL SELECT, filtering and sorting", "SELECT;WHERE;ORDER BY;NULL", "Query and shape data in SQL."),
            D("Joins", "inner join;left join;self join;join cardinality", "Combine relations correctly with joins."),
            D("Subqueries and CTEs", "subquery;CTE;readability", "Break complex queries into readable parts."),
            D("Review and integration - SQL basics", "joins;aggregation;NULL semantics", "Consolidate practical SQL."),
            D("Aggregation and GROUP BY", "GROUP BY;aggregate;HAVING", "Summarise relational data."),
            D("Window functions", "window function;partition;ranking", "Use window functions for analytical queries."),
            D("Views and materialized views", "view;materialized view;refresh", "Encapsulate and cache query logic."),
            D("Transactions and isolation basics", "transaction;commit;rollback;isolation level", "Use transactions to protect invariants."),
            D("Domain modeling in schema: entities and aggregates", "aggregate;invariant;constraint;state transition", "Translate a domain model into schema."),
            D("Financial domain schema: chart of accounts and journal", "chart of accounts;journal entry;debit;credit", "Design a double-entry accounting schema."),
            D("Data governance: ownership, classification and quality", "owner;steward;classification;quality rule", "Assign ownership and define data quality."),
            D("Data governance: retention, lineage and deletion", "retention;lineage;deletion;provenance", "Design retention, lineage and deletion behavior."),
            D("Review and integration - modeling and governance", "schema;transactions;governance", "Consolidate schema and governance decisions."),
            D("E-commerce schema design", "order;inventory;price snapshot;order item", "Design a realistic commerce schema."),
            D("Privacy-aware schema and indexes", "data minimization;index;access control", "Shape schema for privacy and query performance."),
            D("Module gate - relational design and governance", "ERD;SQL;transactions;governance", "Demonstrate relational design competence at the gate."),
        ],
    },
    {
        "id": "M11", "stage": "C", "name": "PostgreSQL, SQLAlchemy and FastAPI",
        "disciplines": ["D-003", "D-008", "D-009"], "projects": ["P-002", "P-003", "P-004", "P-005"],
        "focus": "production Python APIs with PostgreSQL, an ORM, migrations, auth and money-safe transactions",
        "days": [
            D("PostgreSQL setup and psql", "PostgreSQL;psql;role;database", "Operate a local PostgreSQL database."),
            D("SQLAlchemy models and metadata", "model;metadata;table;column type", "Map tables to SQLAlchemy models."),
            D("Relationships and loading strategies", "relationship;lazy loading;eager loading", "Model relationships without hidden query storms."),
            D("Sessions, unit of work and transactions", "session;unit of work;transaction", "Use sessions and transactions correctly."),
            D("Alembic migrations", "migration;revision;upgrade;downgrade", "Evolve the schema safely with migrations."),
            D("Review and integration - ORM basics", "models;sessions;migrations", "Consolidate persistence fundamentals."),
            D("FastAPI routing and dependency injection", "router;endpoint;dependency injection", "Build typed HTTP endpoints."),
            D("Pydantic validation and error schemas", "schema;validation;error response", "Validate input and return stable errors."),
            D("CRUD endpoints", "create;read;update;delete;status code", "Implement correct CRUD behavior."),
            D("Pagination, filtering and sorting", "pagination;filter;sort;cursor", "Serve lists at a realistic scale."),
            D("API fundamentals: idempotency and headers", "idempotency;header;content negotiation", "Design predictable HTTP behavior."),
            D("Middleware, request IDs and structured logs", "middleware;request id;structured log", "Make requests traceable."),
            D("Authentication: hashing and sessions", "password hashing;session;cookie;CSRF", "Implement safe authentication."),
            D("Authorization: RBAC basics", "role;permission;authorization check", "Enforce authorization server-side."),
            D("Review and integration - API and auth", "validation;auth;logging", "Consolidate a secure API slice."),
            D("Accounting-safe money and balanced journal", "Decimal;NUMERIC;balanced journal;posting", "Persist money and balanced journal entries safely."),
            D("Privacy-aware access and retention/deletion", "data minimization;consent;deletion;export", "Implement privacy-aware access and deletion."),
            D("SQLAlchemy async sessions and pooling", "async session;connection pool;pool sizing", "Use async database access safely."),
            D("File uploads and validation", "upload;content type;size limit;storage", "Validate and store uploaded files."),
            D("Background tasks with FastAPI", "background task;queue boundary;failure handling", "Move slow work off the request path."),
            D("Testing FastAPI with Testcontainers", "Testcontainers;integration test;fixture", "Test against a real database."),
            D("Module gate - production-quality API", "API;auth;transactions;testing", "Demonstrate a professional API at the gate."),
        ],
    },
    {
        "id": "M12", "stage": "C", "name": "Software architecture and professional API engineering",
        "disciplines": ["D-001", "D-002", "D-009"], "projects": ["P-002", "P-003", "P-004"],
        "focus": "boundaries, contracts, versioning, idempotency and architecture decisions",
        "days": [
            D("Layered architecture and separation of concerns", "layer;separation of concerns;dependency direction", "Separate transport, domain and persistence concerns."),
            D("Modular monolith and boundaries", "modular monolith;module boundary;cohesion;coupling", "Design a modular monolith before microservices."),
            D("OpenAPI-first contract design", "OpenAPI;schema;contract-first design", "Design contracts before implementation."),
            D("API versioning and compatibility", "versioning;breaking change;deprecation", "Evolve APIs without breaking consumers."),
            D("Error semantics and problem details", "problem details;error code;stable error schema", "Return consistent, actionable errors."),
            D("Review and integration - architecture", "boundaries;contracts;errors", "Consolidate architecture and contract decisions."),
            D("Idempotency and safe retries", "idempotency key;retry;duplicate request", "Make retryable operations safe."),
            D("Domain services and business-rule boundaries", "domain service;business rule;validation boundary", "Place business rules in the right layer."),
            D("DDD foundations and bounded contexts", "bounded context;aggregate;domain event", "Apply DDD where it earns its complexity."),
            D("ADRs and documenting decisions", "ADR;trade-off;decision record", "Record consequential decisions."),
            D("Requirements traceability in an API", "requirement;acceptance test;traceability", "Connect requirements to endpoints and tests."),
            D("Review and integration - contracts at scale", "idempotency;DDD;ADR", "Consolidate professional API design."),
            D("Pagination, filtering and versioning at scale", "cursor pagination;filter contract;stable sort", "Design list APIs for growth."),
            D("Module gate - architecture and contracts", "contracts;boundaries;decisions", "Defend architecture and contract choices at the gate."),
        ],
    },
    {
        "id": "M13", "stage": "C", "name": "Testing, security and privacy engineering",
        "disciplines": ["D-008", "D-010", "D-012"], "projects": ["P-002", "P-003", "P-005", "P-009"],
        "focus": "testing strategy, contract testing, application security and privacy engineering",
        "days": [
            D("Testing pyramid: unit/integration/E2E", "unit test;integration test;end-to-end test", "Choose the right level of test."),
            D("pytest fixtures and parametrization", "fixture;parametrization;test isolation", "Build maintainable pytest suites."),
            D("Testcontainers and database tests", "Testcontainers;database test;transaction rollback", "Test persistence against a real database."),
            D("Property-based testing with Hypothesis", "property-based test;generator;shrinking", "Find edge cases with generated inputs."),
            D("API schema testing with Schemathesis", "schema validation;fuzzing;contract", "Fuzz APIs against their schema."),
            D("Review and integration - testing", "fixtures;property tests;schema tests", "Consolidate the testing strategy."),
            D("Contract testing and consumer-driven contracts", "consumer;provider;contract;pact", "Define consumer expectations before integration."),
            D("Provider verification in CI", "provider verification;compatibility;CI gate", "Verify provider changes against consumers."),
            D("Authentication and session security", "session;cookie flags;CSRF;token", "Harden authentication and sessions."),
            D("OWASP: XSS, CSRF, SQL injection, SSRF", "XSS;CSRF;SQL injection;SSRF", "Identify and fix common web vulnerabilities."),
            D("Threat modeling with STRIDE", "STRIDE;trust boundary;threat;mitigation", "Produce a threat model."),
            D("Privacy engineering: minimization and deletion", "data minimization;consent;deletion;export", "Implement privacy controls in code and data."),
            D("Dependency and secret hygiene", "lockfile;dependency scanning;secret scanning", "Protect the dependency and secret supply chain."),
            D("Module gate - secure, tested API", "testing;security;privacy", "Demonstrate a secure, well-tested API at the gate."),
        ],
    },
    {
        "id": "M14", "stage": "D", "name": "Advanced database and performance engineering",
        "disciplines": ["D-003", "D-007", "D-008"], "projects": ["P-003", "P-005"],
        "focus": "indexes, query plans, concurrency, durability, backups and financial integrity",
        "days": [
            D("Index types: B-tree, GIN and BRIN", "B-tree;GIN;BRIN;index", "Choose index types by access pattern."),
            D("Composite, partial and covering indexes", "composite index;partial index;covering index", "Design targeted indexes."),
            D("EXPLAIN and ANALYZE", "EXPLAIN;ANALYZE;query plan;sequential scan", "Read a query plan and find bottlenecks."),
            D("Planner statistics and query tuning", "statistics;selectivity;planner", "Improve queries with evidence."),
            D("Review and integration - indexes and plans", "index;plan;tuning", "Consolidate query performance work."),
            D("MVCC and isolation levels", "MVCC;snapshot;isolation;phantom read", "Explain concurrency visibility."),
            D("Row locks and deadlocks", "row lock;deadlock;lock ordering", "Diagnose and prevent deadlocks."),
            D("WAL and durability", "WAL;fsync;durability;checkpoint", "Explain durability and crash recovery."),
            D("Vacuum and autovacuum", "vacuum;autovacuum;bloat", "Keep database health under maintenance."),
            D("Review and integration - concurrency", "locks;isolation;MVCC", "Consolidate concurrency reasoning."),
            D("Backups, restore and PITR", "backup;restore;PITR;RPO;RTO", "Design and test recovery."),
            D("Data lineage and change history", "change history;lineage;audit table", "Preserve data change history."),
            D("Financial integrity under concurrency", "balanced posting;idempotent transfer;reconciliation", "Keep ledgers correct under concurrency."),
            D("Privacy-preserving logs and analytics", "redaction;pseudonymization;aggregation", "Avoid leaking personal data in logs."),
            D("Replication and read scaling", "replica;lag;read scaling", "Scale reads with explicit trade-offs."),
            D("Module gate - database performance and integrity", "indexes;concurrency;recovery;integrity", "Demonstrate database engineering at the gate."),
        ],
    },
    {
        "id": "M15", "stage": "D", "name": "Async, messaging and distributed systems",
        "disciplines": ["D-010", "D-011", "D-013", "D-018"], "projects": ["P-003", "P-005", "P-006"],
        "focus": "async Python, caching, queues, delivery semantics, realtime and resilience",
        "days": [
            D("Async Python and the event loop", "coroutine;event loop;await;task", "Write correct async Python."),
            D("Async DB and HTTP clients", "async session;HTTPX;connection pool", "Use async clients safely."),
            D("Cancellation and timeouts", "cancellation;timeout;graceful shutdown", "Handle cancellation and timeouts."),
            D("Redis caching and TTL", "cache;TTL;eviction", "Cache safely with expiry."),
            D("Review and integration - async basics", "async;cache;timeout", "Consolidate async and caching."),
            D("Cache invalidation and stampede protection", "invalidation;stampede;single flight", "Invalidate caches without stampedes."),
            D("Queues and Celery", "queue;worker;task;acknowledgement", "Run background work reliably."),
            D("Retries, backoff and idempotent consumers", "retry;backoff;idempotent consumer", "Consume messages safely under retries."),
            D("RabbitMQ and Kafka concepts", "broker;topic;partition;consumer group", "Explain broker and log-based messaging."),
            D("Outbox/inbox and delivery semantics", "outbox;inbox;at-least-once;exactly-once", "Achieve reliable delivery."),
            D("Review and integration - messaging", "queue;retry;delivery", "Consolidate reliable messaging."),
            D("WebSockets and SSE", "WebSocket;SSE;connection", "Choose a realtime transport."),
            D("Presence, reconnect and delivery guarantees", "presence;reconnect;duplicate delivery", "Handle realtime failure modes."),
            D("CAP, consistency and sagas", "CAP;saga;compensation;eventual consistency", "Reason about distributed consistency."),
            D("Contract compatibility across async consumers", "event schema;compatibility;versioning", "Evolve events without breaking consumers."),
            D("Module gate - reliable distributed workflow", "async;messaging;realtime;resilience", "Demonstrate a reliable distributed workflow at the gate."),
        ],
    },
    {
        "id": "M16", "stage": "D", "name": "Cloud, DevOps and infrastructure engineering",
        "disciplines": ["D-011", "D-012", "D-014"], "projects": ["P-002", "P-004", "P-006", "P-009", "P-010"],
        "focus": "containers, CI/CD, cloud, infrastructure as code, progressive delivery, supply chain and FinOps",
        "days": [
            D("Docker fundamentals", "image;container;Dockerfile;volume", "Containerize an application."),
            D("Docker Compose", "compose;service;network;volume", "Run a local multi-service stack."),
            D("Nginx and reverse proxying", "reverse proxy;upstream;routing;TLS termination", "Front services with a proxy."),
            D("HTTPS and certificate management", "TLS certificate;ACME;HSTS", "Serve traffic over HTTPS."),
            D("CI/CD with GitHub Actions", "pipeline;build;test;deploy", "Automate build, test and deploy."),
            D("Review and integration - containers and CI", "container;compose;CI", "Consolidate the delivery pipeline."),
            D("Secrets management", "secret store;environment variable;rotation", "Manage secrets safely."),
            D("Cloud fundamentals on AWS", "compute;storage;network;IAM", "Explain core cloud building blocks."),
            D("Terraform basics", "provider;resource;state;plan", "Provision infrastructure as code."),
            D("Infrastructure as code modules and state", "module;remote state;drift", "Structure reusable infrastructure."),
            D("Feature flags and progressive delivery", "feature flag;targeting;percentage rollout", "Release progressively."),
            D("Canary rollout and kill switch", "canary;kill switch;rollback", "Control and reverse a rollout."),
            D("Supply-chain security: SBOM and signing", "SBOM;artifact signing;image scanning;provenance", "Secure the build supply chain."),
            D("FinOps: tagging, budgets and unit economics", "tag;budget;allocation;unit cost", "Make cost visible and controllable."),
            D("Review and integration - operations", "flags;security;cost", "Consolidate operational readiness."),
            D("Module gate - deploy, secure and cost-aware", "deployment;supply chain;FinOps", "Demonstrate deployable, secure, cost-aware delivery."),
        ],
    },
    {
        "id": "M17", "stage": "E", "name": "Data engineering and pipeline operations",
        "disciplines": ["D-007", "D-015", "D-018", "D-025"], "projects": ["P-011"],
        "focus": "reliable ingestion, transformation, orchestration, recovery, lineage and monitoring that feeds search and RAG",
        "days": [
            D("Data lifecycle, sources and ownership", "source;ownership;format;permission", "Map data sources and ownership."),
            D("Data contracts and governance", "data contract;schema;stewardship", "Define data contracts before ingestion."),
            D("Batch ingestion from files, APIs and object storage", "batch ingestion;API;object storage;idempotency", "Ingest batch data reliably."),
            D("ETL vs ELT and transformations", "ETL;ELT;transformation;normalization", "Choose and implement a transformation model."),
            D("Validation, schema evolution and quarantine", "validation;schema evolution;quarantine;bad row", "Handle invalid and changing data."),
            D("Review and integration - ingestion", "contract;ingestion;validation", "Consolidate a reliable ingestion slice."),
            D("Idempotency, deduplication and incremental processing", "idempotency;deduplication;incremental;watermark", "Rerun safely and process incrementally."),
            D("Orchestration, scheduling and checkpoints", "orchestration;schedule;checkpoint;dependency", "Orchestrate and checkpoint a pipeline."),
            D("Retries, backfills and failure recovery", "retry;backfill;recovery;partial failure", "Recover from pipeline failures."),
            D("Dead-letter handling and monitoring", "dead letter;alert;freshness;completeness", "Detect and isolate bad data."),
            D("Lineage, provenance and metadata", "lineage;provenance;metadata catalog", "Make data traceable."),
            D("Streaming, event time and late events", "streaming;event time;late event;windowing", "Handle streaming time semantics."),
            D("Build an ingestion pipeline that feeds a knowledge index", "pipeline;index feed;quality report", "Build and operate a pipeline for RAG."),
            D("Module gate - reliable, monitored pipeline", "idempotency;recovery;lineage;monitoring", "Demonstrate a reliable pipeline at the gate."),
        ],
    },
    {
        "id": "M18", "stage": "E", "name": "ML foundations, evaluation and data quality",
        "disciplines": ["D-016", "D-019", "D-021", "D-025"], "projects": ["P-012"],
        "focus": "correct ML setup, evaluation, labeling quality, reproducible experiments and serving foundations",
        "days": [
            D("Features, labels, examples and training vs inference", "feature;label;example;training;inference", "Define an ML task correctly."),
            D("Supervised vs unsupervised; classification vs regression", "supervised;unsupervised;classification;regression", "Match problem type to method."),
            D("Train/validation/test splits and leakage", "split;leakage;reproducibility", "Create valid splits and avoid leakage."),
            D("Baselines and loss intuition", "baseline;loss function;optimization", "Establish a baseline and interpret loss."),
            D("Review and integration - ML setup", "task;split;baseline", "Consolidate the ML experiment setup."),
            D("Overfitting, underfitting and regularization", "overfitting;underfitting;regularization;generalization", "Diagnose and fix generalization gaps."),
            D("Confusion matrix, precision, recall and ROC-AUC", "confusion matrix;precision;recall;ROC AUC", "Evaluate with task-appropriate metrics."),
            D("Thresholds and calibration", "threshold;calibration;operating point", "Choose and justify a threshold."),
            D("Embeddings and similarity", "embedding;cosine similarity;vector space", "Use embeddings and state their limitations."),
            D("Data labeling, guidelines and inter-annotator agreement", "annotation guideline;inter-annotator agreement;label quality", "Design labels and measure agreement."),
            D("Dataset versioning, quality and bias checks", "dataset version;quality check;bias;coverage", "Version and audit datasets."),
            D("Reproducible experiments and model artifacts", "experiment tracking;seed;artifact;model card", "Reproduce an experiment from versioned inputs."),
            D("Model serving and inference foundations", "inference;latency;throughput;API", "Serve a model behind an API."),
            D("Module gate - reproducible ML experiment", "split;metrics;reproducibility;serving", "Demonstrate a reproducible ML experiment at the gate."),
        ],
    },
    {
        "id": "M19", "stage": "E", "name": "Transformer and foundation-model fundamentals",
        "disciplines": ["D-016", "D-019"], "projects": ["P-012", "P-010"],
        "focus": "practical understanding of tokens, embeddings, attention, context and model behavior",
        "days": [
            D("What foundation models are", "foundation model;capability;limitation", "Explain what a foundation model is and is not."),
            D("Tokenization: tokens vs words", "tokenizer;token;vocabulary;byte pair encoding", "Explain tokenization and its cost effects."),
            D("Embeddings and vector representations", "embedding;vector;similarity;dimension", "Explain embeddings and their limits."),
            D("Transformer architecture and self-attention", "transformer;attention;self-attention;layer", "Build an accurate mental model of attention."),
            D("Positional information and context windows", "positional encoding;context window;truncation", "Explain position and context limits."),
            D("Pretraining, post-training and instruction tuning", "pretraining;post-training;instruction tuning;RLHF", "Explain how models are adapted."),
            D("Inference, sampling and decoding parameters", "inference;sampling;temperature;top-p", "Choose decoding parameters deliberately."),
            D("Module gate - model behavior and limitations", "tokens;attention;context;sampling", "Explain model behavior and failure modes at the gate."),
        ],
    },
    {
        "id": "M20", "stage": "E", "name": "Model selection and benchmarking",
        "disciplines": ["D-016", "D-019"], "projects": ["P-012", "P-010"],
        "focus": "choosing models from measured evidence rather than marketing claims",
        "days": [
            D("Model families: hosted, self-hosted and open-weight", "hosted model;self-hosted;open-weight;proprietary", "Compare deployment models."),
            D("Quality, latency, throughput, cost, privacy and reliability", "quality;latency;throughput;cost;privacy", "Compare models on engineering dimensions."),
            D("Structured output, tool calling and context constraints", "structured output;tool calling;context limit", "Check capability fit before choosing."),
            D("Benchmark limitations and task-specific evaluation", "benchmark;contamination;task evaluation", "Critique benchmarks and design task tests."),
            D("Building a reproducible model comparison matrix", "comparison matrix;reproducibility;representative case", "Compare models on the same representative cases."),
            D("Module gate - evidence-based model choice", "benchmark;cost;capability;decision", "Defend a model choice with measured results."),
        ],
    },
    {
        "id": "M21", "stage": "F", "name": "LLM and generative AI engineering",
        "disciplines": ["D-016", "D-018", "D-022"], "projects": ["P-007", "P-008", "P-009"],
        "focus": "direct provider APIs, prompting, structured output, tools, streaming, early evaluation, cost and safety",
        "days": [
            D("Direct provider APIs and message structures", "provider API;message;role;token", "Call a model API directly."),
            D("Prompt engineering fundamentals", "instruction;few-shot;output format", "Write clear, testable prompts."),
            D("Structured outputs and JSON schema validation", "structured output;JSON schema;validation", "Get reliable structured output."),
            D("Tool and function calling", "tool schema;function call;argument validation", "Let a model call validated tools."),
            D("Streaming responses", "streaming;chunk;time to first token", "Stream responses to users."),
            D("Review and integration - LLM basics", "prompt;structure;tools;streaming", "Consolidate direct model integration."),
            D("Context construction and token budgeting", "context;token budget;truncation;relevance", "Build context deliberately."),
            D("Error handling, retries and rate limits", "rate limit;retry;backoff;provider error", "Handle provider failures gracefully."),
            D("Cost and latency measurement", "cost per request;latency;token accounting", "Measure cost and latency."),
            D("Provider abstraction basics", "adapter;interface;provider swap", "Isolate provider specifics."),
            D("Early LLM evaluation: test cases and a golden dataset", "golden dataset;test case;expected behavior", "Start evaluation with the first LLM work."),
            D("Exact-match, rule-based and structured evaluation", "exact match;rule-based check;schema validation", "Apply deterministic evaluation where valid."),
            D("Semantic and model-as-judge evaluation", "semantic similarity;model judge;judge bias", "Use semantic evaluation with stated limits."),
            D("Hallucination and factuality checks", "hallucination;factuality;groundedness", "Detect unsupported claims."),
            D("Evaluation datasets and versioning", "eval dataset;versioning;reproducibility", "Version evaluation data."),
            D("Review and integration - evaluation basics", "golden set;metrics;regression", "Consolidate early evaluation."),
            D("Prompt injection and untrusted input handling", "prompt injection;trust boundary;sanitization", "Defend against prompt injection."),
            D("AI gateway basics: routing, fallback and budgets", "gateway;routing;fallback;budget", "Add basic routing and budgets."),
            D("Building a small evaluated LLM application", "application;baseline;evaluation;regression", "Build and measure a small LLM app."),
            D("Module gate - evaluated LLM application", "evaluation;cost;safety;reliability", "Demonstrate an evaluated LLM app at the gate."),
        ],
    },
    {
        "id": "M22", "stage": "F", "name": "Context and harness engineering",
        "disciplines": ["D-018", "D-020", "D-022"], "projects": ["P-008", "P-009"],
        "focus": "context, state, tools and deterministic execution boundaries before complex agents",
        "days": [
            D("Prompt vs context vs harness vs agent orchestration", "prompt;context;harness;orchestration", "Distinguish the layers around a model call."),
            D("Context selection and prioritization", "context selection;relevance;ranking", "Select the most useful context."),
            D("Context-window management and token budgets", "context window;token budget;summarization", "Manage context within limits."),
            D("Conversation state and memory design", "state;short-term memory;long-term memory", "Design memory with limits."),
            D("System/developer instructions and structured outputs", "system instruction;constraint;structured output", "Encode durable instructions safely."),
            D("Review and integration - harness basics", "context;state;instructions", "Consolidate harness design."),
            D("Tool definitions, tool results and execution boundaries", "tool schema;tool result;execution boundary", "Bound tool execution."),
            D("Agent execution loops, step limits and checkpointing", "agent loop;step limit;checkpoint;recovery", "Build deterministic, bounded loops."),
        ],
    },
    {
        "id": "M23", "stage": "G", "name": "RAG and retrieval engineering",
        "disciplines": ["D-007", "D-018", "D-025"], "projects": ["P-007", "P-009"],
        "focus": "ingestion, chunking, embeddings, vector and hybrid retrieval, reranking, citations and security",
        "days": [
            D("Document ingestion and parsing", "ingestion;parser;metadata", "Ingest documents into a pipeline."),
            D("OCR and extraction", "OCR;extraction;layout;confidence", "Extract text from scanned documents."),
            D("Chunking strategies", "chunk;overlap;boundary;metadata", "Choose chunking by task and evidence."),
            D("Embedding generation", "embedding model;batch;normalization", "Generate and store embeddings."),
            D("pgvector and vector storage", "pgvector;index;distance metric;ANN", "Store and query vectors in PostgreSQL."),
            D("Review and integration - ingestion and vectors", "parsing;chunking;embeddings", "Consolidate the RAG ingestion slice."),
            D("Metadata filtering and permission-aware retrieval", "metadata filter;permission;access control", "Retrieve only authorized content."),
            D("Semantic search", "semantic search;similarity;query embedding", "Implement semantic retrieval."),
            D("Keyword and full-text search", "full-text search;tsvector;ranking", "Implement keyword retrieval."),
            D("Hybrid search", "hybrid;fusion;reciprocal rank", "Combine semantic and keyword retrieval."),
            D("Reranking", "reranker;cross-encoder;top-k", "Rerank candidates effectively."),
            D("Context construction for RAG", "context window;citation;passage", "Assemble retrieved context for the model."),
            D("Citations and provenance", "citation;source id;provenance", "Ground answers in traceable sources."),
            D("RAG security and deletion propagation", "prompt injection;deletion;index update", "Secure RAG and propagate deletion."),
            D("Building an end-to-end RAG system", "pipeline;retrieval;generation;evaluation", "Build a complete RAG system."),
            D("Module gate - grounded, permission-aware RAG", "retrieval;permissions;citations", "Demonstrate a grounded RAG system at the gate."),
        ],
    },
    {
        "id": "M24", "stage": "G", "name": "Retrieval and answer evaluation",
        "disciplines": ["D-016", "D-018", "D-025"], "projects": ["P-007", "P-009"],
        "focus": "measuring retrieval quality separately from generated-answer quality with a reproducible dataset",
        "days": [
            D("Building a retrieval evaluation dataset", "eval dataset;query;document;relevance", "Build a representative retrieval dataset."),
            D("Relevance judgments and ground truth", "relevance judgment;ground truth;annotation", "Create defensible relevance labels."),
            D("Precision@k and recall@k", "precision at k;recall at k;k", "Compute and interpret precision and recall at k."),
            D("Mean Reciprocal Rank", "MRR;rank;reciprocal rank", "Measure ranking quality."),
            D("Normalized Discounted Cumulative Gain", "NDCG;gain;discount;ideal ranking", "Compute NDCG correctly."),
            D("Retrieval failure analysis and strategy comparison", "failure analysis;chunking comparison;embedding comparison", "Diagnose retrieval failures and compare strategies."),
            D("Answer evaluation vs retrieval evaluation and regression tests", "answer quality;retrieval quality;regression test", "Separate answer and retrieval evaluation."),
            D("Module gate - retrieval evaluation report", "metrics;failure analysis;regression", "Present a retrieval evaluation report at the gate."),
        ],
    },
    {
        "id": "M25", "stage": "G", "name": "Agents, MCP and human-in-the-loop",
        "disciplines": ["D-020", "D-022", "D-023", "D-024"], "projects": ["P-008", "P-009"],
        "focus": "bounded workflows, tool safety, MCP, approval, evaluation and red teaming",
        "days": [
            D("Workflow vs agent design", "workflow;agent;determinism;autonomy", "Choose a workflow unless an agent is justified."),
            D("Bounded tools and schemas", "tool schema;least privilege;validation", "Give the model only safe capabilities."),
            D("Agent state and memory", "state;memory;checkpoint", "Persist and bound agent state."),
            D("Planning and verification", "planning;verification;critique", "Verify plans and outputs."),
            D("Human-in-the-loop approval and escalation", "approval;escalation;audit", "Pause consequential actions for review."),
            D("Review and integration - agent basics", "tools;state;approval", "Consolidate a bounded agent workflow."),
            D("MCP: host, client, server, tools and resources", "MCP host;MCP client;MCP server;resource", "Explain the MCP architecture."),
            D("MCP transport, lifecycle and authorization", "transport;lifecycle;authorization;trust boundary", "Secure an MCP integration."),
            D("Implementing a safe MCP server", "MCP server;schema;permission", "Implement a safe MCP server."),
            D("Multi-agent orchestration only when justified", "multi-agent;supervisor;subtask", "Use multiple agents only when they win."),
            D("Agent evaluation and trace-based debugging", "agent evaluation;trace;task success", "Evaluate and debug agent behavior."),
            D("Red-teaming prompt injection and unsafe tool use", "prompt injection;unsafe tool;red team", "Red-team the tool-using system."),
            D("Review and integration - MCP and safety", "MCP;approval;red team", "Consolidate agent safety."),
            D("Module gate - bounded, approved agent workflow", "workflow;MCP;approval;evaluation", "Demonstrate a safe agent workflow at the gate."),
        ],
    },
    {
        "id": "M26", "stage": "H", "name": "Fine-tuning, PEFT and model adaptation",
        "disciplines": ["D-016", "D-019", "D-021"], "projects": ["P-012", "P-010"],
        "focus": "deciding between prompting, retrieval and fine-tuning, then adapting reproducibly",
        "days": [
            D("When to fine-tune vs prompt vs RAG", "prompting;RAG;fine-tuning;decision", "Compare adaptation strategies against a baseline."),
            D("Training data preparation and dataset quality", "training data;quality;label;split", "Prepare high-quality training data."),
            D("LoRA and parameter-efficient fine-tuning", "LoRA;adapter;rank;PEFT", "Apply parameter-efficient fine-tuning."),
            D("Splits and overfitting in adaptation", "validation split;overfitting;early stopping", "Avoid overfitting during adaptation."),
            D("Evaluating before and after adaptation", "baseline;after-evaluation;regression", "Measure adaptation against a baseline."),
            D("Reproducible experiments and model versioning", "seed;config;model version;registry", "Reproduce and version an adaptation run."),
            D("Cost, infrastructure and deployment implications", "training cost;infrastructure;deployment", "Weigh cost and deployment impact."),
            D("Module gate - adaptation decision report", "decision;evaluation;reproducibility", "Defend an adaptation decision at the gate."),
        ],
    },
    {
        "id": "M27", "stage": "H", "name": "Multimodal AI engineering",
        "disciplines": ["D-016", "D-018", "D-019"], "projects": ["P-009", "P-010"],
        "focus": "practical image, document, audio and video handling with evaluation, privacy and cost",
        "days": [
            D("Text and image inputs with vision models", "multimodal;image input;vision model", "Send and validate image inputs."),
            D("Image understanding and visual question answering", "visual question answering;caption;bounding box", "Build a visual question-answering feature."),
            D("Document and image interpretation", "OCR;document understanding;layout", "Interpret structured documents."),
            D("Audio input and speech recognition", "speech-to-text;audio format;transcription", "Handle audio input safely."),
            D("Text-to-speech and audio output", "text-to-speech;voice;audio output", "Produce audio output."),
            D("Video understanding fundamentals", "video;frame sampling;temporal understanding", "Explain and prototype video understanding."),
            D("File handling, validation, privacy and cost", "file validation;privacy;cost;latency", "Handle multimodal files safely."),
            D("Module gate - evaluated multimodal feature", "multimodal;evaluation;privacy", "Demonstrate an evaluated multimodal feature at the gate."),
        ],
    },
    {
        "id": "M28", "stage": "H", "name": "Inference optimization and model serving",
        "disciplines": ["D-014", "D-019"], "projects": ["P-010", "P-012"],
        "focus": "measuring and improving latency, throughput, memory and cost without harming quality",
        "days": [
            D("Latency, throughput and time to first token", "latency;throughput;time to first token", "Measure inference performance."),
            D("Tokens per second and measurement", "tokens per second;benchmark;percentile", "Measure generation speed correctly."),
            D("Batching and concurrency", "batching;concurrency;queueing", "Improve throughput with batching."),
            D("Streaming and caching", "streaming;prompt cache;response cache", "Use streaming and caching appropriately."),
            D("Prompt and context reduction", "prompt compression;context reduction;token budget", "Reduce cost without losing quality."),
            D("Review and integration - performance basics", "latency;batching;caching", "Consolidate inference measurement."),
            D("Quantization fundamentals", "quantization;precision;accuracy trade-off", "Explain quantization trade-offs."),
            D("Memory, GPU and KV-cache fundamentals", "memory;GPU;KV cache;batch size", "Reason about memory constraints."),
            D("Serving configurations and load testing", "serving config;load test;autoscaling", "Load-test a serving configuration."),
            D("Cost per request and per successful task", "cost per request;cost per task;success rate", "Measure unit economics of inference."),
            D("Quality-performance trade-offs and regression prevention", "trade-off;quality regression;benchmark suite", "Guard quality while optimizing."),
            D("Module gate - measured inference optimization", "measurement;optimization;trade-off", "Present measured inference optimization at the gate."),
        ],
    },
    {
        "id": "M29", "stage": "H", "name": "AI gateways and model routing",
        "disciplines": ["D-014", "D-019", "D-023"], "projects": ["P-009", "P-010"],
        "focus": "provider abstraction, routing, fallback, budgets, observability and avoiding lock-in",
        "days": [
            D("Why an AI gateway is needed", "gateway;abstraction;central control", "Explain the gateway problem."),
            D("Provider abstraction and unified model interface", "adapter;unified interface;provider", "Abstract providers behind one interface."),
            D("Configuration, keys and secret management", "config;secret;key rotation", "Manage provider configuration and keys."),
            D("Model routing by task, cost, latency and capability", "routing;task;cost;latency", "Route requests by measured criteria."),
            D("Fallback, retries, timeouts and circuit breakers", "fallback;retry;timeout;circuit breaker", "Handle provider failure."),
            D("Rate limits, budgets and usage tracking", "rate limit;budget;usage;quota", "Enforce limits and track usage."),
            D("Observability and avoiding provider lock-in", "observability;lock-in;portability", "Observe routing and stay portable."),
            D("Module gate - operational AI gateway", "gateway;routing;fallback;observability", "Demonstrate an operational gateway at the gate."),
        ],
    },
    {
        "id": "M30", "stage": "H", "name": "Production AI: evaluation, observability, governance and MLOps",
        "disciplines": ["D-017", "D-018", "D-021", "D-023", "D-024"], "projects": ["P-007", "P-008", "P-009", "P-010"],
        "focus": "CI evaluation gates, tracing, red teaming, governance, provenance, MLOps and release control",
        "days": [
            D("Offline evaluation and CI evaluation gates", "offline eval;CI gate;threshold", "Gate releases on measured evaluation."),
            D("Regression testing and dataset versioning", "regression test;dataset version;flaky eval", "Prevent evaluation regressions."),
            D("AI observability and tracing across model, retrieval and tools", "trace;span;OpenTelemetry;AI observability", "Trace an AI request end to end."),
            D("Logging tokens, latency, cost and errors", "token log;cost log;error log;privacy", "Log AI telemetry without leaking data."),
            D("AI red teaming and safety testing", "red team;prompt injection;data leakage;unsafe tool", "Run a structured red-team suite."),
            D("Review and integration - evaluation and tracing", "eval gate;trace;red team", "Consolidate production evaluation."),
            D("AI governance and risk assessment", "intended use;risk register;accountability", "Produce an AI risk assessment."),
            D("Provenance: model, prompt and source versions", "provenance;model version;source version;audit", "Make AI outputs traceable."),
            D("MLOps lifecycle: registry, deployment, drift and rollback", "model registry;drift;rollback;MLOps", "Operate a model lifecycle."),
            D("Monitoring and incident response", "monitoring;alert;incident;escalation", "Detect and respond to AI incidents."),
            D("Privacy and compliance in AI systems", "data protection;retention;audit;compliance", "Apply privacy controls to AI."),
            D("Human oversight and escalation policy", "oversight;escalation;approval;audit", "Define human oversight."),
            D("Release gates and rollback drills", "release gate;rollback;re-evaluation", "Exercise a release and rollback."),
            D("Module gate - governed production AI release", "evaluation;tracing;governance;MLOps", "Demonstrate a governed AI release at the gate."),
        ],
    },
    {
        "id": "M31", "stage": "H", "name": "User feedback and continuous improvement",
        "disciplines": ["D-017", "D-020", "D-025"], "projects": ["P-009", "P-010"],
        "focus": "turning explicit and implicit feedback into datasets, evaluation updates and product improvement",
        "days": [
            D("Explicit vs implicit feedback", "explicit feedback;implicit feedback;signal", "Collect and interpret feedback."),
            D("Thumbs up/down, corrections and structured feedback", "rating;correction;structured feedback", "Capture useful structured feedback."),
            D("Feedback quality, bias, privacy and consent", "bias;consent;privacy;label noise", "Handle feedback responsibly."),
            D("Turning feedback into datasets and evaluation updates", "dataset creation;labeling;eval update", "Convert feedback into evaluation data."),
            D("Closing the loop: prompt, model, retrieval and product improvement", "improvement loop;regression;release", "Close the loop from production to development."),
            D("Module gate - implemented feedback loop", "feedback;dataset;regression;improvement", "Demonstrate a working feedback loop at the gate."),
        ],
    },
    {
        "id": "M32", "stage": "I", "name": "Advanced system design and enterprise architecture",
        "disciplines": ["D-007", "D-008", "D-013", "D-014", "D-017"], "projects": ["P-004", "P-005", "P-009", "P-010"],
        "focus": "capacity, reliability, multi-tenancy, governance and system design trade-offs at scale",
        "days": [
            D("Capacity and availability", "capacity;availability;SLO;error budget", "Reason about capacity and availability."),
            D("Multi-tenancy and isolation at scale", "tenant;isolation;RLS;noisy neighbor", "Design tenant isolation."),
            D("Replicas, partitioning and sharding", "replica;partition;sharding;hot spot", "Scale data deliberately."),
            D("CQRS and event-driven patterns", "CQRS;event sourcing;projection", "Apply CQRS where justified."),
            D("Review and integration - scaling", "capacity;tenancy;partitioning", "Consolidate scaling decisions."),
            D("Disaster recovery and RPO/RTO", "DR;RPO;RTO;restore drill", "Plan and test disaster recovery."),
            D("Chaos engineering and game days", "chaos;fault injection;blast radius;abort", "Run controlled failure experiments."),
            D("FinOps and capacity trade-offs", "cost;capacity;forecast;optimization", "Balance cost and capacity."),
            D("Data governance operating model", "ownership;policy;audit;lineage", "Define a governance operating model."),
            D("Privacy-by-design and AI risk ownership", "privacy by design;risk owner;control", "Assign AI risk ownership."),
            D("Architecture review and ADRs at scale", "architecture review;ADR;trade-off", "Review architecture with evidence."),
            D("Module gate - system design defense", "capacity;reliability;governance;cost", "Defend a system design at the gate."),
        ],
    },
    {
        "id": "M33", "stage": "I", "name": "Capstone and professional engineering assessment",
        "disciplines": [d[0] for d in DISCIPLINES], "projects": ["P-002", "P-004", "P-007", "P-009", "P-010"],
        "focus": "integrating product, data, AI, security, reliability, cost and communication into one defended product",
        "days": [
            D("Capstone discovery and requirements", "discovery;requirement;success metric", "Define a capstone problem and success metrics."),
            D("Architecture, data and threat model", "architecture;data model;threat model", "Design architecture, data and threats."),
            D("Core vertical slice", "vertical slice;end-to-end;working software", "Build a working vertical slice."),
            D("Validation, authorization and tests", "validation;authorization;testing", "Add validation, authorization and tests."),
            D("Data and AI capability with evaluation", "evaluation;AI capability;data", "Add an evaluated data/AI capability."),
            D("Background work and realtime where justified", "background job;realtime;justification", "Add async work only where justified."),
            D("Containerize and deploy through CI/CD", "container;CI/CD;deployment", "Deploy through CI/CD."),
            D("Observability, SLOs and runbook", "observability;SLO;runbook", "Add observability and a runbook."),
            D("Security, load and failure tests", "security test;load test;failure test", "Test security, load and failure."),
            D("Cost model and FinOps review", "cost model;FinOps;unit economics", "Produce a cost model."),
            D("Documentation and demo", "documentation;demo;communication", "Document and demonstrate the product."),
            D("Defense and unseen change", "defense;unseen change;trade-off", "Defend the design and implement an unseen change."),
        ],
    },
]

# Sequencing constraints that the validator enforces. Each is
# (earlier day, later day, reason). Day IDs are resolved at build time.
SEQUENCING: list[dict[str, str]] = [
    {"module_before": "M05", "module_after": "M12", "reason": "Product discovery and requirements precede professional API/architecture claims."},
    {"module_before": "M09", "module_after": "M10", "reason": "JavaScript/TypeScript precede React/Next.js."},
    {"module_before": "M10", "module_after": "M11", "reason": "SQL and transactions precede ORM/ORM-dependent work."},
    {"module_before": "M11", "module_after": "M14", "reason": "API/database fundamentals precede advanced database internals."},
    {"module_before": "M17", "module_after": "M23", "reason": "Data pipeline operations precede RAG that depends on ingestion."},
    {"module_before": "M18", "module_after": "M20", "reason": "ML fundamentals precede model selection and benchmarking."},
    {"module_before": "M19", "module_after": "M21", "reason": "Transformer/foundation-model fundamentals precede LLM API engineering."},
    {"module_before": "M21", "module_after": "M25", "reason": "Direct LLM APIs and early evaluation precede complex agents."},
    {"module_before": "M22", "module_after": "M25", "reason": "Context and harness engineering precede agent orchestration."},
    {"module_before": "M24", "module_after": "M30", "reason": "Retrieval evaluation precedes production RAG quality claims."},
    {"module_before": "M26", "module_after": "M30", "reason": "Fine-tuning decision criteria precede production adaptation."},
    {"module_before": "M28", "module_after": "M30", "reason": "Measured inference optimization precedes production AI operations."},
    {"module_before": "M16", "module_after": "M32", "reason": "Docker precedes Kubernetes-tier infrastructure discussions."},
    {"module_before": "M12", "module_after": "M32", "reason": "Modular monolith and boundaries precede distributed scaling design."},
]


# ---------------------------------------------------------------------------
# Build model
# ---------------------------------------------------------------------------

def _slug_ids() -> tuple[dict[str, str], dict[str, str]]:
    disc_names = dict(DISCIPLINES)
    proj_names = {p["id"]: p["name"] for p in PROJECTS}
    return disc_names, proj_names


def build_model() -> dict[str, Any]:
    modules: list[dict[str, Any]] = []
    day_counter = 0
    for index, module in enumerate(MODULES, start=1):
        start = day_counter + 1
        days = module["days"]
        built_days: list[dict[str, Any]] = []
        for local_index, day in enumerate(days):
            day_counter += 1
            day_id = f"DAY-{day_counter:03d}"
            lab_id = f"LAB-{day_counter:03d}"
            assessment_id = f"A-{index:03d}"
            title_lower = day["title"].lower()
            if title_lower.startswith("module gate") or "defense" in title_lower:
                lesson_type = "assessment"
            elif "review and integration" in title_lower:
                lesson_type = "review"
            elif local_index == 0:
                lesson_type = "introduction"
            else:
                lesson_type = "practice" if local_index % 2 else "introduction"
            built_days.append({
                "day_id": day_id,
                "global_index": day_counter,
                "title": day["title"],
                "concepts": day["concepts"],
                "objective": day["objective"] or f"Understand and apply {day['title'].lower()}.",
                "lab_id": lab_id,
                "assessment_id": assessment_id,
                "lesson_type": lesson_type,
                "module_id": module["id"],
                "module_name": module["name"],
                "stage": module["stage"],
                "stage_name": STAGES[module["stage"]],
                "disciplines": module["disciplines"],
                "projects": module["projects"],
                "module_number": index,
                "local_index": local_index,
                "module_day_count": len(days),
            })
        modules.append({
            **module,
            "number": index,
            "start_day": f"DAY-{start:03d}",
            "end_day": f"DAY-{day_counter:03d}",
            "day_count": len(days),
            "days_built": built_days,
            "assessment_id": f"A-{index:03d}",
            "assessment_title": f"Module gate: {module['name']}",
        })

    all_days = [d for m in modules for d in m["days_built"]]
    total_days = len(all_days)
    model = {
        "schema_version": SCHEMA_VERSION,
        "stages": STAGES,
        "disciplines": [{"id": i, "name": n} for i, n in DISCIPLINES],
        "projects": PROJECTS,
        "new_topics": NEW_TOPICS,
        "modules": modules,
        "days": all_days,
        "total_days": total_days,
        "total_hours": total_days * FOCUSED_HOURS_PER_DAY,
        "focused_hours_per_day": FOCUSED_HOURS_PER_DAY,
        "module_count": len(modules),
        "project_count": len(PROJECTS),
        "discipline_count": len(DISCIPLINES),
        "new_topic_count": len(NEW_TOPICS),
    }
    model["sequencing"] = [
        {
            "before_day": _module_day(modules, s["module_before"], 0),
            "after_day": _module_day(modules, s["module_after"], 0),
            "reason": s["reason"],
        }
        for s in SEQUENCING
    ]
    return model


def _module_day(modules: list[dict[str, Any]], module_id: str, offset: int) -> str:
    for m in modules:
        if m["id"] == module_id:
            return m["days_built"][offset]["day_id"]
    raise KeyError(module_id)


def _module(modules: list[dict[str, Any]], module_id: str) -> dict[str, Any]:
    for m in modules:
        if m["id"] == module_id:
            return m
    raise KeyError(module_id)


def _build_context(day: dict[str, Any]) -> str:
    primary = day["projects"][0] if day["projects"] else "P-001"
    return f"{primary} - {day['stage_name']} stage; module {day['module_id']}"


def _project_application(day: dict[str, Any]) -> str:
    primary = day["projects"][0] if day["projects"] else "P-001"
    milestone = f"{primary}:M-{day['module_number']:02d}"
    return f"Apply '{day['title']}' in {milestone} ({primary})."


def _recall(day: dict[str, Any]) -> str:
    concepts = day["concepts"]
    c0 = concepts[0] if concepts else day["title"]
    c1 = concepts[1] if len(concepts) > 1 else c0
    return f"Explain {c0} from memory. | Compare {c0} with {c1}. | Name one failure mode of {c0}."


def _outcomes(day: dict[str, Any]) -> str:
    concepts = day["concepts"] or [day["title"]]
    c0 = concepts[0]
    c1 = concepts[1] if len(concepts) > 1 else c0
    parts = [
        f"Explain {c0} in plain language and state where it is used",
        f"Apply {c1} in a small, correct implementation",
        f"Complete the guided build: {day['lab_id']}: {day['title']}",
        f"Diagnose failures in the testing task for {day['title']}",
    ]
    return " | ".join(parts)


def _practical(day: dict[str, Any]) -> str:
    return f"{day['lab_id']}: {day['title']} in a controlled exercise."


def _independent(day: dict[str, Any]) -> str:
    return f"Extend '{day['title']}' with a changed requirement and justify the trade-off."


def _testing(day: dict[str, Any]) -> str:
    return f"Test normal, boundary and failure cases for '{day['title']}'."


def _integration_checkpoint(day: dict[str, Any]) -> str:
    primary = day["projects"][0] if day["projects"] else "P-001"
    return f"Commit the '{day['title']}' exercise with tests passing and note where it was used in {primary}."


def _failure_experiment(day: dict[str, Any]) -> str:
    c0 = day["concepts"][0] if day["concepts"] else day["title"]
    return f"Deliberately break {c0} with invalid input or a missing dependency, observe the failure, then fix and record it."


# ---------------------------------------------------------------------------
# Writers
# ---------------------------------------------------------------------------

def write_registry(root: Path, model: dict[str, Any]) -> None:
    registry = {
        "schema_version": model["schema_version"],
        "description": "Canonical IDs and counts for the integrated Full-Stack AI Engineer curriculum. No separate extension pathway exists. Generated by tools/generate_curriculum_plan.py; do not hand-edit day ranges.",
        "curriculum_status": "planning",
        "counts": {
            "total_days": model["total_days"],
            "hours": model["total_hours"],
            "focused_hours_per_day": model["focused_hours_per_day"],
            "modules": model["module_count"],
            "projects": model["project_count"],
            "disciplines": model["discipline_count"],
            "mandatory_ai_topics": model["new_topic_count"],
        },
        "stages": model["stages"],
        "modules": [
            {
                "id": m["id"],
                "number": m["number"],
                "stage": m["stage"],
                "name": m["name"],
                "days": m["day_count"],
                "start_day": m["start_day"],
                "end_day": m["end_day"],
                "disciplines": m["disciplines"],
                "projects": m["projects"],
                "assessment_id": m["assessment_id"],
            }
            for m in model["modules"]
        ],
        "disciplines": model["disciplines"],
        "projects": [
            {
                "id": p["id"],
                "name": p["name"],
                "sequence": p["sequence"],
                "prerequisites": p["prerequisites"],
                "stage": p["stage"],
            }
            for p in model["projects"]
        ],
        "mandatory_ai_topics": [
            {
                "id": t["id"],
                "name": t["name"],
                "primary_module": t["module"],
                "primary_project": t["project"],
                "rationale": t["rationale"],
            }
            for t in model["new_topics"]
        ],
        "sequencing_constraints": model["sequencing"],
        "notes": {
            "generator": "tools/generate_curriculum_plan.py",
            "source_decisions": "reference/SOURCE-DECISIONS.md",
            "lesson_template": "agent-spec/LESSON-TEMPLATE.md",
            "project_template": "agent-spec/PROJECT-TEMPLATE.md",
            "traceability_dir": "reference/",
        },
    }
    _write_json(root / "reference" / "curriculum-registry.json", registry)


def write_day_map(root: Path, model: dict[str, Any]) -> None:
    columns = [
        "day_id", "stage", "module_id", "module_name", "title",
        "learning_objective", "learning_outcomes", "prerequisite_day_ids",
        "mandatory_discipline_ids", "new_topic_ids", "concepts_introduced",
        "concepts_revisited", "practical_activity", "independent_challenge",
        "testing_activity", "assessment_id", "project_ids", "project_milestone",
        "build_context", "project_application", "transfer_from", "transfer_to",
        "recall_prompts", "integration_checkpoint", "failure_experiment",
        "study_hours", "lesson_type",
    ]
    rows = []
    for day in model["days"]:
        prev_id = model["days"][day["global_index"] - 2]["day_id"] if day["global_index"] > 1 else ""
        next_id = model["days"][day["global_index"]]["day_id"] if day["global_index"] < model["total_days"] else ""
        transfer_from = prev_id or "Entry point: no earlier build; this day establishes the baseline the rest of the curriculum carries forward."
        transfer_to = next_id or "Exit point: the governance, operations and capstone evidence now feed your portfolio and production practice."
        new_topic_ids = [t["id"] for t in model["new_topics"]
                         if t["module"] == day["module_id"]
                         and t["offset"] <= day["local_index"] < t["offset"] + 3]
        primary = day["projects"][0] if day["projects"] else "P-001"
        rows.append({
            "day_id": day["day_id"],
            "stage": day["stage"],
            "module_id": day["module_id"],
            "module_name": day["module_name"],
            "title": day["title"],
            "learning_objective": day["objective"],
            "learning_outcomes": _outcomes(day),
            "prerequisite_day_ids": prev_id,
            "mandatory_discipline_ids": ";".join(day["disciplines"]),
            "new_topic_ids": ";".join(new_topic_ids),
            "concepts_introduced": ";".join(day["concepts"]),
            "concepts_revisited": ";".join(prev_concepts(model, day)),
            "practical_activity": _practical(day),
            "independent_challenge": _independent(day),
            "testing_activity": _testing(day),
            "assessment_id": day["assessment_id"],
            "project_ids": ";".join(day["projects"]),
            "project_milestone": f"{primary}:M-{day['module_number']:02d}",
            "build_context": _build_context(day),
            "project_application": _project_application(day),
            "transfer_from": transfer_from,
            "transfer_to": transfer_to,
            "recall_prompts": _recall(day),
            "integration_checkpoint": _integration_checkpoint(day),
            "failure_experiment": _failure_experiment(day),
            "study_hours": FOCUSED_HOURS_PER_DAY,
            "lesson_type": day["lesson_type"],
        })
    _write_csv(root / "reference" / "DAY-MAP.csv", columns, rows)


def prev_concepts(model: dict[str, Any], day: dict[str, Any]) -> list[str]:
    if day["global_index"] <= 1:
        return []
    previous = model["days"][day["global_index"] - 2]
    if previous["module_id"] != day["module_id"]:
        return previous["concepts"][-3:]
    return previous["concepts"][:3]


def write_module_allocation(root: Path, model: dict[str, Any]) -> None:
    columns = ["module_id", "module_number", "stage", "module_name", "day_count",
               "start_day", "end_day", "primary_disciplines", "primary_projects"]
    rows = []
    for m in model["modules"]:
        rows.append({
            "module_id": m["id"],
            "module_number": m["number"],
            "stage": m["stage"],
            "module_name": m["name"],
            "day_count": m["day_count"],
            "start_day": m["start_day"],
            "end_day": m["end_day"],
            "primary_disciplines": ";".join(m["disciplines"]),
            "primary_projects": ";".join(m["projects"]),
        })
    rows.append({
        "module_id": "TOTAL",
        "module_number": "",
        "stage": "",
        "module_name": "All modules",
        "day_count": model["total_days"],
        "start_day": "DAY-001",
        "end_day": f"DAY-{model['total_days']:03d}",
        "primary_disciplines": "D-001..D-025",
        "primary_projects": "P-001..P-012",
    })
    _write_csv(root / "reference" / "MODULE-ALLOCATION.csv", columns, rows)


def write_index(root: Path, model: dict[str, Any]) -> None:
    lines: list[str] = []
    lines.append("# Full-Stack AI Engineer - Integrated Curriculum Index")
    lines.append("")
    lines.append("> **Status:** authoritative planning index. One continuous, integrated study")
    lines.append("> journey with no separate extension pathway. It defines every study day's")
    lines.append("> purpose, prerequisites, practical work, transfer to the next build, assessment")
    lines.append("> and project connection. Generated by `tools/generate_curriculum_plan.py`.")
    lines.append("")
    lines.append("Machine-readable companions: `reference/DAY-MAP.csv`, `reference/MODULE-ALLOCATION.csv`,")
    lines.append("`reference/SOURCE-AUDIT.md`, `reference/topic-traceability.csv`, `reference/new-topics-traceability.csv`,")
    lines.append("`reference/project-traceability.csv` and `reference/requirement-traceability.csv`.")
    lines.append("")
    lines.append("## Non-negotiable counts")
    lines.append("")
    lines.append("| Requirement | Value |")
    lines.append("|---|---:|")
    lines.append(f"| Total study days | {model['total_days']} |")
    lines.append(f"| Focused hours | {model['total_hours']:,} |")
    lines.append(f"| Focused hours per day (baseline) | {model['focused_hours_per_day']} |")
    lines.append(f"| Modules | {model['module_count']} |")
    lines.append(f"| Portfolio projects | {model['project_count']} |")
    lines.append(f"| Mandatory disciplines | {model['discipline_count']} |")
    lines.append(f"| Mandatory AI engineering topics | {model['new_topic_count']} |")
    lines.append("")
    lines.append("There is **no** 300-day core plus 30-day extension. The previous extension")
    lines.append("objectives were merged into the integrated sequence, and the eleven mandatory")
    lines.append("AI engineering topics are first-class modules. Day count is sized to fit the")
    lines.append("required prerequisites, practice and assessment without compression.")
    lines.append("")
    lines.append("## Nine-stage progression")
    lines.append("")
    lines.append("| Stage | Name |")
    lines.append("|---|---|")
    for key, name in model["stages"].items():
        lines.append(f"| {key} | {name} |")
    lines.append("")
    lines.append("## Five-hour daily model")
    lines.append("")
    lines.append("| Segment | Minutes | Focus |")
    lines.append("|---|---:|---|")
    lines.append("| Problem and concept learning | 45 | Why the concept exists and what problem it solves |")
    lines.append("| Guided implementation | 90 | Build a small working example |")
    lines.append("| Independent challenge | 75 | Apply without copying |")
    lines.append("| Testing and debugging | 45 | Edge cases, failures, fixes |")
    lines.append("| Notes and active recall | 30 | Explain from memory |")
    lines.append("| Git checkpoint | 15 | Commit and record the next step |")
    lines.append("| **Total** | **300** | |")
    lines.append("")
    lines.append("Every sixth study day is integration/revision; module-end days are gates.")
    lines.append("")
    lines.append("## Module allocation")
    lines.append("")
    lines.append("| Module | Stage | Name | Days | Day range |")
    lines.append("|---|---|---|---:|---|")
    for m in model["modules"]:
        lines.append(f"| {m['id']} | {m['stage']} | {m['name']} | {m['day_count']} | {m['start_day']}-{m['end_day']} |")
    lines.append(f"| **Total** | | | **{model['total_days']}** | DAY-001-DAY-{model['total_days']:03d} |")
    lines.append("")
    lines.append("## Project sequence (prerequisite ordered)")
    lines.append("")
    lines.append("Project numbers are stable IDs, not delivery order. Delivery order follows")
    lines.append("prerequisites, with the data pipeline (P-011) before dependent RAG (P-007) and")
    lines.append("the ML/inference service (P-012) before the production AI platform (P-010).")
    lines.append("")
    lines.append("| Seq | Project | Name | Prerequisites | Stage |")
    lines.append("|---:|---|---|---|---|")
    for p in sorted(model["projects"], key=lambda x: x["sequence"]):
        prereq = ", ".join(p["prerequisites"]) or "-"
        lines.append(f"| {p['sequence']} | {p['id']} | {p['name']} | {prereq} | {p['stage']} |")
    lines.append("")
    lines.append("## Mandatory AI engineering topics")
    lines.append("")
    lines.append("| ID | Topic | First taught | Primary project |")
    lines.append("|---|---|---|---|")
    module_by_id = {m["id"]: m for m in model["modules"]}
    for t in model["new_topics"]:
        first_day = module_by_id[t["module"]]["days_built"][t["offset"]]["day_id"]
        lines.append(f"| {t['id']} | {t['name']} | {first_day} ({t['module']}) | {t['project']} |")
    lines.append("")
    lines.append("## Day index")
    lines.append("")
    current_stage = None
    for m in model["modules"]:
        if m["stage"] != current_stage:
            current_stage = m["stage"]
            lines.append(f"### Stage {current_stage} - {model['stages'][current_stage]}")
            lines.append("")
        lines.append(f"#### {m['id']} - {m['name']} ({m['day_count']} days, {m['start_day']}-{m['end_day']})")
        lines.append("")
        for day in m["days_built"]:
            prev_id = model["days"][day["global_index"] - 2]["day_id"] if day["global_index"] > 1 else ""
            next_id = model["days"][day["global_index"]]["day_id"] if day["global_index"] < model["total_days"] else ""
            lines.append(f"#### {day['day_id']} - {day['title']}")
            lines.append("")
            lines.append(f"- **Stage:** {day['stage']} - {day['stage_name']}")
            lines.append(f"- **Module:** {m['id']} - {m['name']}")
            lines.append(f"- **Main learning objective:** {day['objective']}")
            lines.append(f"- **Specific learning outcomes:** {_outcomes(day)}")
            lines.append(f"- **Prerequisites:** {prev_id or 'none'}")
            lines.append(f"- **Mandatory disciplines:** {', '.join(day['disciplines'])}")
            new_topics = [t['id'] for t in model['new_topics'] if t['module'] == day['module_id'] and t['offset'] <= day['local_index'] < t['offset'] + 3]
            lines.append(f"- **Mandatory AI topics:** {', '.join(new_topics) or 'none'}")
            lines.append(f"- **Concepts introduced:** {', '.join(day['concepts'])}")
            lines.append(f"- **Concepts revisited:** {', '.join(prev_concepts(model, day)) or 'none'}")
            lines.append(f"- **Practical implementation:** {_practical(day)}")
            lines.append(f"- **Independent challenge:** {_independent(day)}")
            lines.append(f"- **Testing/debugging:** {_testing(day)}")
            lines.append(f"- **Assessment evidence:** {day['assessment_id']}")
            lines.append(f"- **Related project(s):** {', '.join(day['projects'])}")
            lines.append(f"- **Project milestone:** {day['projects'][0]}:M-{day['module_number']:02d}" if day['projects'] else "- **Project milestone:** -")
            lines.append(f"- **Focused study hours:** {FOCUSED_HOURS_PER_DAY}")
            lines.append(f"- **Lesson type:** {day['lesson_type']}")
            lines.append("")
            lines.append("**Transfer to the Next Build**")
            lines.append("")
            lines.append(f"- **Build context:** {_build_context(day)}")
            lines.append(f"- **Project application:** {_project_application(day)}")
            lines.append(f"- **Transfer from:** {prev_id or 'none'}")
            lines.append(f"- **Transfer to:** {next_id or 'capstone defense'}")
            lines.append(f"- **Recall prompts:** {_recall(day)}")
            lines.append(f"- **Integration checkpoint:** {_integration_checkpoint(day)}")
            lines.append(f"- **Failure experiment:** {_failure_experiment(day)}")
            lines.append("")
    lines.append("## Sequencing constraints (checked)")
    lines.append("")
    for s in model["sequencing"]:
        lines.append(f"- {s['before_day']} precedes {s['after_day']}: {s['reason']}")
    lines.append("")
    lines.append("## Transfer requirement")
    lines.append("")
    lines.append("Every lesson must contain a **Transfer to the Next Build** section and the")
    lines.append("machine-readable transfer fields in its front matter. A lesson is not complete")
    lines.append("until the learner can name the project/milestone where the concept is applied and")
    lines.append("the expected failure mode they will defend against.")
    lines.append("")
    _write_text(root / "CURRICULUM-INDEX.md", "\n".join(lines) + "\n")


def write_topic_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["discipline_id", "discipline_name", "lesson_ids", "practical_ids",
               "assessment_ids", "project_ids", "first_mention", "first_introduction",
               "first_guided_practice", "first_independent_practice",
               "first_project_application", "first_assessment", "later_reinforcement", "notes"]
    rows = []
    for disc_id, disc_name in DISCIPLINES:
        teaching_modules = [m for m in model["modules"] if disc_id in m["disciplines"]]
        lesson_ids = [d["day_id"] for m in teaching_modules for d in m["days_built"]]
        practical_ids = [d["lab_id"] for m in teaching_modules for d in m["days_built"]]
        assessment_ids = sorted({m["assessment_id"] for m in teaching_modules})
        project_ids = sorted({p for m in teaching_modules for p in m["projects"]})
        first = teaching_modules[0]
        first_days = first["days_built"]
        rows.append({
            "discipline_id": disc_id,
            "discipline_name": disc_name,
            "lesson_ids": ";".join(lesson_ids),
            "practical_ids": ";".join(practical_ids),
            "assessment_ids": ";".join(assessment_ids),
            "project_ids": ";".join(project_ids),
            "first_mention": first_days[0]["day_id"],
            "first_introduction": first_days[0]["day_id"],
            "first_guided_practice": first_days[min(1, len(first_days) - 1)]["day_id"],
            "first_independent_practice": first_days[min(2, len(first_days) - 1)]["day_id"],
            "first_project_application": f"{first['projects'][0]}:{first['id']}",
            "first_assessment": first["assessment_id"],
            "later_reinforcement": ";".join(m["id"] for m in teaching_modules[1:]) or "-",
            "notes": f"First introduction {first_days[0]['day_id']}; taught across {len(teaching_modules)} module(s); {len(assessment_ids)} assessment reference(s).",
        })
    _write_csv(root / "reference" / "topic-traceability.csv", columns, rows)


def write_new_topic_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["topic_id", "topic_name", "module_id", "first_mention", "first_introduction",
               "first_guided_practice", "first_independent_practice",
               "first_project_application", "first_assessment", "reinforcement_modules", "rationale"]
    rows = []
    by_id = {m["id"]: m for m in model["modules"]}
    for t in model["new_topics"]:
        m = by_id[t["module"]]
        days = m["days_built"]
        off = t["offset"]
        rows.append({
            "topic_id": t["id"],
            "topic_name": t["name"],
            "module_id": t["module"],
            "first_mention": days[min(off, len(days) - 1)]["day_id"],
            "first_introduction": days[min(off, len(days) - 1)]["day_id"],
            "first_guided_practice": days[min(off + 1, len(days) - 1)]["day_id"],
            "first_independent_practice": days[min(off + 2, len(days) - 1)]["day_id"],
            "first_project_application": f"{t['project']}:{m['id']}",
            "first_assessment": m["assessment_id"],
            "reinforcement_modules": ";".join(t["reinforce"]),
            "rationale": t["rationale"],
        })
    _write_csv(root / "reference" / "new-topics-traceability.csv", columns, rows)


def write_project_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["project_id", "project_name", "sequence", "prerequisites", "stage",
               "source_modules", "related_days", "milestones", "disciplines",
               "assessment_ids", "status"]
    rows = []
    for p in sorted(model["projects"], key=lambda x: x["sequence"]):
        modules = [m for m in model["modules"] if p["id"] in m["projects"]]
        related_days = [d["day_id"] for m in modules for d in m["days_built"]]
        disciplines = sorted({disc for m in modules for disc in m["disciplines"]})
        assessment_ids = sorted({m["assessment_id"] for m in modules})
        rows.append({
            "project_id": p["id"],
            "project_name": p["name"],
            "sequence": p["sequence"],
            "prerequisites": ";".join(p["prerequisites"]) or "-",
            "stage": p["stage"],
            "source_modules": ";".join(m["id"] for m in modules),
            "related_days": ";".join(related_days),
            "milestones": ";".join(f"{p['id']}:M-{m['number']:02d}" for m in modules),
            "disciplines": ";".join(disciplines),
            "assessment_ids": ";".join(assessment_ids),
            "status": "PLANNED",
        })
    _write_csv(root / "reference" / "project-traceability.csv", columns, rows)


def write_requirement_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["requirement_id", "source_document", "source_section", "curriculum_requirement",
               "discipline_ids", "lesson_ids", "practical_ids", "assessment_ids",
               "project_ids", "ambiguity", "status"]
    rows = []
    rid = 0
    for m in model["modules"]:
        rid += 1
        rows.append({
            "requirement_id": f"REQ-{rid:03d}",
            "source_document": "MASTER-CURRICULUM.md",
            "source_section": f"{m['id']} - {m['name']}",
            "curriculum_requirement": m["name"],
            "discipline_ids": ";".join(m["disciplines"]),
            "lesson_ids": ";".join(d["day_id"] for d in m["days_built"]),
            "practical_ids": ";".join(d["lab_id"] for d in m["days_built"]),
            "assessment_ids": m["assessment_id"],
            "project_ids": ";".join(m["projects"]),
            "ambiguity": "",
            "status": "PLANNED",
        })
    for t in model["new_topics"]:
        rid += 1
        m = _module(model["modules"], t["module"])
        rows.append({
            "requirement_id": f"REQ-{rid:03d}",
            "source_document": "MASTER-CURRICULUM.md",
            "source_section": f"Mandatory AI topic {t['id']}",
            "curriculum_requirement": t["name"],
            "discipline_ids": ";".join(m["disciplines"]),
            "lesson_ids": ";".join(d["day_id"] for d in m["days_built"]),
            "practical_ids": ";".join(d["lab_id"] for d in m["days_built"]),
            "assessment_ids": m["assessment_id"],
            "project_ids": t["project"],
            "ambiguity": "",
            "status": "PLANNED",
        })
    for p in sorted(model["projects"], key=lambda x: x["sequence"]):
        rid += 1
        m = _module(model["modules"], p["modules"][0])
        rows.append({
            "requirement_id": f"REQ-{rid:03d}",
            "source_document": "PROJECT-MAP.md",
            "source_section": f"{p['id']} - {p['name']}",
            "curriculum_requirement": p["name"],
            "discipline_ids": ";".join(m["disciplines"]),
            "lesson_ids": ";".join(d["day_id"] for d in m["days_built"]),
            "practical_ids": ";".join(d["lab_id"] for d in m["days_built"]),
            "assessment_ids": m["assessment_id"],
            "project_ids": p["id"],
            "ambiguity": "",
            "status": "PLANNED",
        })
    for s in model["sequencing"]:
        rid += 1
        rows.append({
            "requirement_id": f"REQ-{rid:03d}",
            "source_document": "CONCEPT-DEPENDENCY-MAP.md",
            "source_section": "Sequencing constraint",
            "curriculum_requirement": s["reason"],
            "discipline_ids": "",
            "lesson_ids": f"{s['before_day']};{s['after_day']}",
            "practical_ids": "",
            "assessment_ids": "",
            "project_ids": "",
            "ambiguity": "",
            "status": "PLANNED",
        })
    _write_csv(root / "reference" / "requirement-traceability.csv", columns, rows)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def _write_json(path: Path, data: Any) -> None:
    _write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def _write_csv(path: Path, columns: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def write_all(root: Path) -> dict[str, Any]:
    model = build_model()
    write_registry(root, model)
    write_day_map(root, model)
    write_module_allocation(root, model)
    write_index(root, model)
    write_topic_traceability(root, model)
    write_new_topic_traceability(root, model)
    write_project_traceability(root, model)
    write_requirement_traceability(root, model)
    return model


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate integrated curriculum planning artifacts.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--check", action="store_true", help="Build in memory and print a summary; write nothing.")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    model = build_model()
    if args.check:
        print(f"modules={model['module_count']} days={model['total_days']} hours={model['total_hours']} "
              f"projects={model['project_count']} disciplines={model['discipline_count']} topics={model['new_topic_count']}")
        return 0
    write_all(root)
    print(f"Wrote integrated plan: modules={model['module_count']} days={model['total_days']} "
          f"hours={model['total_hours']} projects={model['project_count']} "
          f"disciplines={model['discipline_count']} topics={model['new_topic_count']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
