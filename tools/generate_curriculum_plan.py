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

# Revision of the authoritative source documents that this planning model was
# reviewed against. Kept as a literal so generation stays deterministic (a live
# `git rev-parse` would make every commit dirty the generated artifacts).
SOURCE_REVISION = "7866f8d6ecc03de6948cc4c08017714f38cf37af"

# Operational agent-specification documents are part of the audit scope. They
# govern how lessons/projects are authored, not curriculum scope, so they carry
# no day mappings.
AGENT_SPEC_SOURCES: list[tuple[str, str]] = [
    ("AGENT-01", "agent-spec/README.md"),
    ("AGENT-02", "agent-spec/SOURCE-OF-TRUTH.md"),
    ("AGENT-03", "agent-spec/COURSE-GENERATION-SPEC.md"),
    ("AGENT-04", "agent-spec/GENERATION-WORKFLOW.md"),
    ("AGENT-05", "agent-spec/LESSON-TEMPLATE.md"),
    ("AGENT-06", "agent-spec/PROJECT-GENERATION-SPEC.md"),
    ("AGENT-07", "agent-spec/PROJECT-TEMPLATE.md"),
    ("AGENT-08", "agent-spec/QUALITY-GATES.md"),
    ("AGENT-09", "agent-spec/OUTPUT-MANIFEST.md"),
    ("AGENT-10", "agent-spec/SOURCE-AUDIT-TEMPLATE.md"),
]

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

# Eleven mandatory AI engineering topics. Day-level anchors are explicit:
# (module, local_index) pairs. `mention` may precede `intro` (a topic can be
# named before it is properly taught). `guided` and `independent` must not
# precede `intro`; `assessment` and every `reinforce` module must follow it.
# These anchors are the single source of truth for new-topics traceability.
NEW_TOPICS: list[dict[str, Any]] = [
    {"id": "AT-01", "name": "Transformer and foundation-model fundamentals",
     "module": "M19", "project": "P-012", "milestone": "P-012:M-02",
     "mention": ("M19", 0), "intro": ("M19", 0), "guided": ("M19", 3),
     "independent": ("M19", 6), "assessment": "M19", "reinforce": [("M20", 3), ("M21", 8), ("M26", 2)],
     "rationale": "Practical model understanding before selection and adaptation."},
    {"id": "AT-02", "name": "Model selection and benchmarking",
     "module": "M20", "project": "P-012", "milestone": "P-012:M-03",
     "mention": ("M20", 0), "intro": ("M20", 0), "guided": ("M21", 11),
     "independent": ("M21", 18), "assessment": "M21", "reinforce": [("M28", 9), ("M29", 3)],
     "rationale": "Fundamentals precede the empirical comparison; the reproducible comparison runs after direct API access and a golden set exist."},
    {"id": "AT-03", "name": "Fine-tuning and PEFT",
     "module": "M26", "project": "P-012", "milestone": "P-012:M-04",
     "mention": ("M26", 0), "intro": ("M26", 0), "guided": ("M26", 2),
     "independent": ("M26", 4), "assessment": "M26", "reinforce": [("M28", 6), ("M30", 8)],
     "rationale": "Adapt only after comparing prompting, retrieval and fine-tuning."},
    {"id": "AT-04", "name": "Retrieval evaluation",
     "module": "M24", "project": "P-007", "milestone": "P-007:M-03",
     "mention": ("M24", 0), "intro": ("M24", 0), "guided": ("M24", 2),
     "independent": ("M24", 5), "assessment": "M24", "reinforce": [("M30", 0)],
     "rationale": "Measure retrieval quality separately from generated-answer quality."},
    {"id": "AT-05", "name": "Early LLM evaluation",
     "module": "M21", "project": "P-009", "milestone": "P-009:M-01",
     "mention": ("M21", 0), "intro": ("M21", 1), "guided": ("M21", 2),
     "independent": ("M21", 12), "assessment": "M21", "reinforce": [("M24", 0), ("M30", 0), ("M31", 3)],
     "rationale": "Evaluation begins in the immediate follow-up to the first direct LLM call."},
    {"id": "AT-06", "name": "Multimodal engineering",
     "module": "M27", "project": "P-009", "milestone": "P-009:M-06",
     "mention": ("M27", 0), "intro": ("M27", 0), "guided": ("M27", 1),
     "independent": ("M27", 6), "assessment": "M27", "reinforce": [("M28", 3)],
     "rationale": "Practical image, document, audio and video handling with evaluation."},
    {"id": "AT-07", "name": "Inference optimization",
     "module": "M28", "project": "P-010", "milestone": "P-010:M-01",
     "mention": ("M28", 0), "intro": ("M28", 0), "guided": ("M28", 2),
     "independent": ("M28", 10), "assessment": "M28", "reinforce": [("M29", 5), ("M30", 9)],
     "rationale": "Measured latency, throughput, memory and cost trade-offs."},
    {"id": "AT-08", "name": "AI gateways and model routing",
     "module": "M29", "project": "P-010", "milestone": "P-010:M-02",
     "mention": ("M29", 0), "intro": ("M29", 0), "guided": ("M29", 3),
     "independent": ("M29", 4), "assessment": "M29", "reinforce": [("M30", 2)],
     "rationale": "Provider abstraction, routing, fallback and budgets after direct provider experience."},
    {"id": "AT-09", "name": "Data pipeline operations",
     "module": "M17", "project": "P-011", "milestone": "P-011:M-01",
     "mention": ("M17", 0), "intro": ("M17", 0), "guided": ("M17", 2),
     "independent": ("M17", 6), "assessment": "M17", "reinforce": [("M23", 0), ("M24", 0)],
     "rationale": "Reliable, monitored pipelines before dependent RAG."},
    {"id": "AT-10", "name": "Context and harness engineering",
     "module": "M22", "project": "P-008", "milestone": "P-008:M-02",
     "mention": ("M22", 0), "intro": ("M22", 0), "guided": ("M22", 6),
     "independent": ("M22", 7), "assessment": "M22", "reinforce": [("M25", 6), ("M30", 2)],
     "rationale": "Context, state and tool boundaries before complex agents."},
    {"id": "AT-11", "name": "User feedback and continuous improvement",
     "module": "M31", "project": "P-009", "milestone": "P-009:M-09",
     "mention": ("M31", 0), "intro": ("M31", 0), "guided": ("M31", 3),
     "independent": ("M31", 4), "assessment": "M31", "reinforce": [("M33", 4)],
     "rationale": "Turn production feedback into controlled improvement."},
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
    {"id": "P-005", "name": "Banking Ledger Simulator", "sequence": 4, "prerequisites": ["P-001", "P-002"],
     "stage": "C", "focus": "Accounting correctness, double-entry ledger, immutable records and reconciliation.",
     "modules": ["M10", "M11", "M14", "M32"]},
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


# ---------------------------------------------------------------------------
# Explicit day-level educational model
# ---------------------------------------------------------------------------
# Module prerequisite graph. A module's first teaching day depends on the
# entry day of each prerequisite module. Projects and concepts are *not*
# inherited automatically; this graph is the authored dependency model.
MODULE_PREREQS: dict[str, list[str]] = {
    "M01": [], "M02": ["M01"], "M03": ["M02"], "M04": ["M03"],
    "M05": ["M01"], "M06": ["M01"], "M07": ["M06"], "M08": ["M07"],
    "M09": ["M08"], "M10": ["M03", "M05"], "M11": ["M06", "M10"],
    "M12": ["M11"], "M13": ["M11"], "M14": ["M11"], "M15": ["M11"],
    "M16": ["M11", "M13"], "M17": ["M03", "M10"], "M18": ["M02", "M17"],
    "M19": ["M18"], "M20": ["M19"], "M21": ["M19"], "M22": ["M21"],
    "M23": ["M17", "M21"], "M24": ["M23"], "M25": ["M21", "M22"],
    "M26": ["M20", "M24"], "M27": ["M19", "M21"], "M28": ["M18", "M26"],
    "M29": ["M28"], "M30": ["M24", "M26", "M28", "M29"], "M31": ["M30"],
    "M32": ["M12", "M16", "M30"], "M33": ["M32"],
}

# Day-level discipline assignment. Key = module id, value maps a local day
# index to a comma-separated spec. Every day that genuinely teaches a
# discipline is listed here; days not listed teach no mandatory discipline.
# A token is:
#   D-0xx  taught (the first taught day is the introduction; later taught
#          days are practice; gate days also assess)
#   ~D-0xx mentioned only (may precede a proper introduction)
#   *D-0xx assessed (implies taught)
# This prevents a module's whole discipline list from being copied onto
# every one of its days.
MODULE_DISCIPLINE_DAYS: dict[str, dict[int, str]] = {
    "M01": {3: "D-012", 4: "D-012", 5: "~D-001", 6: "D-012", 7: "*D-012"},
    "M02": {7: "D-003", 8: "D-003", 9: "D-016", 10: "D-003,D-016", 11: "*D-003,*D-016"},
    "M03": {1: "D-005", 15: "D-005", 16: "D-012", 17: "D-002", 18: "D-002,D-012",
            19: "D-002,D-012", 20: "*D-002,*D-012"},
    "M04": {10: "D-002", 11: "*D-002"},
    "M05": {0: "D-001", 1: "D-001", 2: "D-001", 3: "D-001", 4: "D-001,D-002",
            5: "D-001,D-002", 6: "D-001", 7: "D-001", 8: "D-002", 9: "D-002",
            10: "D-001", 11: "*D-001,*D-002"},
    "M06": {0: "D-006", 1: "D-006", 2: "D-006", 3: "D-006", 4: "D-006",
            5: "D-006", 6: "D-006", 7: "*D-006"},
    "M07": {0: "D-004", 1: "D-004", 2: "D-006", 3: "D-006", 4: "D-004,D-006",
            5: "D-004", 6: "D-004", 7: "D-005", 8: "D-005", 9: "D-004",
            10: "D-004,D-005", 11: "*D-004,*D-005"},
    "M08": {0: "D-006", 1: "D-006", 2: "D-006", 3: "D-006", 4: "D-006",
            5: "D-006", 6: "D-006", 7: "D-006", 8: "D-006", 10: "D-006",
            11: "D-005", 12: "D-004", 13: "D-006", 14: "D-006",
            15: "D-004,D-005,D-006", 16: "D-006", 17: "*D-004,*D-005,*D-006"},
    "M09": {0: "D-006", 1: "D-006", 2: "D-006", 3: "D-006", 5: "D-004",
            6: "D-004", 7: "D-005", 8: "D-005", 9: "D-005", 10: "D-006",
            11: "D-005,D-006", 12: "D-006", 13: "D-004,D-006", 14: "D-004",
            15: "D-004", 16: "D-006", 17: "D-006", 18: "D-006", 19: "D-006",
            20: "D-004,D-006", 21: "D-006", 22: "*D-004,*D-005,*D-006"},
    "M10": {0: "D-007", 1: "D-007", 2: "D-007", 3: "D-007", 4: "D-007",
            6: "D-007", 7: "D-007", 8: "D-007", 9: "D-007", 10: "D-002,D-007",
            11: "D-003,D-007", 12: "D-007", 13: "D-007,D-008",
            14: "D-002,D-007,D-008", 15: "D-007", 16: "D-007,D-008",
            17: "*D-002,*D-003,*D-007,*D-008"},
    "M11": {0: "D-009", 1: "D-009", 2: "D-009", 3: "D-009", 4: "D-009",
            6: "D-009", 7: "D-009", 8: "D-009", 9: "D-009", 10: "D-009",
            11: "D-009", 12: "D-008", 13: "D-008", 14: "D-008,D-009",
            15: "D-003", 16: "D-008", 17: "D-009", 18: "D-008", 20: "D-009",
            21: "*D-003,*D-008,*D-009"},
    "M12": {0: "D-002", 1: "D-002", 2: "D-009", 3: "D-009", 4: "D-009",
            7: "D-002", 8: "D-002", 9: "D-002", 10: "D-001", 11: "D-009",
            12: "D-009", 13: "*D-001,*D-002,*D-009"},
    "M13": {6: "D-010", 7: "D-010", 8: "D-008", 9: "D-008", 10: "D-008",
            11: "D-008", 12: "D-012", 13: "*D-008,*D-010,*D-012"},
    "M14": {0: "D-007", 1: "D-007", 2: "D-007", 3: "D-007", 11: "D-007,D-018",
            12: "D-003,D-007", 13: "D-008", 14: "D-007",
            15: "*D-003,*D-007,*D-008"},
    "M15": {6: "D-013", 7: "D-013", 8: "D-013", 9: "D-013", 10: "D-013",
            11: "D-013", 12: "D-013", 13: "D-013", 14: "D-010,D-013",
            15: "*D-010,*D-013"},
    "M16": {0: "D-012", 1: "D-012", 2: "D-012", 3: "D-012", 4: "D-012",
            5: "D-012", 6: "D-012", 7: "D-014", 8: "D-012,D-014", 9: "D-014",
            10: "D-011", 11: "D-011,D-013", 12: "D-012", 13: "D-014",
            14: "D-011,D-014", 15: "*D-011,*D-012,*D-014"},
    "M17": {0: "D-007,D-015", 1: "D-007,D-015", 2: "D-015", 3: "D-015",
            4: "D-015,D-025", 5: "D-007,D-015", 6: "D-015", 7: "D-015",
            8: "D-015", 9: "D-015,~D-025", 10: "D-015,D-018", 11: "D-015",
            12: "D-015,D-018,~D-025", 13: "*D-007,*D-015,*D-018"},
    "M18": {0: "D-016", 1: "D-016", 2: "D-016", 3: "D-016", 5: "D-016",
            6: "D-016", 7: "D-016", 8: "D-016", 9: "D-025", 10: "D-025",
            11: "D-021", 12: "D-019,D-021", 13: "*D-016,*D-019,*D-021,*D-025"},
    "M19": {0: "D-016", 1: "D-016", 2: "D-016", 3: "D-016", 4: "D-016",
            5: "D-016", 6: "D-016,D-019", 7: "*D-016,*D-019"},
    "M20": {0: "D-016", 1: "D-016,D-014", 2: "D-016", 3: "D-016", 4: "D-016",
            5: "*D-014,*D-016"},
    "M21": {1: "D-016,D-025", 2: "D-016", 9: "D-016", 10: "D-014",
            11: "D-014,D-016", 12: "D-016", 13: "D-016", 14: "D-018",
            15: "D-016,D-018", 16: "D-024", 17: "D-014,D-023", 18: "D-016",
            19: "*D-014,*D-016,*D-018"},
    "M22": {0: "D-020", 1: "D-020", 2: "D-020", 3: "D-020", 4: "D-018",
            6: "D-020", 7: "D-020"},
    "M23": {0: "D-015", 1: "D-015", 2: "D-015", 3: "D-015", 4: "D-015",
            5: "D-015", 6: "D-007", 7: "D-007", 8: "D-007", 9: "D-007",
            10: "D-007", 11: "D-018", 12: "D-018", 13: "D-018", 14: "D-018",
            15: "*D-007,*D-015,*D-018"},
    "M24": {0: "D-016,D-025", 1: "D-025", 2: "D-016", 3: "D-016", 4: "D-016",
            5: "D-016", 6: "D-016,D-018", 7: "*D-016,*D-018,*D-025"},
    "M25": {0: "D-020", 1: "D-020", 2: "D-020", 3: "D-020", 4: "D-020",
            5: "D-020", 6: "D-022", 7: "D-022", 8: "D-022", 9: "D-022",
            10: "D-023", 11: "D-023,D-024", 12: "D-020,D-023,D-024",
            13: "*D-020,*D-022,*D-023,*D-024"},
    "M26": {0: "D-016", 1: "D-025", 2: "D-019", 3: "D-016", 4: "D-016",
            5: "D-021", 6: "D-019,D-021", 7: "*D-016,*D-019,*D-021,*D-025"},
    "M27": {0: "D-016", 1: "D-016", 2: "D-016", 3: "D-016", 4: "D-016",
            5: "D-016", 6: "D-018,D-019", 7: "*D-016,*D-018,*D-019"},
    "M28": {0: "D-019", 1: "D-019", 2: "D-019", 3: "D-019", 4: "D-019",
            5: "D-019", 6: "D-019", 7: "D-019", 8: "D-019", 9: "D-014,D-019",
            10: "D-014,D-019", 11: "*D-014,*D-019"},
    "M29": {0: "D-019", 1: "D-019", 2: "D-019", 3: "D-019", 4: "D-019",
            5: "D-014,D-019", 6: "D-023", 7: "*D-014,*D-019,*D-023"},
    "M30": {0: "D-016", 1: "D-025", 2: "D-023", 3: "D-023", 4: "D-024",
            5: "D-023,D-024", 6: "D-017", 7: "D-018", 8: "D-021", 9: "D-023",
            10: "D-008", 11: "D-017,D-020", 12: "D-017",
            13: "*D-017,*D-018,*D-021,*D-023,*D-024"},
    "M31": {0: "D-020", 1: "D-020", 2: "D-017,D-025", 3: "D-025",
            4: "D-020,D-025", 5: "*D-017,*D-020,*D-025"},
    "M32": {0: "D-014", 1: "D-008", 2: "D-007", 3: "D-013", 4: "D-013",
            5: "D-013", 6: "D-013", 7: "D-014", 8: "D-007", 9: "D-008,D-017",
            10: "D-017", 11: "*D-007,*D-008,*D-013,*D-014,*D-017"},
    "M33": {0: "D-001", 1: "D-002,D-007,D-008", 2: "D-009", 3: "D-008,D-009,D-010",
            4: "D-015,D-016,D-025", 5: "D-011,D-013", 6: "D-012,D-014",
            7: "D-021,D-023", 8: "D-013,D-020,D-024", 9: "D-014", 10: "D-001",
            11: "D-017"},
}

# Explicit lesson-type source. One entry per day, in day order. The generator
# never infers instructional purpose from the day index.
MODULE_LESSON_TYPES: dict[str, list[str]] = {
    "M01": ["introduction", "practice", "practice", "introduction", "introduction", "introduction", "practice", "assessment"],
    "M02": ["introduction", "practice", "practice", "practice", "practice", "review", "introduction", "practice", "introduction", "introduction", "review", "assessment"],
    "M03": ["introduction", "practice", "practice", "practice", "review", "introduction", "practice", "introduction", "practice", "practice", "review", "introduction", "practice", "practice", "practice", "practice", "introduction", "introduction", "practice", "review", "assessment"],
    "M04": ["introduction", "practice", "introduction", "practice", "review", "introduction", "introduction", "practice", "introduction", "practice", "integration", "assessment"],
    "M05": ["introduction", "practice", "practice", "practice", "practice", "review", "introduction", "practice", "introduction", "practice", "integration", "assessment"],
    "M06": ["introduction", "practice", "practice", "practice", "integration", "review", "introduction", "assessment"],
    "M07": ["introduction", "practice", "introduction", "practice", "practice", "introduction", "practice", "introduction", "practice", "practice", "review", "assessment"],
    "M08": ["introduction", "practice", "practice", "introduction", "review", "introduction", "practice", "introduction", "introduction", "review", "practice", "practice", "practice", "practice", "integration", "review", "practice", "assessment"],
    "M09": ["introduction", "practice", "practice", "practice", "review", "practice", "practice", "introduction", "practice", "practice", "introduction", "review", "practice", "practice", "practice", "practice", "introduction", "practice", "practice", "integration", "practice", "practice", "assessment"],
    "M10": ["introduction", "practice", "practice", "practice", "practice", "review", "practice", "introduction", "practice", "introduction", "introduction", "introduction", "introduction", "practice", "review", "integration", "practice", "assessment"],
    "M11": ["introduction", "practice", "practice", "introduction", "practice", "review", "introduction", "practice", "practice", "practice", "introduction", "practice", "introduction", "practice", "review", "integration", "practice", "practice", "practice", "practice", "integration", "assessment"],
    "M12": ["introduction", "practice", "introduction", "practice", "practice", "review", "practice", "practice", "introduction", "practice", "integration", "review", "practice", "assessment"],
    "M13": ["introduction", "practice", "practice", "practice", "practice", "review", "introduction", "practice", "introduction", "practice", "introduction", "integration", "practice", "assessment"],
    "M14": ["introduction", "practice", "introduction", "practice", "review", "introduction", "practice", "practice", "practice", "review", "introduction", "practice", "integration", "practice", "practice", "assessment"],
    "M15": ["introduction", "practice", "practice", "introduction", "review", "practice", "introduction", "practice", "practice", "introduction", "review", "introduction", "practice", "practice", "integration", "assessment"],
    "M16": ["introduction", "practice", "practice", "practice", "introduction", "review", "practice", "introduction", "practice", "practice", "introduction", "practice", "introduction", "introduction", "review", "assessment"],
    "M17": ["introduction", "practice", "practice", "practice", "practice", "review", "introduction", "practice", "practice", "practice", "introduction", "practice", "integration", "assessment"],
    "M18": ["introduction", "practice", "practice", "practice", "review", "introduction", "practice", "practice", "introduction", "introduction", "practice", "practice", "practice", "assessment"],
    "M19": ["introduction", "practice", "practice", "introduction", "practice", "introduction", "practice", "assessment"],
    "M20": ["introduction", "practice", "practice", "practice", "integration", "assessment"],
    "M21": ["introduction", "introduction", "practice", "practice", "practice", "practice", "practice", "review", "introduction", "practice", "practice", "integration", "introduction", "practice", "practice", "review", "practice", "practice", "integration", "assessment"],
    "M22": ["introduction", "practice", "practice", "introduction", "practice", "review", "introduction", "practice"],
    "M23": ["introduction", "practice", "introduction", "practice", "introduction", "review", "introduction", "practice", "practice", "practice", "introduction", "practice", "introduction", "integration", "integration", "assessment"],
    "M24": ["introduction", "practice", "introduction", "practice", "introduction", "practice", "integration", "assessment"],
    "M25": ["introduction", "practice", "practice", "practice", "introduction", "review", "introduction", "practice", "introduction", "practice", "introduction", "practice", "review", "assessment"],
    "M26": ["introduction", "practice", "introduction", "practice", "integration", "practice", "practice", "assessment"],
    "M27": ["introduction", "practice", "practice", "introduction", "practice", "introduction", "integration", "assessment"],
    "M28": ["introduction", "practice", "practice", "practice", "practice", "review", "introduction", "practice", "practice", "integration", "practice", "assessment"],
    "M29": ["introduction", "practice", "practice", "introduction", "practice", "practice", "integration", "assessment"],
    "M30": ["introduction", "practice", "introduction", "practice", "introduction", "review", "introduction", "practice", "introduction", "practice", "practice", "integration", "practice", "assessment"],
    "M31": ["introduction", "practice", "practice", "introduction", "integration", "assessment"],
    "M32": ["introduction", "practice", "practice", "introduction", "review", "practice", "introduction", "practice", "practice", "practice", "integration", "assessment"],
    "M33": ["introduction", "practice", "integration", "practice", "integration", "practice", "practice", "practice", "integration", "practice", "integration", "assessment"],
}

# Real project milestones. Each milestone owns a contiguous local day range in
# one module, so a day references a milestone only when the milestone genuinely
# builds there. `phase` records the learning / engineering / production-minded
# pass. Milestone IDs are stable.
PROJECT_MILESTONES: list[dict[str, Any]] = [
    {"id": "P-001:M-01", "project": "P-001", "name": "Finance logic and decimal money", "phase": "learning", "module": "M02", "start": 0, "end": 11, "prerequisites": [], "disciplines": ["D-003", "D-016"], "deliverable": "CLI finance logic with decimal money and summary math", "acceptance": "Totals are correct; money never uses binary float; boundary tests pass"},
    {"id": "P-001:M-02", "project": "P-001", "name": "Tested Python module", "phase": "engineering", "module": "M03", "start": 0, "end": 20, "prerequisites": ["P-001:M-01"], "disciplines": ["D-002", "D-012"], "deliverable": "Validated, tested, packaged Python module", "acceptance": "pytest covers business rules; package installs from lockfile"},
    {"id": "P-001:M-03", "project": "P-001", "name": "Persistence and documentation", "phase": "production", "kind": "completion", "module": "M04", "start": 0, "end": 11, "prerequisites": ["P-001:M-02"], "disciplines": ["D-002"], "deliverable": "Persistence, import/export and documented data structures", "acceptance": "Round-trip import/export preserves data; README explains structures"},
    {"id": "P-002:M-01", "project": "P-002", "name": "Product brief and domain model", "phase": "learning", "module": "M05", "start": 0, "end": 11, "prerequisites": ["P-001:M-03"], "disciplines": ["D-001", "D-002"], "deliverable": "Brief, requirements and domain model", "acceptance": "Every prioritized requirement maps to an acceptance test"},
    {"id": "P-002:M-02", "project": "P-002", "name": "Accessible localized storefront", "phase": "engineering", "module": "M07", "start": 0, "end": 11, "prerequisites": ["P-002:M-01"], "disciplines": ["D-004", "D-005", "D-006"], "deliverable": "Semantic, accessible, localized storefront", "acceptance": "Keyboard and screen-reader checks pass; locale formats verified"},
    {"id": "P-002:M-03", "project": "P-002", "name": "React storefront journey", "phase": "engineering", "module": "M09", "start": 0, "end": 15, "prerequisites": ["P-002:M-02"], "disciplines": ["D-004", "D-005", "D-006"], "deliverable": "React storefront with data fetching and E2E journey", "acceptance": "Playwright browse-to-order journey passes"},
    {"id": "P-002:M-04", "project": "P-002", "name": "Commerce schema", "phase": "engineering", "module": "M10", "start": 15, "end": 17, "prerequisites": ["P-002:M-01"], "disciplines": ["D-007"], "deliverable": "Commerce schema with price snapshots and constraints", "acceptance": "Price snapshots and inventory constraints enforced in SQL"},
    {"id": "P-002:M-05", "project": "P-002", "name": "Order and catalog APIs", "phase": "engineering", "module": "M11", "start": 0, "end": 21, "prerequisites": ["P-002:M-04"], "disciplines": ["D-009"], "deliverable": "FastAPI catalog and order APIs", "acceptance": "Idempotent order creation; stable error schema"},
    {"id": "P-002:M-06", "project": "P-002", "name": "Published contracts", "phase": "production", "module": "M12", "start": 0, "end": 13, "prerequisites": ["P-002:M-05"], "disciplines": ["D-009"], "deliverable": "OpenAPI contracts and compatibility policy", "acceptance": "Breaking changes detected before merge"},
    {"id": "P-002:M-07", "project": "P-002", "name": "Secure, tested release", "phase": "production", "module": "M13", "start": 0, "end": 13, "prerequisites": ["P-002:M-05"], "disciplines": ["D-008", "D-010", "D-012"], "deliverable": "Contract tests, threat model and secure supply chain", "acceptance": "Threat mitigations tested; dependency and secret scans clean"},
    {"id": "P-002:M-08", "project": "P-002", "name": "Deployed storefront", "phase": "production", "kind": "completion", "module": "M16", "start": 0, "end": 5, "prerequisites": ["P-002:M-07"], "disciplines": ["D-011", "D-012", "D-014"], "deliverable": "Deployed storefront with flags, SBOM and cost note", "acceptance": "CI/CD deploy works; rollout can be reversed"},
    {"id": "P-003:M-01", "project": "P-003", "name": "Booking schema and availability", "phase": "learning", "module": "M10", "start": 0, "end": 9, "prerequisites": ["P-002:M-03"], "disciplines": ["D-007"], "deliverable": "Booking schema and availability model", "acceptance": "Availability invariants enforced by constraints"},
    {"id": "P-003:M-02", "project": "P-003", "name": "Transactional booking API", "phase": "engineering", "module": "M11", "start": 3, "end": 15, "prerequisites": ["P-003:M-01"], "disciplines": ["D-009"], "deliverable": "Transactional booking API with idempotency", "acceptance": "Duplicate requests do not duplicate bookings"},
    {"id": "P-003:M-03", "project": "P-003", "name": "Concurrency-safe booking", "phase": "engineering", "module": "M14", "start": 5, "end": 15, "prerequisites": ["P-003:M-02"], "disciplines": ["D-003", "D-007"], "deliverable": "Concurrency harness and lock/isolation decisions", "acceptance": "Concurrent attempts cannot overbook"},
    {"id": "P-003:M-04", "project": "P-003", "name": "Realtime updates and recovery", "phase": "production", "kind": "completion", "module": "M15", "start": 0, "end": 15, "prerequisites": ["P-003:M-03"], "disciplines": ["D-010", "D-013"], "deliverable": "SSE/WebSocket updates and failure recovery", "acceptance": "Reconnect and duplicate delivery handled safely"},
    {"id": "P-005:M-01", "project": "P-005", "name": "Chart of accounts and journal", "phase": "learning", "module": "M10", "start": 10, "end": 12, "prerequisites": ["P-001:M-03", "P-002:M-03"], "disciplines": ["D-003", "D-007"], "deliverable": "Chart of accounts and journal schema", "acceptance": "Debit/credit structure enforces double entry"},
    {"id": "P-005:M-02", "project": "P-005", "name": "Balanced journal posting", "phase": "engineering", "module": "M11", "start": 15, "end": 17, "prerequisites": ["P-005:M-01"], "disciplines": ["D-003", "D-009"], "deliverable": "Balanced journal posting API with Decimal money", "acceptance": "No posting creates or destroys money"},
    {"id": "P-005:M-03", "project": "P-005", "name": "Financial integrity under concurrency", "phase": "engineering", "module": "M14", "start": 11, "end": 13, "prerequisites": ["P-005:M-02"], "disciplines": ["D-003", "D-007"], "deliverable": "Concurrent transfer, reconciliation and reversal", "acceptance": "Every transaction balances; duplicates are idempotent"},
    {"id": "P-005:M-04", "project": "P-005", "name": "Ledger design defense", "phase": "production", "kind": "completion", "module": "M32", "start": 0, "end": 11, "prerequisites": ["P-005:M-03"], "disciplines": ["D-003", "D-013"], "deliverable": "Capacity, isolation, DR and integrity defense", "acceptance": "Restore drill recovers a balanced ledger"},
    {"id": "P-004:M-01", "project": "P-004", "name": "Tenant domain model", "phase": "learning", "kind": "preparation", "module": "M05", "start": 8, "end": 11, "prerequisites": [], "disciplines": ["D-001", "D-002"], "deliverable": "Tenant domain model and business rules", "acceptance": "Multi-tenant rules and invalid transitions are explicit"},
    {"id": "P-004:M-02", "project": "P-004", "name": "Modular monolith", "phase": "engineering", "module": "M12", "start": 0, "end": 11, "prerequisites": ["P-004:M-01", "P-002:M-05", "P-003:M-02"], "disciplines": ["D-002", "D-009"], "deliverable": "Modular monolith with bounded contexts and contracts", "acceptance": "Module boundaries and APIs are documented in ADRs"},
    {"id": "P-004:M-03", "project": "P-004", "name": "Deployed multi-tenant stack", "phase": "engineering", "module": "M16", "start": 0, "end": 15, "prerequisites": ["P-004:M-02"], "disciplines": ["D-011", "D-012", "D-014"], "deliverable": "Deployed stack with flags and cost allocation", "acceptance": "Tenant cost attribution and kill switch demonstrated"},
    {"id": "P-004:M-04", "project": "P-004", "name": "Tenant isolation review", "phase": "production", "kind": "completion", "module": "M32", "start": 0, "end": 11, "prerequisites": ["P-004:M-03"], "disciplines": ["D-007", "D-008"], "deliverable": "Tenant isolation, governance and privacy review", "acceptance": "Tests prove tenant A cannot access tenant B data"},
    {"id": "P-006:M-01", "project": "P-006", "name": "Browser client and reconnect", "phase": "learning", "module": "M08", "start": 0, "end": 15, "prerequisites": ["P-002:M-02"], "disciplines": ["D-004", "D-005", "D-006"], "deliverable": "Browser client with events and reconnect handling", "acceptance": "Async state and cancellation handled without leaks"},
    {"id": "P-006:M-02", "project": "P-006", "name": "Collaborative React UI", "phase": "engineering", "module": "M09", "start": 0, "end": 15, "prerequisites": ["P-006:M-01"], "disciplines": ["D-004", "D-006"], "deliverable": "Accessible collaborative React UI", "acceptance": "Keyboard and live-region behavior verified"},
    {"id": "P-006:M-03", "project": "P-006", "name": "Realtime delivery semantics", "phase": "engineering", "module": "M15", "start": 11, "end": 15, "prerequisites": ["P-006:M-02"], "disciplines": ["D-010", "D-013"], "deliverable": "WebSocket/SSE presence and duplicate handling", "acceptance": "Delivery guarantees documented and failure-tested"},
    {"id": "P-006:M-04", "project": "P-006", "name": "Deployed realtime stack", "phase": "production", "kind": "completion", "module": "M16", "start": 0, "end": 5, "prerequisites": ["P-006:M-03"], "disciplines": ["D-012"], "deliverable": "Deployed realtime stack", "acceptance": "Health checks and rollback proven"},
    {"id": "P-011:M-01", "project": "P-011", "name": "Ingestion and validation slice", "phase": "learning", "module": "M17", "start": 0, "end": 5, "prerequisites": ["P-002:M-05"], "disciplines": ["D-007", "D-015"], "deliverable": "Source contracts, ingestion and validation slice", "acceptance": "Invalid rows quarantined with reasons"},
    {"id": "P-011:M-02", "project": "P-011", "name": "Recoverable pipeline", "phase": "engineering", "module": "M17", "start": 6, "end": 9, "prerequisites": ["P-011:M-01"], "disciplines": ["D-015"], "deliverable": "Idempotent, checkpointed, recoverable pipeline", "acceptance": "Reruns do not duplicate; backfill recovers"},
    {"id": "P-011:M-03", "project": "P-011", "name": "Lineage and quality report", "phase": "production", "kind": "completion", "module": "M17", "start": 10, "end": 13, "prerequisites": ["P-011:M-02"], "disciplines": ["D-015", "D-018", "D-025"], "deliverable": "Lineage, quality report and index feed", "acceptance": "Lineage and freshness inspectable; index feed reproducible"},
    {"id": "P-012:M-01", "project": "P-012", "name": "Reproducible ML experiment", "phase": "learning", "module": "M18", "start": 0, "end": 13, "prerequisites": ["P-011:M-03"], "disciplines": ["D-016", "D-019", "D-021", "D-025"], "deliverable": "Reproducible ML experiment and served baseline", "acceptance": "Splits, metrics and results reproduce from versioned inputs"},
    {"id": "P-012:M-02", "project": "P-012", "name": "Model behavior report", "phase": "engineering", "module": "M19", "start": 0, "end": 7, "prerequisites": ["P-012:M-01"], "disciplines": ["D-016", "D-019"], "deliverable": "Model-behavior report grounded in transformer fundamentals", "acceptance": "Token, attention and sampling claims are accurate"},
    {"id": "P-012:M-03", "project": "P-012", "name": "Model-selection plan", "phase": "engineering", "module": "M20", "start": 0, "end": 5, "prerequisites": ["P-012:M-02"], "disciplines": ["D-014", "D-016"], "deliverable": "Model-selection criteria and comparison plan", "acceptance": "Criteria cover quality, cost, latency, privacy and reliability"},
    {"id": "P-012:M-04", "project": "P-012", "name": "PEFT adaptation", "phase": "production", "module": "M26", "start": 0, "end": 7, "prerequisites": ["P-012:M-03"], "disciplines": ["D-016", "D-019", "D-021", "D-025"], "deliverable": "PEFT adaptation with before/after evaluation", "acceptance": "Adaptation decision is evidence-based and reproducible"},
    {"id": "P-012:M-05", "project": "P-012", "name": "Measured inference service", "phase": "production", "kind": "completion", "module": "M28", "start": 0, "end": 5, "prerequisites": ["P-012:M-01", "P-012:M-03"], "disciplines": ["D-014", "D-019"], "deliverable": "Measured inference service", "acceptance": "Latency, throughput and cost per task reported"},
    {"id": "P-007:M-01", "project": "P-007", "name": "Ingestion and hybrid retrieval", "phase": "learning", "module": "M23", "start": 0, "end": 11, "prerequisites": ["P-011:M-03"], "disciplines": ["D-007", "D-015", "D-018"], "deliverable": "Ingestion, chunking, embeddings and hybrid retrieval", "acceptance": "Citations point to the correct source passage"},
    {"id": "P-007:M-02", "project": "P-007", "name": "Permission-aware RAG", "phase": "engineering", "module": "M23", "start": 12, "end": 15, "prerequisites": ["P-007:M-01"], "disciplines": ["D-007", "D-018"], "deliverable": "Permission-aware, cited, deletion-aware RAG", "acceptance": "Unauthorized content never retrieved; deletion propagates"},
    {"id": "P-007:M-03", "project": "P-007", "name": "Retrieval evaluation report", "phase": "production", "kind": "completion", "module": "M24", "start": 0, "end": 7, "prerequisites": ["P-007:M-02"], "disciplines": ["D-016", "D-018", "D-025"], "deliverable": "Retrieval evaluation report with regression tests", "acceptance": "Recall@k, NDCG and failure analysis reported"},
    {"id": "P-008:M-01", "project": "P-008", "name": "Evaluated LLM baseline", "phase": "learning", "module": "M21", "start": 0, "end": 7, "prerequisites": [], "disciplines": ["D-016", "D-018"], "deliverable": "Evaluated LLM baseline with tools and streaming", "acceptance": "Golden set and baseline recorded before refinement"},
    {"id": "P-008:M-02", "project": "P-008", "name": "Context and harness", "phase": "engineering", "module": "M22", "start": 0, "end": 7, "prerequisites": ["P-008:M-01"], "disciplines": ["D-018", "D-020"], "deliverable": "Context and harness with bounded state", "acceptance": "Token budget and execution limits enforced"},
    {"id": "P-008:M-03", "project": "P-008", "name": "Bounded agent with MCP", "phase": "production", "kind": "completion", "module": "M25", "start": 0, "end": 13, "prerequisites": ["P-008:M-02", "P-007:M-03"], "disciplines": ["D-020", "D-022", "D-023", "D-024"], "deliverable": "Bounded agent with MCP tools, approval and red-team", "acceptance": "Unsafe tool calls blocked; red-team cases recorded"},
    {"id": "P-009:M-01", "project": "P-009", "name": "Early-evaluated support baseline", "phase": "learning", "kind": "preparation", "module": "M21", "start": 1, "end": 19, "prerequisites": [], "disciplines": ["D-016"], "deliverable": "Early-evaluated support assistant baseline", "acceptance": "Baseline quality, cost and latency recorded"},
    {"id": "P-009:M-02", "project": "P-009", "name": "Support harness", "phase": "engineering", "module": "M22", "start": 0, "end": 7, "prerequisites": ["P-009:M-01"], "disciplines": ["D-018", "D-020"], "deliverable": "Support harness and escalation state", "acceptance": "Escalation triggers and state boundaries tested"},
    {"id": "P-009:M-03", "project": "P-009", "name": "Support RAG", "phase": "engineering", "module": "M23", "start": 12, "end": 15, "prerequisites": ["P-007:M-01"], "disciplines": ["D-007", "D-015", "D-018"], "deliverable": "Permission-aware support RAG", "acceptance": "Tenant and permission isolation proven"},
    {"id": "P-009:M-04", "project": "P-009", "name": "Support evaluation", "phase": "engineering", "module": "M24", "start": 0, "end": 7, "prerequisites": ["P-009:M-03"], "disciplines": ["D-016", "D-018", "D-025"], "deliverable": "Retrieval and answer evaluation for support", "acceptance": "Retrieval and answer metrics reported separately"},
    {"id": "P-009:M-05", "project": "P-009", "name": "Safe tools and escalation", "phase": "engineering", "module": "M25", "start": 0, "end": 13, "prerequisites": ["P-009:M-02", "P-008:M-02"], "disciplines": ["D-020", "D-022", "D-023", "D-024"], "deliverable": "Safe tools, MCP and human escalation", "acceptance": "Low-confidence escalation and approval audited"},
    {"id": "P-009:M-06", "project": "P-009", "name": "Multimodal support intake", "phase": "engineering", "module": "M27", "start": 0, "end": 7, "prerequisites": ["P-009:M-03"], "disciplines": ["D-016", "D-018", "D-019"], "deliverable": "Multimodal support intake", "acceptance": "Image/audio inputs validated and evaluated"},
    {"id": "P-009:M-07", "project": "P-009", "name": "Provider routing", "phase": "production", "module": "M29", "start": 0, "end": 7, "prerequisites": ["P-009:M-05"], "disciplines": ["D-014", "D-019", "D-023"], "deliverable": "Provider routing and fallback for support", "acceptance": "Fallback and quota behavior tested"},
    {"id": "P-009:M-08", "project": "P-009", "name": "Governed production release", "phase": "production", "module": "M30", "start": 0, "end": 13, "prerequisites": ["P-009:M-07"], "disciplines": ["D-017", "D-018", "D-021", "D-023", "D-024"], "deliverable": "Governed release with tracing", "acceptance": "Eval gate, trace and rollback exercised"},
    {"id": "P-009:M-09", "project": "P-009", "name": "Feedback improvement loop", "phase": "production", "kind": "completion", "module": "M31", "start": 0, "end": 5, "prerequisites": ["P-009:M-08"], "disciplines": ["D-017", "D-020", "D-025"], "deliverable": "Feedback-to-evaluation improvement loop", "acceptance": "Feedback changes a dataset and a regression test"},
    {"id": "P-010:M-01", "project": "P-010", "name": "Optimized inference", "phase": "engineering", "module": "M28", "start": 6, "end": 11, "prerequisites": ["P-012:M-05"], "disciplines": ["D-014", "D-019"], "deliverable": "Optimized inference service", "acceptance": "Measured trade-offs documented"},
    {"id": "P-010:M-02", "project": "P-010", "name": "AI gateway", "phase": "engineering", "module": "M29", "start": 0, "end": 7, "prerequisites": ["P-010:M-01", "P-009:M-05"], "disciplines": ["D-014", "D-019", "D-023"], "deliverable": "Gateway with routing, fallback and usage tracking", "acceptance": "Provider outage handled; usage attributable"},
    {"id": "P-010:M-03", "project": "P-010", "name": "Governed platform", "phase": "production", "module": "M30", "start": 0, "end": 13, "prerequisites": ["P-010:M-02"], "disciplines": ["D-017", "D-018", "D-021", "D-023", "D-024"], "deliverable": "Governed platform release and incident drill", "acceptance": "SLOs, incident response and rollback proven"},
    {"id": "P-010:M-04", "project": "P-010", "name": "Improvement lifecycle", "phase": "production", "module": "M31", "start": 0, "end": 5, "prerequisites": ["P-010:M-03"], "disciplines": ["D-017", "D-020", "D-025"], "deliverable": "Controlled improvement lifecycle", "acceptance": "Feedback updates evaluation and release"},
    {"id": "P-010:M-05", "project": "P-010", "name": "Platform design defense", "phase": "production", "kind": "completion", "module": "M32", "start": 0, "end": 11, "prerequisites": ["P-010:M-03"], "disciplines": ["D-007", "D-008", "D-013", "D-014", "D-017"], "deliverable": "System design defense, DR and FinOps", "acceptance": "Capacity, DR and cost model defended"},
]


# Substantive requirements extracted from the authoritative documents. Each
# requirement lists the modules that actually teach it and the projects that
# apply it. Day/lab/assessment identifiers are resolved from the generated day
# plan, never invented. README.md is classified as navigation/overview.
REQUIREMENTS: list[dict[str, Any]] = [
    {"id": "MC-01", "source": "MASTER-CURRICULUM.md", "section": "Why an integrated 430-day design; Stages",
     "text": "One integrated A–I journey with 33 modules and no separate extension pathway.",
     "disciplines": [], "modules": ["M01", "M05", "M17", "M23", "M30", "M33"], "projects": [],
     "notes": "Extension content is folded into the mainline; see C-004."},
    {"id": "MC-02", "source": "MASTER-CURRICULUM.md", "section": "The 25 mandatory disciplines",
     "text": "All 25 disciplines must be introduced, practised, applied and assessed.",
     "disciplines": [f"D-{i:03d}" for i in range(1, 26)], "modules": ["M01", "M05", "M10", "M17", "M18", "M24", "M30", "M33"], "projects": [], "notes": "Day-level coverage is in topic-traceability.csv."},
    {"id": "MC-03", "source": "MASTER-CURRICULUM.md", "section": "The 11 mandatory AI engineering topics",
     "text": "All 11 AI topics need introduction, guided and independent practice, a project application and an assessment.",
     "disciplines": ["D-016", "D-017", "D-018", "D-019", "D-020", "D-021", "D-022", "D-023", "D-024", "D-025"], "modules": ["M17", "M18", "M19", "M20", "M21", "M22", "M23", "M24", "M25", "M26", "M27", "M28", "M29", "M30", "M31"], "projects": [], "notes": "Explicit anchors in new-topics-traceability.csv."},
    {"id": "MC-04", "source": "MASTER-CURRICULUM.md", "section": "Multi-project portfolio; Required sequencing",
     "text": "All 12 projects remain with stable IDs and dependency-ordered delivery.",
     "disciplines": [], "modules": ["M02", "M05", "M11", "M14", "M17", "M28", "M32"], "projects": [f"P-{i:03d}" for i in range(1, 13)], "notes": "Project milestones and prerequisites are explicit."},
    {"id": "MC-05", "source": "MASTER-CURRICULUM.md", "section": "Daily teaching pattern",
     "text": "Every day follows Problem → Learn → Build → Test → Break → Improve → Explain → Transfer.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": "Transfer fields and failure experiments are required per day."},
    {"id": "MC-06", "source": "MASTER-CURRICULUM.md", "section": "Graduation quality gates",
     "text": "A module passes only on demonstrated competency, not attendance.",
     "disciplines": [], "modules": ["M01", "M10", "M17", "M21", "M24", "M30", "M33"], "projects": [], "notes": "Module gates A-001..A-033."},
    {"id": "MC-07", "source": "MASTER-CURRICULUM.md", "section": "Graduate competencies",
     "text": "Graduates can build, secure, deploy, observe and evaluate full-stack AI products.",
     "disciplines": ["D-001", "D-007", "D-009", "D-016", "D-023"], "modules": ["M01", "M09", "M11", "M16", "M21", "M30", "M33"], "projects": ["P-002", "P-009", "P-010"], "notes": ""},
    {"id": "MC-08", "source": "MASTER-CURRICULUM.md", "section": "Every lesson ends with Transfer to the Next Build",
     "text": "Each lesson carries build_context, project_application, transfer_from, transfer_to, recall prompts, integration checkpoint and failure experiment.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": "Machine-readable in DAY-MAP.csv."},
    {"id": "PM-01", "source": "PROJECT-MAP.md", "section": "Project strategy",
     "text": "Each project is built in learning, engineering and production-minded passes.",
     "disciplines": [], "modules": ["M02", "M05", "M11", "M14", "M17", "M28", "M32"], "projects": [f"P-{i:03d}" for i in range(1, 13)], "notes": "Milestone phases are explicit."},
    {"id": "PM-02", "source": "PROJECT-MAP.md", "section": "Project problem statements",
     "text": "Each project keeps its domain identity and problem brief.",
     "disciplines": [], "modules": ["M02", "M05", "M07", "M10", "M11", "M17", "M18", "M23", "M27", "M32"], "projects": [f"P-{i:03d}" for i in range(1, 13)], "notes": ""},
    {"id": "PM-03", "source": "PROJECT-MAP.md", "section": "Cross-project requirements; Cross-project mandatory engineering evidence",
     "text": "Projects include discovery, domain, data, API, UX, delivery/security, operations and AI/ML evidence where applicable.",
     "disciplines": ["D-001", "D-002", "D-007", "D-009", "D-011", "D-012", "D-014", "D-017", "D-023"], "modules": ["M05", "M10", "M11", "M13", "M16", "M30"], "projects": ["P-002", "P-004", "P-005", "P-009", "P-010"], "notes": ""},
    {"id": "PM-04", "source": "PROJECT-MAP.md", "section": "Portfolio evidence target",
     "text": "Portfolio has at least eight substantial documented projects, including AI, database/concurrency, data-pipeline and ML evidence.",
     "disciplines": [], "modules": ["M17", "M18", "M33"], "projects": ["P-005", "P-011", "P-012", "P-009"], "notes": ""},
    {"id": "PM-05", "source": "PROJECT-MAP.md", "section": "Required project coverage matrix",
     "text": "Every mandatory topic has at least one named project, lab or capstone artifact and a passing assessment.",
     "disciplines": [], "modules": ["M33"], "projects": [f"P-{i:03d}" for i in range(1, 13)], "notes": "Coverage is derived from milestone evidence, not module membership."},
    {"id": "PM-06", "source": "PROJECT-MAP.md", "section": "Project strategy (P-011 before P-007)",
     "text": "P-011 pipeline capabilities are delivered before dependent P-007 RAG ingestion.",
     "disciplines": ["D-015", "D-018"], "modules": ["M17", "M23"], "projects": ["P-011", "P-007"], "notes": "Checked against milestone day ranges."},
    {"id": "PM-07", "source": "PROJECT-MAP.md", "section": "Project strategy (P-012 before P-010)",
     "text": "P-012 ML evaluation and serving milestones precede dependent P-010 production AI milestones.",
     "disciplines": ["D-016", "D-019", "D-021"], "modules": ["M18", "M28", "M29", "M30"], "projects": ["P-012", "P-010"], "notes": "P-012 is progressive; its serving milestone is in M28."},
    {"id": "PM-08", "source": "PROJECT-MAP.md", "section": "P-005 Banking Ledger Simulator",
     "text": "The banking ledger is a simulation only and never connects to real funds.",
     "disciplines": ["D-003"], "modules": ["M10", "M11", "M14"], "projects": ["P-005"], "notes": "Safety boundary stated in the project brief."},
    {"id": "CD-01", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Foundations precede abstractions: browser, HTTP, Python and SQL before frameworks hide them.",
     "disciplines": ["D-006", "D-009"], "modules": ["M01", "M03", "M06", "M10"], "projects": [], "notes": ""},
    {"id": "CD-02", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Correctness precedes scale: transactions, validation and tests before replicas and sharding.",
     "disciplines": ["D-007", "D-010"], "modules": ["M10", "M13", "M14", "M32"], "projects": ["P-003", "P-005"], "notes": ""},
    {"id": "CD-03", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "One layer at a time: browser → API → database before queues and agents.",
     "disciplines": ["D-006", "D-009", "D-007"], "modules": ["M06", "M07", "M08", "M09", "M10", "M11", "M15", "M25"], "projects": [], "notes": ""},
    {"id": "CD-04", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Direct AI before orchestration: provider APIs, structured output and tool calls before agent frameworks.",
     "disciplines": ["D-016", "D-020"], "modules": ["M19", "M20", "M21", "M22", "M25"], "projects": ["P-008"], "notes": ""},
    {"id": "CD-05", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Data before RAG tuning: ingestion, metadata and permissions before retrieval sophistication.",
     "disciplines": ["D-015", "D-018"], "modules": ["M17", "M23"], "projects": ["P-011", "P-007"], "notes": ""},
    {"id": "CD-06", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Evaluation before production claims: define success and failure measures before tuning.",
     "disciplines": ["D-016"], "modules": ["M21", "M24", "M30"], "projects": ["P-009"], "notes": "Early evaluation starts with the first API day."},
    {"id": "CD-07", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Security is continuous: teach controls at the point of risk and revisit systematically.",
     "disciplines": ["D-008", "D-012", "D-024"], "modules": ["M01", "M11", "M13", "M25", "M32"], "projects": ["P-002", "P-009"], "notes": ""},
    {"id": "CD-08", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Model understanding before model use: transformer fundamentals precede API engineering and adaptation.",
     "disciplines": ["D-016", "D-019"], "modules": ["M18", "M19", "M20", "M26"], "projects": ["P-012"], "notes": ""},
    {"id": "CD-09", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "Retrieval evaluation precedes agent orchestration and production claims.",
     "disciplines": ["D-016", "D-025"], "modules": ["M24", "M25", "M30"], "projects": ["P-007", "P-008"], "notes": ""},
    {"id": "CD-10", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles; 7. Readiness gates",
     "text": "Measured serving and inference optimization come before gateways, routing and production AI operations.",
     "disciplines": ["D-019", "D-014"], "modules": ["M28", "M29", "M30"], "projects": ["P-010", "P-012"], "notes": ""},
    {"id": "CD-11", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "1. Ordering principles",
     "text": "User feedback and continuous improvement follow evaluation, observability and governance.",
     "disciplines": ["D-020", "D-025"], "modules": ["M30", "M31"], "projects": ["P-009", "P-010"], "notes": ""},
    {"id": "CD-12", "source": "CONCEPT-DEPENDENCY-MAP.md", "section": "5. Just-in-time introduction map",
     "text": "Concepts are introduced at the build milestone that needs them, then deepened.",
     "disciplines": [], "modules": ["M02", "M07", "M10", "M11", "M15", "M17", "M21", "M23", "M25", "M28"], "projects": [], "notes": ""},
    {"id": "TS-01", "source": "TECH-STACK-STRATEGY.md", "section": "2. Primary stack",
     "text": "Use the established primary stack (Python/FastAPI/PostgreSQL, TypeScript/React/Next.js, pgvector, OpenTelemetry, Docker).",
     "disciplines": ["D-009", "D-019", "D-023"], "modules": ["M06", "M09", "M11", "M16", "M23", "M28"], "projects": ["P-002", "P-007", "P-010"], "notes": "No stack change is introduced."},
    {"id": "TS-02", "source": "TECH-STACK-STRATEGY.md", "section": "3. Selection and teaching order",
     "text": "Teach the stack in dependency order and introduce version-specific detail only when needed.",
     "disciplines": [], "modules": ["M01", "M03", "M06", "M10", "M11", "M19", "M21"], "projects": [], "notes": ""},
    {"id": "TS-03", "source": "TECH-STACK-STRATEGY.md", "section": "5. Version and documentation policy",
     "text": "Verify versions against official documentation, use lockfiles and label fast-changing lessons with a last-verified date.",
     "disciplines": ["D-012"], "modules": ["M01", "M03", "M16"], "projects": [], "notes": "Applies during lesson authoring."},
    {"id": "TS-04", "source": "TECH-STACK-STRATEGY.md", "section": "9. Selection rules for the added tools",
     "text": "Prefer standards and portable artifacts; validate and authorize every model-generated tool call; keep personal data out of traces and datasets.",
     "disciplines": ["D-008", "D-020", "D-022"], "modules": ["M13", "M25", "M30"], "projects": ["P-008", "P-009"], "notes": ""},
    {"id": "AS-01", "source": "ASSESSMENT-STRATEGY.md", "section": "2. Assessment layers; 5. Module gate rubric",
     "text": "Each module has a gate assessment graded against an explicit rubric.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": "One assessment per module."},
    {"id": "AS-02", "source": "ASSESSMENT-STRATEGY.md", "section": "3. Daily completion checklist",
     "text": "Each study day is complete only with a build, tests, a failure experiment and a written explanation.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": "Enforced by day-map fields."},
    {"id": "AS-03", "source": "ASSESSMENT-STRATEGY.md", "section": "6. Practical competency assessments",
     "text": "Practical work is assessed at increasing depth: guided, independent, project and production evidence.",
     "disciplines": [], "modules": ["M02", "M11", "M17", "M21", "M24", "M30"], "projects": ["P-002", "P-009"], "notes": ""},
    {"id": "AS-04", "source": "ASSESSMENT-STRATEGY.md", "section": "9. Capstone --- final 12 days; 11. Mandatory assessment matrix",
     "text": "The capstone and each added topic have explicit assessment evidence and pass criteria.",
     "disciplines": [], "modules": ["M17", "M20", "M24", "M28", "M33"], "projects": ["P-009", "P-010"], "notes": ""},
    {"id": "LM-01", "source": "LEARNING-METHODOLOGY.md", "section": "3. Five-hour study-day structure; 5. How every lesson should teach",
     "text": "Lessons use a five-hour cycle and teach problem → learn → build → test → break → improve → explain → transfer.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": ""},
    {"id": "LM-02", "source": "LEARNING-METHODOLOGY.md", "section": "7. Teach just in time, then deepen",
     "text": "Introduce each concept when the build needs it and revisit it later at greater depth.",
     "disciplines": [], "modules": ["M02", "M10", "M11", "M17", "M21", "M23", "M28", "M30"], "projects": [], "notes": ""},
    {"id": "LM-03", "source": "LEARNING-METHODOLOGY.md", "section": "9. Active recall and spaced revision; 10. Transfer to the Next Build",
     "text": "Every lesson includes recall prompts, an integration checkpoint and an explicit transfer statement.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": ""},
    {"id": "LM-04", "source": "LEARNING-METHODOLOGY.md", "section": "6. Teach mathematics from first principles; 8. Build multiple projects",
     "text": "Mathematics is taught from first principles and projects are multiple and small, not one oversized project.",
     "disciplines": ["D-016"], "modules": ["M02", "M18", "M33"], "projects": [], "notes": ""},
    {"id": "CO-01", "source": "CONTRIBUTING.md", "section": "3. Lesson authoring standard; 5. Code quality requirements",
     "text": "Lessons meet the lesson template and code meets formatting, lint, type-check and test requirements.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": "Applies to generated lessons."},
    {"id": "CO-02", "source": "CONTRIBUTING.md", "section": "6. Technology and version policy",
     "text": "Changing APIs and versions are verified against official documentation with tested versions recorded.",
     "disciplines": ["D-012"], "modules": ["M01", "M03", "M16"], "projects": [], "notes": ""},
    {"id": "CO-03", "source": "CONTRIBUTING.md", "section": "7. Security, privacy and responsible AI",
     "text": "Use secure defaults, least privilege, synthetic data and human approval for consequential AI actions.",
     "disciplines": ["D-008", "D-012", "D-017", "D-020"], "modules": ["M13", "M25", "M30"], "projects": ["P-005", "P-008", "P-009"], "notes": ""},
    {"id": "CO-04", "source": "CONTRIBUTING.md", "section": "13. Mandatory-topic preservation policy; 14. Required consistency updates",
     "text": "No mandatory topic may be dropped, and all counts, references and generated artifacts must agree.",
     "disciplines": [], "modules": [f"M{i:02d}" for i in range(1, 34)], "projects": [], "notes": "Enforced by the validator and drift check."},
    {"id": "RD-01", "source": "README.md", "section": "Overview and navigation",
     "text": "README is navigation and overview only; it is not a competing scope authority.",
     "disciplines": [], "modules": [], "projects": [], "notes": "Classified as navigation; not traced as a scope requirement."},
]


# Explicit day anchors for source requirements that are cross-cutting process
# rules (they apply on every day but are only evidenced on representative days).
# This replaces the previous "module membership is evidence" inference: each
# entry names a concrete (module, local_index) day that demonstrably exercises
# the requirement.
PROCESS_EVIDENCE_ANCHORS: dict[str, list[tuple[str, int]]] = {
    "MC-01": [("M01", 0), ("M05", 0), ("M17", 0), ("M33", 11)],
    "MC-05": [("M01", 0), ("M02", 11), ("M17", 13), ("M30", 13), ("M33", 11)],
    "MC-06": [("M01", 7), ("M10", 17), ("M17", 13), ("M24", 7), ("M30", 13), ("M33", 11)],
    "MC-08": [("M01", 0), ("M02", 11), ("M19", 7), ("M33", 11)],
    "AS-01": [("M01", 7), ("M17", 13), ("M24", 7), ("M33", 11)],
    "AS-02": [("M01", 2), ("M03", 20), ("M21", 19), ("M33", 11)],
    "LM-01": [("M01", 0), ("M09", 22), ("M23", 15)],
    "LM-02": [("M01", 0), ("M17", 0), ("M26", 0)],
    "LM-03": [("M01", 7), ("M20", 5), ("M33", 11)],
    "CO-01": [("M03", 20), ("M09", 22), ("M33", 11)],
    "CO-04": [("M01", 0), ("M33", 11)],
    "TS-02": [("M01", 0), ("M06", 0), ("M10", 0), ("M19", 0)],
    "CD-12": [("M02", 0), ("M07", 0), ("M11", 0), ("M17", 0), ("M23", 0)],
}

# Per-source audit metadata. `conflict_decisions` is an explicit reference to
# the decision log, not a claim that the conflicts are resolved.
SOURCE_AUDIT_META: dict[str, dict[str, Any]] = {
    "MASTER-CURRICULUM.md": {
        "source_id": "SRC-MASTER",
        "sections": "Why an integrated journey; Stages; 25 disciplines; 11 AI topics; daily pattern; graduation gates",
        "conflict_decisions": ["C-001", "C-004", "C-006", "C-007"],
        "open_conflicts": ["C-006"],
        "outstanding_work": "Human curriculum-owner decision on OLD-221 Kubernetes depth and on approved lesson bodies.",
    },
    "PROJECT-MAP.md": {
        "source_id": "SRC-PROJECT-MAP",
        "sections": "Project strategy; problem statements; cross-project requirements; coverage matrix",
        "conflict_decisions": ["C-005", "C-008"],
        "open_conflicts": [],
        "outstanding_work": "Human review of project milestone briefs before lesson authoring.",
    },
    "CONCEPT-DEPENDENCY-MAP.md": {
        "source_id": "SRC-CONCEPT-MAP",
        "sections": "Ordering principles; just-in-time introduction; readiness gates",
        "conflict_decisions": ["C-008"],
        "open_conflicts": [],
        "outstanding_work": "Review prerequisite edges when planned days become authored.",
    },
    "TECH-STACK-STRATEGY.md": {
        "source_id": "SRC-TECH-STACK",
        "sections": "Primary stack; selection order; version policy; added-tool rules",
        "conflict_decisions": [],
        "open_conflicts": [],
        "outstanding_work": "Verify version-specific claims at lesson-authoring time.",
    },
    "ASSESSMENT-STRATEGY.md": {
        "source_id": "SRC-ASSESSMENT",
        "sections": "Assessment layers; daily checklist; gate rubric; practical competency; capstone matrix",
        "conflict_decisions": [],
        "open_conflicts": [],
        "outstanding_work": "Author rubrics and pass criteria for every module gate.",
    },
    "LEARNING-METHODOLOGY.md": {
        "source_id": "SRC-METHODOLOGY",
        "sections": "Five-hour day; teaching cycle; just-in-time depth; active recall; transfer",
        "conflict_decisions": [],
        "open_conflicts": [],
        "outstanding_work": "Author recall prompts and transfer statements per lesson.",
    },
    "CONTRIBUTING.md": {
        "source_id": "SRC-CONTRIBUTING",
        "sections": "Lesson authoring; code quality; version policy; security and responsible AI; preservation policy",
        "conflict_decisions": [],
        "open_conflicts": [],
        "outstanding_work": "Run format/lint/type/test checks when lesson code is authored.",
    },
    "README.md": {
        "source_id": "SRC-README",
        "sections": "Overview and navigation",
        "conflict_decisions": ["R-001"],
        "open_conflicts": [],
        "outstanding_work": "Navigation only; no normative curriculum requirement.",
    },
}


# Duration budget. The 430-day total is justified by these allocated blocks.
# They are planning estimates, not calendar promises.
DURATION_JUSTIFICATION: list[dict[str, Any]] = [
    {"block": "Original core curriculum", "days": 300, "reason": "All 20 core modules from the previous curriculum are conserved (see content-conservation.csv)."},
    {"block": "Former 30-day mandatory extension", "days": 30, "reason": "Folded into the mainline: discovery (M05), data engineering (M17), ML foundations (M18), governance/MLOps (M30)."},
    {"block": "Eleven new AI engineering topics", "days": 40, "reason": "First-class introduction, guided and independent practice, project application and assessment across M17–M31."},
    {"block": "Additional prerequisite teaching", "days": 24, "reason": "Transformer/foundation-model fundamentals, model-selection foundations, retrieval evaluation and context/harness engineering get prerequisite-aware days."},
    {"block": "Guided and independent practice", "days": 30, "reason": "Evaluation, retrieval evaluation, inference measurement, gateway routing and feedback loops need practice days, not reading only."},
    {"block": "Review, integration and assessment", "days": 6, "reason": "Extra review/integration days protect module gates after the increased scope."},
]


# Content conservation: every original core module and extension group is
# accounted for and retained in the integrated plan. Day counts come from the
# baseline 330-day plan (300 core + 30 extension).
ORIGINAL_BLOCKS: list[dict[str, Any]] = [
    {"old_pathway": "core", "old_module_id": "M01", "old_module_name": "Computer and engineering foundations", "old_days": 8, "new_home_modules": "M01", "new_days": 8, "retained": "yes", "evidence": "Foundations taught first, now with early problem framing."},
    {"old_pathway": "core", "old_module_id": "M02", "old_module_name": "Programming logic and mathematics", "old_days": 12, "new_home_modules": "M02", "new_days": 12, "retained": "yes", "evidence": "Logic, money precision and statistics conserved."},
    {"old_pathway": "core", "old_module_id": "M03", "old_module_name": "Python engineering", "old_days": 21, "new_home_modules": "M03", "new_days": 21, "retained": "yes", "evidence": "Python, testing and packaging conserved."},
    {"old_pathway": "core", "old_module_id": "M04", "old_module_name": "Data structures and algorithms", "old_days": 12, "new_home_modules": "M04", "new_days": 12, "retained": "yes", "evidence": "Data structures and complexity conserved."},
    {"old_pathway": "core", "old_module_id": "M05", "old_module_name": "Internet, networking and developer tools", "old_days": 8, "new_home_modules": "M06", "new_days": 8, "retained": "yes", "evidence": "Networking and developer tools moved to M06 to make room for discovery."},
    {"old_pathway": "core", "old_module_id": "M06", "old_module_name": "HTML, CSS and UI foundations", "old_days": 12, "new_home_modules": "M07", "new_days": 12, "retained": "yes", "evidence": "Accessible UI foundations conserved."},
    {"old_pathway": "core", "old_module_id": "M07", "old_module_name": "JavaScript and TypeScript", "old_days": 18, "new_home_modules": "M08", "new_days": 18, "retained": "yes", "evidence": "JavaScript/TypeScript conserved."},
    {"old_pathway": "core", "old_module_id": "M08", "old_module_name": "React, Next.js and frontend engineering", "old_days": 22, "new_home_modules": "M09", "new_days": 23, "retained": "yes", "evidence": "Plus one day for production frontend integration."},
    {"old_pathway": "core", "old_module_id": "M09", "old_module_name": "SQL and relational database design", "old_days": 17, "new_home_modules": "M10", "new_days": 18, "retained": "yes", "evidence": "Plus one day for data governance."},
    {"old_pathway": "core", "old_module_id": "M10", "old_module_name": "PostgreSQL, SQLAlchemy and FastAPI", "old_days": 22, "new_home_modules": "M11", "new_days": 22, "retained": "yes", "evidence": "Backend and ORM engineering conserved."},
    {"old_pathway": "core", "old_module_id": "M11", "old_module_name": "Software architecture and professional API engineering", "old_days": 14, "new_home_modules": "M12", "new_days": 14, "retained": "yes", "evidence": "Architecture and API contracts conserved."},
    {"old_pathway": "core", "old_module_id": "M12", "old_module_name": "Testing, security and quality engineering", "old_days": 14, "new_home_modules": "M13", "new_days": 14, "retained": "yes", "evidence": "Testing, security and privacy conserved."},
    {"old_pathway": "core", "old_module_id": "M13", "old_module_name": "Advanced database and performance engineering", "old_days": 16, "new_home_modules": "M14", "new_days": 16, "retained": "yes", "evidence": "Concurrency and performance conserved."},
    {"old_pathway": "core", "old_module_id": "M14", "old_module_name": "Async, messaging and distributed systems", "old_days": 16, "new_home_modules": "M15", "new_days": 16, "retained": "yes", "evidence": "Async and messaging conserved."},
    {"old_pathway": "core", "old_module_id": "M15", "old_module_name": "Cloud, DevOps and infrastructure engineering", "old_days": 16, "new_home_modules": "M16", "new_days": 16, "retained": "yes", "evidence": "Cloud, DevOps and cost engineering conserved."},
    {"old_pathway": "core", "old_module_id": "M16", "old_module_name": "LLM and generative AI engineering", "old_days": 16, "new_home_modules": "M21", "new_days": 20, "retained": "yes", "evidence": "Plus four days for early evaluation and model comparison."},
    {"old_pathway": "core", "old_module_id": "M17", "old_module_name": "RAG, agents and advanced AI systems", "old_days": 20, "new_home_modules": "M23, M24, M25", "new_days": 38, "retained": "yes", "evidence": "Split into retrieval, retrieval evaluation and agents/MCP with practice days."},
    {"old_pathway": "core", "old_module_id": "M18", "old_module_name": "Production AI engineering and evaluations", "old_days": 12, "new_home_modules": "M28, M29, M30, M31", "new_days": 40, "retained": "yes", "evidence": "Serving, gateways, governance/MLOps and feedback made first-class."},
    {"old_pathway": "core", "old_module_id": "M19", "old_module_name": "Advanced system design and enterprise architecture", "old_days": 12, "new_home_modules": "M32", "new_days": 12, "retained": "yes", "evidence": "System design and DR conserved."},
    {"old_pathway": "core", "old_module_id": "M20", "old_module_name": "Capstone and professional engineering assessment", "old_days": 12, "new_home_modules": "M33", "new_days": 12, "retained": "yes", "evidence": "Capstone conserved."},
    {"old_pathway": "extension", "old_module_id": "EXT-A", "old_module_name": "Product and business engineering", "old_days": 6, "new_home_modules": "M05", "new_days": 12, "retained": "yes", "evidence": "Product discovery folded into the mainline before any build project."},
    {"old_pathway": "extension", "old_module_id": "EXT-B", "old_module_name": "Data engineering for AI", "old_days": 10, "new_home_modules": "M17", "new_days": 14, "retained": "yes", "evidence": "Data engineering moved before dependent RAG."},
    {"old_pathway": "extension", "old_module_id": "EXT-C", "old_module_name": "Machine-learning foundations", "old_days": 10, "new_home_modules": "M18, M19, M20", "new_days": 28, "retained": "yes", "evidence": "ML foundations expanded into fundamentals, selection and benchmarking."},
    {"old_pathway": "extension", "old_module_id": "EXT-D", "old_module_name": "AI governance and model operations", "old_days": 4, "new_home_modules": "M30", "new_days": 14, "retained": "yes", "evidence": "Governance and MLOps folded into production AI."},
]


# Defect register content. Each entry documents a defect found in the
# pre-refactor generator/validator and how the current design fixes it.
DEFECTS: list[dict[str, str]] = [
    {"id": "DEFECT-01", "defect": "Every day inherited the whole module discipline list.", "resolution": "Per-day discipline assignments come from MODULE_DISCIPLINE_DAYS.", "status": "FIXED", "evidence": "DAY-MAP.csv mandatory_discipline_ids varies within modules."},
    {"id": "DEFECT-02", "defect": "Every day inherited all module projects.", "resolution": "Day projects come from PROJECT_MILESTONES and their local day ranges.", "status": "FIXED", "evidence": "DAY-MAP.csv project_ids/project_milestone vary per day."},
    {"id": "DEFECT-03", "defect": "Prerequisites and transfer were just the previous/next day.", "resolution": "Prerequisites use explicit DAY_CONTENT, concept introducers or module entry; transfer targets use reverse dependencies; the validator rejects implicit fallbacks and unjustified next-day hops.", "status": "FIXED", "evidence": "DAY-MAP.csv prerequisite_day_ids and transfer_to are explicit and non-linear."},
    {"id": "DEFECT-04", "defect": "Practical activities were generic placeholders.", "resolution": "Authored day content supplies real activities and assessment evidence; planned days carry explicit PLANNED markers and fail --authored if filler is found.", "status": "FIXED", "evidence": "DAY-MAP.csv authoring_status, practical_activity and assessment_evidence."},
    {"id": "DEFECT-05", "defect": "Lesson types alternated by odd/even index.", "resolution": "MODULE_LESSON_TYPES authors one lesson type per day.", "status": "FIXED", "evidence": "DAY-MAP.csv lesson_type is explicit per day."},
    {"id": "DEFECT-06", "defect": "Milestone IDs were fabricated as module-number placeholders.", "resolution": "PROJECT_MILESTONES defines stable milestone IDs with phases, day ranges and acceptance criteria.", "status": "FIXED", "evidence": "curriculum-registry.json project_milestones."},
    {"id": "DEFECT-07", "defect": "Discipline traceability was offset based.", "resolution": "Traceability resolves first mention/introduction/practice/assessment from actual day fields.", "status": "FIXED", "evidence": "topic-traceability.csv first_* columns."},
    {"id": "DEFECT-08", "defect": "New-topic traceability used offsets instead of anchors.", "resolution": "NEW_TOPICS carries explicit (module, local_index) anchors for every stage.", "status": "FIXED", "evidence": "new-topics-traceability.csv."},
    {"id": "DEFECT-09", "defect": "Project coverage was inflated by assigning all disciplines to M33.", "resolution": "Project coverage is the union of milestone disciplines only.", "status": "FIXED", "evidence": "project-traceability.csv disciplines and milestones."},
    {"id": "DEFECT-10", "defect": "Requirement traceability was incomplete.", "resolution": "REQUIREMENTS extracts substantive requirements from all authoritative sources with module/project mappings.", "status": "FIXED", "evidence": "requirement-traceability.csv."},
    {"id": "DEFECT-11", "defect": "All 430 days carried generated generic activity and transfer text presented as authored evidence.", "resolution": "authoring_status distinguishes real AUTHORED day content (pilot M01-M02) from PLANNED skeletons; --authored rejects fabricated filler and requires full authored-day content.", "status": "FIXED", "evidence": "DAY-MAP.csv authoring_status and PLANNED markers; validate_curriculum.py --authored."},
    {"id": "DEFECT-12", "defect": "Prerequisite and transfer fallbacks fabricated dependencies (previous/assessment day, next-day copy).", "resolution": "Day dependency graph requires explicit prerequisites with no forward refs or cycles, concept-matched later transfer targets and reasons; implicit prev-day and next-day transfers are rejected.", "status": "FIXED", "evidence": "validate_day_graph in validate_curriculum.py."},
    {"id": "DEFECT-13", "defect": "Requirement traceability lacked resolution status, evidence resolution and review state.", "resolution": "Schema records declared disciplines, day/practical/assessment/milestone/project IDs, resolution, review status and verifier; ASSESSED/VERIFIED require evidence and VERIFIED requires review; disciplines need day-level evidence.", "status": "FIXED", "evidence": "requirement-traceability.csv and REQUIREMENT_* validator rules."},
    {"id": "DEFECT-14", "defect": "Content conservation was block-level only and could hide dropped outcomes.", "resolution": "All 330 baseline outcomes are tracked at outcome level with valid target days, mapping status, rationale and instructional evidence; OLD-221 Kubernetes is explicitly NOT_YET_MAPPED.", "status": "FIXED", "evidence": "content-conservation.csv and validate_conservation."},
    {"id": "DEFECT-15", "defect": "Duration justification double-counted the base and lacked per-added-day evidence.", "resolution": "Report emits base 330 days, one evidenced row for each DAY-331..DAY-430 and notes; validator checks exact per-day coverage, duplicates and total.", "status": "FIXED", "evidence": "duration-justification.csv and validate_duration_justification."},
    {"id": "DEFECT-16", "defect": "SOURCE-AUDIT implied completeness and lacked per-source audit detail.", "resolution": "Generated audit declares PARTIAL status with reason, per-source scope/requirements/days, authoring counts and coverage; COMPLETE is rejected while pending work remains.", "status": "FIXED", "evidence": "SOURCE-AUDIT.md and validate_source_audit."},
    {"id": "DEFECT-17", "defect": "Milestone graph misclassified preparation/completion milestones and lacked milestone backing for project prerequisites.", "resolution": "Canonical milestone IDs with phase/preparation/completion kinds, one latest completion and at most one earliest prerequisite-free preparation per project, acyclic earlier module/day prerequisites, and milestone-level backing for project prerequisites.", "status": "FIXED", "evidence": "curriculum-registry.json project_milestones and validate_milestones."},
    {"id": "DEFECT-18", "defect": "AI-topic reinforcement used single module offsets and could be scheduled before introduction.", "resolution": "Explicit (module, day-index) reinforcement lists create many-to-many day links; validator enforces ordering after introduction, uniqueness and evidence.", "status": "FIXED", "evidence": "new-topics-traceability.csv and validate_new_topics."},
    {"id": "DEFECT-19", "defect": "Authored-content validation accepted thin, vague, duplicated or copied instructional text and had no explicit human review lifecycle.", "resolution": "Authored days now require distinct observable outcomes aligned to day content, real practical/testing/failure/assessment/recall/integration evidence, duplicate/copy checks, and explicit review_status/reviewer/review_date; REVIEWED/APPROVED require named human metadata and planned days cannot be approved.", "status": "FIXED", "evidence": "DAY-MAP.csv review columns and validate_authored_days/validate_review_fields in validate_curriculum.py."},
    {"id": "DEFECT-20", "defect": "Requirement traceability had no per-day requirement-evidence artifact and could present status labels without concrete day evidence.", "resolution": "reference/requirement-evidence.csv records 17 fields per selected day; validator checks authored/planned content rules, source agreement, requirement/day existence, discipline/project coverage, assessment/verification evidence and agreement with lesson_ids.", "status": "FIXED", "evidence": "reference/requirement-evidence.csv and validate_requirement_evidence in validate_curriculum.py."},
    {"id": "DEFECT-21", "defect": "Content conservation recorded statuses without old/new instructional evidence and could pass preservation claims without checking target content; OLD-251 SPLIT had only one target day.", "resolution": "Conservation rows now carry old/new outcomes, practical and assessment evidence, decision, relationship, explanation and review state; validator checks decision/relationship coherence, authored-target content, concept sharing, SPLIT/MERGED/REORDERED semantics and OLD-221 NOT_YET_MAPPED; OLD-251 now maps to DAY-322 and DAY-323.", "status": "FIXED", "evidence": "reference/content-conservation.csv, tools/baseline_data.py and validate_conservation in validate_curriculum.py."},
    {"id": "DEFECT-22", "defect": "Duration justification rows could be completed with generic categories and evidence not tied to a specific day, requirement or artifact.", "resolution": "Every added day row must name a known requirement, allowed category, competency, why-dedicated, why-not-existing, prerequisites, practical deliverable, independent practice, assessment method, project integration and artifact/assessment/topic evidence; day_id must equal block.", "status": "FIXED", "evidence": "reference/duration-justification.csv and validate_duration_justification in validate_curriculum.py."},
    {"id": "DEFECT-23", "defect": "The source audit was a single prose file without machine-readable per-source state, and milestones lacked global day bounds and transfer relevance checks.", "resolution": "reference/source-audit.csv records all eight authoritative sources plus ten agent-spec documents with sections, revision, requirements, evidence-backed mapped days, conflicts, review state and reviewer/date; milestones now validate start_day/end_day offsets, prerequisite chronology and day-range project/milestone transfer references.", "status": "FIXED", "evidence": "reference/source-audit.csv, reference/SOURCE-AUDIT.md, validate_source_audit and validate_milestones in validate_curriculum.py."},
    {"id": "DEFECT-24", "defect": "Milestones could schedule engineering or production work before an earlier learning-stage milestone within the same project.", "resolution": "Milestones for each project are ordered by start day and must progress learning then engineering then production; any phase regression is rejected.", "status": "FIXED", "evidence": "MILESTONE_PHASE_ORDER in validate_milestones and test_rejects_milestone_phase_regression."},
    {"id": "DEFECT-25", "defect": "Phase-order validation does not reject two milestones in the same project whose day ranges overlap, even when their phase sequence is non-decreasing.", "resolution": "Added an inclusive pairwise global-day-range overlap check per project and a negative validator test; existing 55 milestone ranges are non-overlapping.", "status": "FIXED", "evidence": "validate_milestones emits MILESTONE_OVERLAP; test_rejects_overlapping_milestone_ranges; registry audit found zero current overlaps."},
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
            D("Lightweight problem framing and acceptance criteria", "problem statement;acceptance criterion;scope;definition of done", "Frame a small problem and write testable acceptance criteria before building."),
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
            D("Designing a reproducible model comparison matrix", "comparison matrix;reproducibility;representative case", "Design the comparison method now; run the empirical comparison after API access and a golden set exist."),
            D("Module gate - evidence-based model choice", "benchmark;cost;capability;decision", "Defend a model choice with measured results."),
        ],
    },
    {
        "id": "M21", "stage": "F", "name": "LLM and generative AI engineering",
        "disciplines": ["D-016", "D-018", "D-022"], "projects": ["P-007", "P-008", "P-009"],
        "focus": "direct provider APIs, prompting, structured output, tools, streaming, early evaluation, cost and safety",
        "days": [
            D("Direct provider APIs and message structures", "provider API;message;role;token", "Call a model API directly."),
            D("Evaluation baseline: task, test cases and a golden dataset", "golden dataset;test case;expected behavior;baseline", "Define a task, representative cases, expected behavior and a measured baseline as soon as the first model call works."),
            D("Deterministic evaluation: exact-match, rule-based and schema checks", "exact match;rule-based check;schema validation", "Apply deterministic evaluation where it is valid."),
            D("Prompt engineering fundamentals", "instruction;few-shot;output format", "Write clear, testable prompts."),
            D("Structured outputs and JSON schema validation", "structured output;JSON schema;validation", "Get reliable structured output."),
            D("Tool and function calling", "tool schema;function call;argument validation", "Let a model call validated tools."),
            D("Streaming responses", "streaming;chunk;time to first token", "Stream responses to users."),
            D("Review and integration - LLM basics", "prompt;structure;tools;streaming", "Consolidate direct model integration."),
            D("Context construction and token budgeting", "context;token budget;truncation;relevance", "Build context deliberately."),
            D("Error handling, retries and rate limits", "rate limit;retry;backoff;provider error", "Handle provider failures gracefully."),
            D("Cost and latency measurement", "cost per request;latency;token accounting", "Measure cost and latency."),
            D("Empirical model comparison on the shared golden set", "comparison matrix;representative case;quality;cost;latency", "Compare candidate models on the same representative cases now that direct access and a golden set exist."),
            D("Semantic and model-as-judge evaluation", "semantic similarity;model judge;judge bias", "Use semantic evaluation with stated limits."),
            D("Hallucination and factuality checks", "hallucination;factuality;groundedness", "Detect unsupported claims."),
            D("Evaluation datasets and versioning", "eval dataset;versioning;reproducibility", "Version evaluation data."),
            D("Review and integration - evaluation basics", "golden set;metrics;regression", "Consolidate early evaluation."),
            D("Prompt injection and untrusted input handling", "prompt injection;trust boundary;sanitization", "Defend against prompt injection."),
            D("Provider abstraction and AI gateway basics: routing, fallback and budgets", "adapter;provider swap;gateway;routing;fallback;budget", "Isolate providers and add basic routing and budgets."),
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

def _parse_disc_spec(spec: str) -> tuple[list[str], list[str], list[str]]:
    """Parse a day discipline spec into (taught, mentioned-only, assessed).

    Tokens: ``D-0xx`` taught, ``~D-0xx`` mentioned only, ``*D-0xx`` assessed
    (which also implies taught).
    """
    taught: list[str] = []
    mentioned: list[str] = []
    assessed: list[str] = []

    def add(bucket: list[str], value: str) -> None:
        if value and value not in bucket:
            bucket.append(value)

    if spec:
        for token in spec.split(","):
            token = token.strip()
            if not token:
                continue
            if token.startswith("~"):
                add(mentioned, token[1:].strip())
            elif token.startswith("*"):
                base = token[1:].strip()
                add(taught, base)
                add(assessed, base)
            else:
                add(taught, token)
    return taught, mentioned, assessed


def _slug_ids() -> tuple[dict[str, str], dict[str, str]]:
    disc_names = dict(DISCIPLINES)
    proj_names = {p["id"]: p["name"] for p in PROJECTS}
    return disc_names, proj_names


try:  # script execution (tools/ on sys.path) or package import (repo root)
    from baseline_data import BASELINE_OUTCOMES
except ModuleNotFoundError:  # pragma: no cover - fallback for package import
    from tools.baseline_data import BASELINE_OUTCOMES


# Authored instructional content for the first two modules (pilot batch).
# Every other day is explicitly PLANNED: the objective and concepts are
# authored in the module tables, but the lesson activity text is not yet
# written. Generic filler is never generated for an un-authored day.
DAY_CONTENT: dict[str, dict[str, Any]] = {
    "DAY-001": {
        "outcomes": [
            "Trace one Python script from source file to running process, naming CPU, memory, storage and the operating-system boundary",
            "Explain why two processes cannot read each other's memory without the operating system",
            "Predict which layer fails when a data file is missing, empty or too large",
        ],
        "guided": "Read a printed hello.py, then run it under the shell while narrating when the interpreter reads the file, when the process starts and where its variables live.",
        "build": "LAB-001: draw a four-box trace of `python hello.py` (storage -> memory -> CPU -> output) and annotate each arrow with the step it represents.",
        "independent": "Given a script that sums a CSV, predict the failing layer for a missing file, an empty file and a 2 GB file before running any of them.",
        "testing": "Run the three cases; record the actual error layer and correct any prediction that was wrong.",
        "failure": "Rename the data file while the process is running and explain why the already-open handle still works but a fresh open fails.",
        "assessment_evidence": "The learner's four-box trace plus a three-case prediction table that correctly separates storage, memory, CPU, process and OS failures.",
        "integration_checkpoint": "Commit trace.md and the failure table; the file, path and permission vocabulary returns tomorrow.",
        "project_application": "Establishes the process and storage model P-001 (Personal Finance Manager) needs before it reads or writes any ledger file.",
        "recall": [
            "Name the four resources a running process owns.",
            "Where does the operating system sit between a script and the CPU?",
            "Which layer fails when a file is missing?",
        ],
        "transfer_to": "DAY-007",
        "transfer_concept": "process",
        "transfer_reason": "Breakpoint debugging in DAY-007 inspects the same process and memory the learner maps here.",
        "prerequisites": [],
        "concepts_independent": ["process", "operating system"],
    },
    "DAY-002": {
        "outcomes": [
            "Resolve absolute and relative paths and explain why relative paths break when the working directory changes",
            "Read and change file permissions deliberately",
            "Find hidden files and explain why a tool may not see them",
        ],
        "guided": "Walk a project tree in the shell, then flip one file from readable to non-readable and watch the same command fail.",
        "build": "LAB-002: build a small project tree, move files using absolute and relative paths, and set permissions so read.py succeeds and write.py is denied.",
        "independent": "Repair a dataset script that fails only when launched from a different directory, without hard-coding an absolute path.",
        "testing": "Run each command from two working directories, once with a hidden file and once with a permission-restricted file.",
        "failure": "Remove the execute bit from a directory and explain the permission-denied result before restoring it.",
        "assessment_evidence": "The repaired tree plus a command, working-directory and result table that accounts for every failure.",
        "integration_checkpoint": "Commit the repaired tree and table; DAY-004 setup will reuse these path rules.",
        "project_application": "Keeps P-001 ledger files discoverable and protected as the project tree grows.",
        "recall": [
            "Why does a relative path break when the working directory changes?",
            "What does the execute bit mean on a directory?",
            "How do you see a hidden file?",
        ],
        "transfer_to": "DAY-004",
        "transfer_concept": "relative path",
        "transfer_reason": "DAY-004 creates virtual environments and lockfiles using the same project-relative path discipline.",
        "prerequisites": ["DAY-001"],
        "concepts_independent": ["relative path", "file permission"],
    },
    "DAY-003": {
        "outcomes": [
            "Compose commands with pipes and redirection",
            "Read exit codes and branch on them deliberately",
            "Separate a command from its arguments",
        ],
        "guided": "Chain grep, sort and wc to count error lines, then read the exit status after a success and a failure.",
        "build": "LAB-003: write a shell pipeline that filters a CSV, sorts a column and writes a report, then fails with a nonzero exit code on bad input.",
        "independent": "Rewrite a copy-pasted command so it stops on the first failure and explains each exit code.",
        "testing": "Run the pipeline with valid input, malformed input and a missing command; compare exit codes and stderr.",
        "failure": "Drop the pipe and watch a downstream command read the wrong stream; explain the difference between stdout and stderr.",
        "assessment_evidence": "The pipeline plus an exit-code table covering success, malformed input and missing command.",
        "integration_checkpoint": "Commit report.sh; the next day wraps it in a reproducible environment.",
        "project_application": "Gives P-001 a repeatable way to export and inspect ledger summaries.",
        "recall": [
            "What is the difference between a command and its arguments?",
            "What does exit code 0 mean?",
            "How do pipes move data between commands?",
        ],
        "transfer_to": "DAY-004",
        "transfer_concept": "shell",
        "transfer_reason": "DAY-004 drives virtual-environment setup from the same shell and exit-code discipline.",
        "prerequisites": ["DAY-002"],
        "concepts_independent": ["pipe", "exit code"],
    },
    "DAY-004": {
        "outcomes": [
            "Create and activate an isolated virtual environment",
            "Pin dependencies in a lockfile and reinstall from it",
            "Explain why an unpinned install is not reproducible",
        ],
        "guided": "Create a virtual environment, install a pinned package set, freeze it, then rebuild the environment from the freeze in a second folder.",
        "build": "LAB-004: produce a requirements or lockfile, a make setup target and a short README that rebuilds the environment from scratch.",
        "independent": "Break the lockfile with an incompatible pin and decide whether to upgrade the pin or the code; justify the choice.",
        "testing": "Install twice from the lockfile and diff the resolved versions; test the setup script in a clean directory.",
        "failure": "Install a floating version, show the resolved version changes over time, then restore the pinned lockfile.",
        "assessment_evidence": "A clean-room rebuild log plus a lockfile diff proving the environment is reproducible.",
        "integration_checkpoint": "Commit the lockfile and setup target; DAY-005 puts them under version control.",
        "project_application": "Gives P-001 a reproducible environment before its money logic is written.",
        "recall": [
            "What problem does a virtual environment solve?",
            "Why is a floating version not reproducible?",
            "How do you rebuild from a lockfile?",
        ],
        "transfer_to": "DAY-005",
        "transfer_concept": "lockfile",
        "transfer_reason": "DAY-005 commits the lockfile and treats environment changes as reviewable diffs.",
        "prerequisites": ["DAY-003"],
        "concepts_independent": ["virtual environment", "lockfile"],
    },
    "DAY-005": {
        "outcomes": [
            "Create a repository and commit a coherent change with a clear message",
            "Use diffs and branches to keep experiments separate",
            "Merge a branch and resolve a simple conflict",
        ],
        "guided": "Initialise a repository, commit the setup from DAY-004, then create a branch that changes one file and merge it.",
        "build": "LAB-005: commit the P-001 starter with a .gitignore that excludes the virtual environment and secrets; open a branch, make a change and merge it.",
        "independent": "Recover a file deleted in an earlier commit without rewriting history, and explain the recovery path.",
        "testing": "Create a deliberate conflict, resolve it, and verify the merged tree still runs the DAY-004 setup.",
        "failure": "Commit a fake secret, show it in history, then remove it and explain why rotation, not just deletion, is required.",
        "assessment_evidence": "A clean commit graph, a resolved conflict and a secret-removal note.",
        "integration_checkpoint": "Commit the repository with .gitignore and a merge; DAY-006 treats commits as scope records.",
        "project_application": "Makes P-001 changes reviewable and reversible before the finance logic lands.",
        "recall": [
            "What does a commit capture?",
            "How does a branch isolate an experiment?",
            "Why is deleting a committed secret insufficient?",
        ],
        "transfer_to": "DAY-006",
        "transfer_concept": "commit",
        "transfer_reason": "DAY-006 uses commit history as the record of scope and acceptance decisions.",
        "prerequisites": ["DAY-004"],
        "concepts_independent": ["commit", "branch", "merge"],
    },
    "DAY-006": {
        "outcomes": [
            "Turn a vague task into a testable problem statement",
            "Write acceptance criteria that a test can check",
            "State what is explicitly out of scope",
        ],
        "guided": "Rewrite make the budget app better into one problem statement, three acceptance criteria and an out-of-scope list.",
        "build": "LAB-006: write the problem brief and acceptance criteria for a single P-001 feature such as adding a transaction.",
        "independent": "Review a peer brief and mark every criterion that cannot be tested, then rewrite it.",
        "testing": "Check each acceptance criterion against a concrete input/output pair; reject any criterion that admits two readings.",
        "failure": "Accept a vague criterion (works well) and show the ambiguity it creates during testing.",
        "assessment_evidence": "A one-page brief whose every acceptance criterion has a matching test case.",
        "integration_checkpoint": "Commit the brief; DAY-008's gate checks the definition of done against it.",
        "project_application": "Gives P-001 a testable feature brief before implementation.",
        "recall": [
            "What makes an acceptance criterion testable?",
            "Why state out-of-scope items?",
            "How does a problem statement differ from a solution?",
        ],
        "transfer_to": "DAY-008",
        "transfer_concept": "definition of done",
        "transfer_reason": "DAY-008's module gate grades against an explicit definition of done.",
        "prerequisites": ["DAY-005"],
        "concepts_independent": ["acceptance criterion", "definition of done"],
    },
    "DAY-007": {
        "outcomes": [
            "Set a breakpoint and inspect process state step by step",
            "Use environment variables for configuration without committing secrets",
            "Scan a repository for accidental secrets",
        ],
        "guided": "Run a small program under a debugger, set a breakpoint, inspect variables and step over a function call.",
        "build": "LAB-007: debug a failing money-rounding function, then add a secret scan to the repository's pre-commit routine.",
        "independent": "Diagnose a program that works in one shell and fails in another because an environment variable is missing.",
        "testing": "Reproduce the failure with the debugger, confirm the fix, and run the secret scan on a clean tree.",
        "failure": "Introduce a fake API key, let the scan catch it, and explain the difference between a secret in code and a secret in the environment.",
        "assessment_evidence": "A debugger session log, the fix, and a clean secret-scan result.",
        "integration_checkpoint": "Commit the fix and the scan hook; DAY-008 assesses debugging and secret hygiene.",
        "project_application": "Protects P-001 from committed credentials and makes its failures diagnosable.",
        "recall": [
            "What does a breakpoint let you inspect?",
            "Why keep secrets out of the repository?",
            "What does a secret scan look for?",
        ],
        "transfer_to": "DAY-008",
        "transfer_concept": "secret scanning",
        "transfer_reason": "DAY-008 assesses secret hygiene using the scan added here.",
        "prerequisites": ["DAY-001", "DAY-004"],
        "concepts_independent": ["breakpoint", "environment variable"],
    },
    "DAY-008": {
        "outcomes": [
            "Demonstrate a reproducible setup, version-control habit, debugging routine and secret hygiene in one project",
            "Explain each foundation choice and its failure mode",
            "Pass the module gate without assistance",
        ],
        "guided": "Run the gate checklist against the P-001 starter: rebuild the environment, show the commit graph, debug one planted bug and clear the secret scan.",
        "build": "LAB-008: assemble the foundations portfolio: setup script, repository, debug log and scan result in one folder.",
        "independent": "Given a broken starter, find and fix the setup, permission, git and secret problems without a checklist.",
        "testing": "Verify the gate checklist end to end from a clean checkout.",
        "failure": "Remove one foundation (for example the lockfile) and show which later step breaks.",
        "assessment_evidence": "A signed gate checklist with reproducible commands and observed results for all four foundations.",
        "integration_checkpoint": "Commit the gate evidence; M02 begins with variables and types.",
        "project_application": "Certifies the environment, version-control and secret baseline P-001 needs.",
        "recall": [
            "Which four foundations does this gate check?",
            "How do you prove reproducibility?",
            "What is the first thing to check when setup fails?",
        ],
        "transfer_to": "P-001:M-01",
        "transfer_concept": "reproducibility",
        "transfer_reason": "The gate certifies the reproducible baseline P-001:M-01 builds on.",
        "prerequisites": ["DAY-004", "DAY-005", "DAY-007"],
        "concepts_independent": ["reproducibility", "version control", "debugging", "secret hygiene"],
    },
    "DAY-009": {
        "outcomes": [
            "Choose correct types for money, counts and text",
            "Predict the result type of an expression before running it",
            "Explain how assignment binds a value while comparison checks equality between expressions",
        ],
        "guided": "Evaluate a set of expressions by hand, then check them in the interpreter, including integer division and string concatenation.",
        "build": "LAB-009: write typed variable declarations and expressions for a P-001 transaction record and assert the expected types.",
        "independent": "Find three expressions in a starter that rely on implicit coercion and make the types explicit.",
        "testing": "Test boundary values (zero, negative, very large) for each numeric type and record the result type.",
        "failure": "Divide by zero and concatenate a string with an int; explain each error and the correct fix.",
        "assessment_evidence": "A type table for every P-001 field plus a passing assertion script.",
        "integration_checkpoint": "Commit the typed transaction model; DAY-010 adds decisions and loops over it.",
        "project_application": "Defines the typed transaction record P-001:M-01 needs before any money math.",
        "recall": [
            "Why is a float a poor choice for money?",
            "What is the difference between assignment and comparison?",
            "How do you predict an expression's type?",
        ],
        "transfer_to": "DAY-011",
        "transfer_concept": "variable",
        "transfer_reason": "DAY-011 decomposes the same typed variables into functions.",
        "prerequisites": ["DAY-008"],
        "concepts_independent": ["variable", "type"],
    },
    "DAY-010": {
        "outcomes": [
            "Write conditions that cover every branch",
            "Write loops with a guaranteed termination condition",
            "Use an accumulator to update a running total across each loop iteration",
        ],
        "guided": "Trace a loop that sums transactions by hand, then run it and compare each step with the trace.",
        "build": "LAB-010: implement filter_transactions and running_balance with explicit termination and an accumulator.",
        "independent": "Rewrite a loop that can run forever so termination is provable, and add a test for the empty list.",
        "testing": "Test empty input, one item, all items excluded and a boundary threshold.",
        "failure": "Remove the loop's update step and observe the hang; explain why the guard alone is insufficient.",
        "assessment_evidence": "A hand trace matched to program output plus tests for empty, single and boundary inputs.",
        "integration_checkpoint": "Commit the loop functions; DAY-013 aggregates with them.",
        "project_application": "Lets P-001 filter and total transactions without silent infinite loops.",
        "recall": [
            "What guarantees a loop terminates?",
            "How does an accumulator change across iterations?",
            "Which branch is missed by an if without else?",
        ],
        "transfer_to": "DAY-013",
        "transfer_concept": "loop",
        "transfer_reason": "DAY-013 builds collection aggregation on the same iteration and accumulator pattern.",
        "prerequisites": ["DAY-009"],
        "concepts_independent": ["conditional", "loop", "accumulator"],
    },
    "DAY-011": {
        "outcomes": [
            "Decompose a task into small pure functions",
            "Pass parameters and return values without hidden global state",
            "Explain why a pure function is easier to test",
        ],
        "guided": "Split a 30-line script into three functions and show that each can be tested alone.",
        "build": "LAB-011: implement add_transaction, summarize and format_amount as pure functions with typed parameters.",
        "independent": "Refactor a function that both mutates global state and returns a value into pure input/output form.",
        "testing": "Test each function with valid, boundary and invalid arguments.",
        "failure": "Introduce a global counter and show how it makes two tests interfere; remove it.",
        "assessment_evidence": "Three pure functions with unit tests and a before/after refactor note.",
        "integration_checkpoint": "Commit the functions; DAY-012 states their preconditions and postconditions.",
        "project_application": "Gives P-001:M-01 a testable function layer.",
        "recall": [
            "What makes a function pure?",
            "Why avoid hidden global state?",
            "How do parameters and return values travel?",
        ],
        "transfer_to": "DAY-012",
        "transfer_concept": "function",
        "transfer_reason": "DAY-012 formalises the preconditions and postconditions of the functions written here.",
        "prerequisites": ["DAY-009", "DAY-010"],
        "concepts_independent": ["function", "parameter", "pure function"],
    },
    "DAY-012": {
        "outcomes": [
            "State preconditions and postconditions for a function",
            "Identify an invariant that must hold before and after a call",
            "Find the edge case that breaks an invariant",
        ],
        "guided": "Annotate a money-transfer function with its precondition, postcondition and invariant, then test each.",
        "build": "LAB-012: add assertions and tests for the invariants of the P-001 transaction functions.",
        "independent": "Break one invariant on purpose, find the failing test, and decide whether the code or the invariant is wrong.",
        "testing": "Test the boundary that violates each precondition and confirm the postcondition still holds for valid input.",
        "failure": "Allow a negative transfer amount and show the invariant that fails downstream.",
        "assessment_evidence": "A function contract table plus tests that fail when each invariant is broken.",
        "integration_checkpoint": "Commit the contracts; DAY-020's gate reuses them as correctness criteria.",
        "project_application": "Protects P-001 money logic with explicit invariants.",
        "recall": [
            "What is the difference between a precondition and a postcondition?",
            "What is an invariant?",
            "Which edge case breaks a typical balance invariant?",
        ],
        "transfer_to": "DAY-020",
        "transfer_concept": "invariant",
        "transfer_reason": "DAY-020's gate grades correctness against the invariants defined here.",
        "prerequisites": ["DAY-011"],
        "concepts_independent": ["invariant", "precondition", "postcondition"],
    },
    "DAY-013": {
        "outcomes": [
            "Choose a list or dictionary for a task and justify it",
            "Iterate and aggregate without mutating the source",
            "Group records by a key",
        ],
        "guided": "Group transactions by category with a dictionary and compare the result with a list-based version.",
        "build": "LAB-013: implement group_by_category and totals_by_category returning new collections.",
        "independent": "Rewrite an aggregation that mutates its input so the input is unchanged, and prove it with a test.",
        "testing": "Test empty, single-group and many-group inputs; assert the input is unchanged.",
        "failure": "Mutate a list while iterating it and explain the skipped or repeated elements.",
        "assessment_evidence": "Two aggregation functions plus tests that assert inputs are not mutated.",
        "integration_checkpoint": "Commit the aggregation; DAY-014 reviews the logic end to end.",
        "project_application": "Produces the per-category totals P-001 displays.",
        "recall": [
            "When is a dictionary better than a list?",
            "Why avoid mutating while iterating?",
            "How do you group records by a key?",
        ],
        "transfer_to": "DAY-014",
        "transfer_concept": "aggregation",
        "transfer_reason": "DAY-014's integration review traces the aggregation built here.",
        "prerequisites": ["DAY-010", "DAY-011"],
        "concepts_independent": ["list", "dictionary", "grouping"],
    },
    "DAY-014": {
        "outcomes": [
            "Trace a multi-function program from input to output",
            "Explain a decomposition choice and its trade-off",
            "Find the earliest point where a wrong result appears",
        ],
        "guided": "Trace a transaction pipeline on paper, marking the value at each function boundary.",
        "build": "LAB-014: integrate the DAY-009 to DAY-013 functions into one program and record a trace for a sample input.",
        "independent": "Given a wrong total, locate the first function whose output diverges from the hand trace.",
        "testing": "Re-run the trace on an empty input and a boundary input; confirm the program stops with a clear error.",
        "failure": "Reverse two function calls and show how the trace reveals the wrong order.",
        "assessment_evidence": "A completed trace table plus a located and fixed defect.",
        "integration_checkpoint": "Commit the integrated program; DAY-015 generalises the trace into an algorithm.",
        "project_application": "Proves the P-001 logic pipeline is correct before packaging.",
        "recall": [
            "Where do you look first when a total is wrong?",
            "What does a trace record at each boundary?",
            "How does decomposition affect testability?",
        ],
        "transfer_to": "DAY-015",
        "transfer_concept": "trace",
        "transfer_reason": "DAY-015 uses the trace table to write pseudocode for a new algorithm.",
        "prerequisites": ["DAY-012", "DAY-013"],
        "concepts_independent": ["trace", "decomposition"],
    },
    "DAY-015": {
        "outcomes": [
            "Write clear pseudocode that lists algorithm steps before implementation",
            "Reason about an algorithm's steps and rough cost",
            "Translate pseudocode into tested code",
        ],
        "guided": "Write pseudocode for finding the largest transaction, trace it, then implement it.",
        "build": "LAB-015: design and implement top_n_by_amount from pseudocode, including ties and n larger than the list.",
        "independent": "Compare two algorithms for the same task by step count and choose one with a written justification.",
        "testing": "Test ties, n=0, n greater than length and negative amounts.",
        "failure": "Use a comparison that ignores ties and show the wrong output; fix it and add a test.",
        "assessment_evidence": "Pseudocode, a step-count comparison and tests for ties and boundaries.",
        "integration_checkpoint": "Commit the algorithm; DAY-020's gate checks edge-case coverage.",
        "project_application": "Adds ranked spending views to P-001.",
        "recall": [
            "Why write pseudocode first?",
            "What is a rough cost estimate?",
            "Which boundary breaks a top-n function?",
        ],
        "transfer_to": "DAY-020",
        "transfer_concept": "algorithm",
        "transfer_reason": "DAY-020's gate tests the edge cases of the algorithms built in M02.",
        "prerequisites": ["DAY-014"],
        "concepts_independent": ["algorithm", "pseudocode", "complexity intuition"],
    },
    "DAY-016": {
        "outcomes": [
            "Compute percentages and rates correctly",
            "Choose a rounding rule deliberately",
            "Explain why binary floating point misrepresents money",
        ],
        "guided": "Compute a discount and a tax rate by hand, then compare with float and Decimal results.",
        "build": "LAB-016: implement apply_rate and percent_of with an explicit rounding policy.",
        "independent": "Find a percentage calculation that rounds differently from the stated policy and fix it.",
        "testing": "Test 0%, 100%, a repeating fraction and a negative amount.",
        "failure": "Show that 0.1 + 0.2 != 0.3 and explain the representation error.",
        "assessment_evidence": "A rounding-policy note plus tests that pin the chosen rule.",
        "integration_checkpoint": "Commit the rate functions; DAY-017 replaces float money with Decimal.",
        "project_application": "Gives P-001 correct tax and discount math.",
        "recall": [
            "Why does 0.1 + 0.2 differ from 0.3?",
            "When do you round?",
            "How do percentage and rate differ?",
        ],
        "transfer_to": "DAY-017",
        "transfer_concept": "rounding",
        "transfer_reason": "DAY-017 applies the rounding policy to decimal money.",
        "prerequisites": ["DAY-009"],
        "concepts_independent": ["percentage", "rounding"],
    },
    "DAY-017": {
        "outcomes": [
            "Represent money with Decimal and a currency",
            "Apply a stated rounding policy consistently",
            "Avoid mixing float and Decimal",
        ],
        "guided": "Convert a float price to Decimal, add tax with the policy, and compare the two results.",
        "build": "LAB-017: implement the P-001 money type with Decimal, currency and bankers rounding, and reject float inputs.",
        "independent": "Audit the M02 code for float money and replace every occurrence with Decimal.",
        "testing": "Test exact cents, half-cent boundaries, large amounts and mixed currencies.",
        "failure": "Mix a float into a Decimal sum and show the type error or silent precision loss.",
        "assessment_evidence": "A money-type implementation with boundary tests and a float-audit note.",
        "integration_checkpoint": "Commit the money type; DAY-019 reviews the maths.",
        "project_application": "Makes P-001:M-01 totals exact to the cent.",
        "recall": [
            "Why use Decimal for money?",
            "What is bankers rounding?",
            "Where can a float sneak into a total?",
        ],
        "transfer_to": "DAY-020",
        "transfer_concept": "decimal",
        "transfer_reason": "DAY-020's gate checks money precision.",
        "prerequisites": ["DAY-016"],
        "concepts_independent": ["decimal", "currency", "bankers rounding"],
    },
    "DAY-018": {
        "outcomes": [
            "Compute mean, median and variance by hand and in code",
            "Explain what a sample is and why it matters",
            "Choose a summary statistic that fits the question",
        ],
        "guided": "Compute mean and median for a small ledger by hand, then compare with code and a skewed dataset.",
        "build": "LAB-018: implement summary statistics for transaction amounts with tests.",
        "independent": "Explain why mean and median disagree on a skewed ledger and which to report.",
        "testing": "Test a single value, all-equal values and a heavily skewed set.",
        "failure": "Divide by zero for an empty sample and define the intended behaviour.",
        "assessment_evidence": "Hand calculations matched to code plus a note on mean versus median.",
        "integration_checkpoint": "Commit the statistics; DAY-019 reviews the maths module.",
        "project_application": "Adds spending summaries to P-001.",
        "recall": [
            "When does the median beat the mean?",
            "What is a sample?",
            "What does variance measure?",
        ],
        "transfer_to": "DAY-019",
        "transfer_concept": "variance",
        "transfer_reason": "DAY-019 reviews variance and the other summary statistics with the money and rate work.",
        "prerequisites": ["DAY-016"],
        "concepts_independent": ["mean", "median", "variance"],
    },
    "DAY-019": {
        "outcomes": [
            "Integrate money, rates, rounding and statistics in one review",
            "Check a reported figure against a hand calculation",
            "Explain a regression in a numeric result",
        ],
        "guided": "Recompute a monthly summary from the ledger by hand and compare with the program.",
        "build": "LAB-019: produce a review report comparing money precision, rates and statistics against hand checks.",
        "independent": "Introduce a rounding regression, detect it from the report, and fix it.",
        "testing": "Re-run all numeric tests after the fix; confirm no other figure changed.",
        "failure": "Change the rounding policy silently and show how the review catches it.",
        "assessment_evidence": "A review report with hand calculations, a detected regression and the fix.",
        "integration_checkpoint": "Commit the review; DAY-020's gate uses it as evidence.",
        "project_application": "Validates P-001's financial summary end to end.",
        "recall": [
            "How do you check a reported total?",
            "What is a numeric regression?",
            "Which policy change affects every total?",
        ],
        "transfer_to": "DAY-020",
        "transfer_concept": "statistics",
        "transfer_reason": "DAY-020's gate uses the review evidence.",
        "prerequisites": ["DAY-017", "DAY-018"],
        "concepts_independent": ["regression", "evaluation"],
    },
    "DAY-020": {
        "outcomes": [
            "Demonstrate correct logic, edge cases, precision and statistics without assistance",
            "Defend every numeric policy choice",
            "Pass the M02 gate by solving an unseen task and defending each result",
        ],
        "guided": "Run the gate checklist: invariants, edge cases, money precision and a statistical summary.",
        "build": "LAB-020: assemble the P-001:M-01 deliverable: CLI finance logic with decimal money and summary math.",
        "independent": "Given a broken ledger implementation, find the logic, precision and statistics defects and fix them.",
        "testing": "Run the full test suite from a clean checkout and confirm the gate checklist.",
        "failure": "Remove the rounding policy and show which gate check fails.",
        "assessment_evidence": "A signed gate checklist with passing tests for logic, edge cases, precision and statistics.",
        "integration_checkpoint": "Commit the P-001:M-01 deliverable; M03 packages it.",
        "project_application": "Completes P-001:M-01 (CLI finance logic with decimal money and summary math).",
        "recall": [
            "Which four checks does this gate run?",
            "How do you prove money precision?",
            "What is the first sign of a logic defect?",
        ],
        "transfer_to": "P-001:M-02",
        "transfer_concept": "correctness",
        "transfer_reason": "P-001:M-02 packages the certified logic and must keep these correctness properties.",
        "prerequisites": ["DAY-012", "DAY-015", "DAY-017", "DAY-019"],
        "concepts_independent": ["correctness", "precision", "statistics"],
    },
}


# Canonical package locations for the authored M01/M02 days. These paths are
# generated into DAY-MAP.csv so lesson files cannot become disconnected from
# the planning model.
for _day_number in range(1, 21):
    _day_id = f"DAY-{_day_number:03d}"
    _module_slug = (
        "m01-computer-and-engineering-foundations"
        if _day_number <= 8
        else "m02-programming-logic-and-mathematics"
    )
    DAY_CONTENT[_day_id]["lesson_path"] = (
        f"book/stage-a-foundations/{_module_slug}/day-{_day_number:03d}/README.md"
    )


# Pilot lesson batch: DAY-021..DAY-025. These records are the canonical source
# for the generated DAY-MAP rows and must stay in sync with the lesson files
# under book/stage-a-foundations/m03-python-engineering/.
DAY_CONTENT.update({
    "DAY-021": {
        "outcomes": [
            "Classify transaction values as int, float, str, bool or None and explain the type each value carries",
            "Predict whether a value is truthy or falsy before running a condition",
            "Validate a transaction amount with explicit None, zero and empty-string checks",
        ],
        "guided": "Inspect a small transaction record in the Python interpreter, print each value with type(), convert numeric text with int() or float(), and run conditions against 0, empty text, None, the text 0 and a negative amount.",
        "build": "LAB-021: build validate_amount_cents(value) and describe_transaction(amount_cents, note) so that None, zero, empty text and numeric text are handled deliberately, then print a type and truthiness table for every case.",
        "independent": "Extend the validator to reject negative amounts and non-integer text while still accepting zero, then explain why if amount_cents: is the wrong check for a valid zero.",
        "testing": "Run the validator with normal, invalid and boundary inputs including 0, -1, an empty string, None, the text 12 and the text abc; compare every result with the truthiness table.",
        "failure": "Replace the explicit None check with if not value: and observe that zero and empty text fail for different reasons; restore the explicit checks.",
        "assessment_evidence": "A type-and-truthiness table, the passing validator tests and a short note explaining why zero is valid but None is missing.",
        "integration_checkpoint": "Commit validate_amount_cents.py and the truthiness table; DAY-022 formats the accepted values as text.",
        "project_application": "Defines the validation rules P-001 needs before a transaction amount or description enters the ledger.",
        "recall": [
            "Why is None different from zero and from an empty string?",
            "Which values are falsy in Python and why can that surprise a validator?",
            "When should a numeric string be converted, and what can go wrong?",
        ],
        "transfer_from": "Prior build: DAY-020",
        "transfer_to": "P-001:M-02",
        "transfer_concept": "truthiness",
        "transfer_reason": "The validator's explicit truthiness rules become the input contract for P-001:M-02.",
        "prerequisites": ["DAY-020"],
        "concepts_independent": ["int", "float", "str", "bool", "None", "truthiness"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-021/README.md",
    },
    "DAY-022": {
        "outcomes": [
            "Slice and index transaction descriptions without losing Unicode characters",
            "Format amounts, names and multilingual descriptions with f-strings",
            "Explain the difference between text, its encoded bytes and a decoding error",
        ],
        "guided": "Build a receipt line from a description, an integer cent amount and a currency code; inspect len() for text and bytes, then decode a UTF-8 byte sequence and a deliberately wrong encoding.",
        "build": "LAB-022: build clean_description, truncate and format_receipt functions that preserve accented letters and emoji, then print one receipt for an English name and one for a multilingual name.",
        "independent": "Add a safe receipt label that truncates a long description by characters without cutting a newline escape, and explain why the encoded byte length can differ from the visible character count.",
        "testing": "Test normal ASCII, accented text, emoji, escaped newlines, an empty description and a too-long description at the truncation boundary; record the text and byte lengths.",
        "failure": "Slice an encoded byte string instead of the text, decode with the wrong encoding, and explain the mojibake or UnicodeDecodeError before restoring text-level slicing.",
        "assessment_evidence": "A receipt pair, a text-versus-bytes table and a passing set of formatting tests.",
        "integration_checkpoint": "Commit text_tools.py and the receipt examples; DAY-023 collects the formatted descriptions in a list.",
        "project_application": "Makes P-001 transaction descriptions and receipt lines readable and safe for names beyond plain ASCII.",
        "recall": [
            "What does a string index count, and how is that different from UTF-8 bytes?",
            "Why does an f-string make formatting easier to read than concatenation?",
            "What causes a UnicodeDecodeError and what should you check first?",
        ],
        "transfer_from": "Prior build: DAY-021 (typed values become text)",
        "transfer_to": "DAY-081",
        "transfer_concept": "string",
        "transfer_reason": "DAY-081 deepens the same text, encoding and locale foundations in internationalization.",
        "prerequisites": [],
        "concepts_independent": ["string", "Unicode", "encoding", "f-string"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-022/README.md",
    },
    "DAY-023": {
        "outcomes": [
            "Index, slice and update a list of transaction dictionaries without losing records",
            "Choose a tuple for a fixed category definition and a list for mutable transaction rows",
            "Rewrite a loop that filters transactions as a readable list comprehension",
        ],
        "guided": "Build a small list of transaction rows, print selected slices, append and update a row, and compare a named tuple-like constant with a mutable list before writing the same filter as a loop and a comprehension.",
        "build": "LAB-023: build transaction, add_transaction, remove_zero_amounts, total_cents and large_transactions so the same ledger supports indexing, slicing, iteration and a comprehension.",
        "independent": "Add a function that returns a new list with notes shortened but leaves the original rows unchanged, then demonstrate the alias problem with a second variable that points at the same list.",
        "testing": "Test an empty list, one row, several rows, a slice at both boundaries, an update, a removal and a comprehension filter; verify the original and copied lists separately.",
        "failure": "Assign copy = rows instead of copy = list(rows), mutate the copy and observe the original change; explain aliasing and fix the copy.",
        "assessment_evidence": "A worked transaction list, a loop-to-comprehension comparison and tests that prove the original list survives a copy-and-edit task.",
        "integration_checkpoint": "Commit transactions.py and the list-versus-tuple note; DAY-024 indexes the same rows by category.",
        "project_application": "Gives P-001 a mutable transaction collection and a stable category order for later summaries.",
        "recall": [
            "When should you use a tuple instead of a list?",
            "What does a slice copy, and what does it not copy?",
            "Why is a list comprehension easier to review than a loop with append?",
        ],
        "transfer_from": "Prior build: DAY-013",
        "transfer_to": "P-001:M-02",
        "transfer_concept": "list",
        "transfer_reason": "The transaction list becomes the working data shape that P-001:M-02 packages and tests.",
        "prerequisites": ["DAY-013"],
        "concepts_independent": ["list", "tuple", "slice", "comprehension"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-023/README.md",
    },
    "DAY-024": {
        "outcomes": [
            "Index transactions by category and account id with dictionaries",
            "Look up a missing key safely and explain the difference between get() and square brackets",
            "Deduplicate account identifiers with a set and test membership",
        ],
        "guided": "Group the DAY-023 transaction rows by category with a dictionary, compute a total per category, collect account ids in a set and compare a missing-key lookup using get() with a raising lookup.",
        "build": "LAB-024: build index_by_category, category_totals, account_ids and require_category so a finance summary can look up groups without scanning every row.",
        "independent": "Add a tuple key index by account id and category, then decide whether a dictionary or a set is the better structure for checking whether an account has any transactions.",
        "testing": "Test an empty ledger, one category, several categories, a missing category, duplicate account ids and a tuple key; confirm the chosen structure returns the expected membership and totals.",
        "failure": "Use a list as a dictionary key and observe TypeError; replace it with a tuple and explain why hashable keys matter without depending on implementation details.",
        "assessment_evidence": "A category index, a category-total table, a deduplicated account set and tests for missing and duplicate keys.",
        "integration_checkpoint": "Commit indexes.py and the structure-selection note; DAY-025 combines lists, dictionaries and sets in one report.",
        "project_application": "Lets P-001 group spending by category and find account-level summaries without repeated full scans.",
        "recall": [
            "When is a dictionary a better choice than a list of rows?",
            "What does a set guarantee that a list does not?",
            "Why must a dictionary key be hashable?",
        ],
        "transfer_from": "Prior build: DAY-023",
        "transfer_to": "DAY-045",
        "transfer_concept": "dict",
        "transfer_reason": "DAY-045 revisits sets and uniqueness after the dictionary index built here.",
        "prerequisites": [],
        "concepts_independent": ["dict", "set", "key", "hashing"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-024/README.md",
    },
    "DAY-025": {
        "outcomes": [
            "Integrate types, strings, sequences and mappings in one finance summary program",
            "Validate normal, invalid and boundary transactions and report each failure",
            "Explain mutation, aliasing and immutability with one concrete example from the build",
        ],
        "guided": "Rebuild a small finance report from memory: validate raw transaction dictionaries, normalize descriptions, append accepted rows, group totals by category and print a readable report with account ids.",
        "build": "LAB-025: build finance_basics.py with validate_transaction, normalize_transaction, summarize and format_report, then run the supplied normal, invalid and boundary cases.",
        "independent": "Add a monthly filter and a largest-expense field without changing the public function signatures, then fix one seeded alias defect and one seeded missing-key defect.",
        "testing": "Run an empty ledger, two normal rows, a negative amount, a non-integer amount, an empty note, a duplicate account and a boundary amount; compare each result with the acceptance criteria.",
        "failure": "Copy the transaction list with copy = rows, append an invalid row and observe the original report change; replace the alias with an explicit list copy and rerun every test.",
        "assessment_evidence": "A working finance report, a test log covering normal, invalid and boundary rows, and a short explain-back of mutation and aliasing.",
        "integration_checkpoint": "Commit finance_basics.py with passing tests; P-001:M-02 packages this module and DAY-026 decomposes it into functions with clearer arguments.",
        "project_application": "Produces the first coherent P-001 Python basics slice: validated transactions, category totals and a readable summary.",
        "recall": [
            "Which data structure holds the ledger, and which one indexes it?",
            "How do you prove that a copy is independent from the original list?",
            "What makes a transaction invalid instead of merely empty?",
        ],
        "transfer_from": "Prior build: DAY-021, DAY-022, DAY-023, DAY-024",
        "transfer_to": "P-001:M-02",
        "transfer_concept": "mutation",
        "transfer_reason": "P-001:M-02 packages and tests the same mutation and validation behavior in a reusable module.",
        "prerequisites": [],
        "concepts_independent": ["mutation", "aliasing", "immutability"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-025/README.md",
    },
})

# Authored M03 Python engineering batch: DAY-026..DAY-030. These records
# drive both the generated day map and the lesson-package inventory.
DAY_CONTENT.update({
    "DAY-026": {
        "learning_objective": "Design function interfaces and avoid scope pitfalls.",
        "outcomes": [
            "Create a function with required positional parameters and a deliberate default argument",
            "Choose positional and keyword calls so that values cannot be confused",
            "Explain local scope and use a closure to create a reusable category-specific report function",
        ],
        "guided": "Build format_amount, make_transaction, category_total and only_account; then create two category reporters with closures and compare positional, keyword and default argument calls.",
        "build": "LAB-026: implement explicit finance function contracts, non-mutating queries and a closure that remembers a selected category.",
        "independent": "Add a keyword-only include_pending flag and a currency-aware formatter; explain why public function defaults are part of an interface contract.",
        "testing": "Test zero, negative and boolean cents, missing text, default and explicit arguments, category totals, account filtering, empty inputs and two independent closures.",
        "failure": "Swap two same-typed positional arguments and observe the wrong result; restore a keyword call and verify the contract with tests.",
        "assessment_evidence": "A tested function module, tests for invalid and boundary inputs, two independent category reporters and an explain-back of local scope and closures.",
        "integration_checkpoint": "Commit the function module and tests; DAY-027 separates reusable ledger and reporting functions into importable modules.",
        "project_application": "Decomposes P-001 transaction validation and reporting into small reusable functions with explicit input and output contracts.",
        "recall": ["What is the difference between a parameter and an argument?", "Why should mutable objects not be used as default arguments?", "How can a closure remember a value after its outer function returns?"],
        "transfer_from": "Prior build: DAY-025",
        "transfer_to": "DAY-031",
        "transfer_concept": "closure",
        "transfer_reason": "DAY-031 revisits the closure created here while integrating Python structure and higher-order behaviour.",
        "prerequisites": ["DAY-025"],
        "concepts_independent": ["positional argument", "keyword argument", "default argument", "scope", "closure"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-026/README.md",
    },
    "DAY-027": {
        "learning_objective": "Structure code into importable modules with clear boundaries.",
        "outcomes": [
            "Create separate modules for finance functions with clear responsibilities",
            "Use a public function without triggering the program's command-line entry point",
            "Explain module search paths, package boundaries and how to avoid circular imports",
        ],
        "guided": "Create ledger.py for data operations, reporting.py for presentation and main.py as the entry point; add an __init__.py package boundary and inspect imports from the repository root.",
        "build": "LAB-027: split a finance script into ledger, reporting and entry-point modules with one-directional imports and stable public functions.",
        "independent": "Add validation.py and a package-level public API; make both ledger and reporting depend on validation without importing each other.",
        "testing": "Test module imports, stable public function results, non-mutating ledger updates and that importing main does not print or run the application.",
        "failure": "Add a top-level print to main.py and import it from a test; observe the unexpected output and move application work behind the __main__ guard.",
        "assessment_evidence": "A three-module application, dependency diagram, import and entry-point tests, and a note explaining the module search path.",
        "integration_checkpoint": "Commit ledger.py, reporting.py and main.py; DAY-028 adds explicit domain errors at the module boundaries.",
        "project_application": "Creates the first maintainable module boundary for P-001, separating ledger operations from report formatting.",
        "recall": ["What happens when Python imports a module for the first time?", "Why use the __main__ guard?", "How can a circular import be removed by changing dependency direction?"],
        "transfer_from": "Prior build: DAY-026",
        "transfer_to": "DAY-093",
        "transfer_concept": "import",
        "transfer_reason": "DAY-093 reuses import boundaries when the course introduces browser-side ES modules and bundling.",
        "prerequisites": ["DAY-026"],
        "concepts_independent": ["module", "package", "import", "namespace"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-027/README.md",
    },
    "DAY-028": {
        "learning_objective": "Handle failures precisely without swallowing errors.",
        "outcomes": [
            "Handle invalid transaction input with a specific domain exception",
            "Explain how exception chaining preserves useful conversion context",
            "Choose between fail-fast loading and collecting rejected input records",
        ],
        "guided": "Implement InvalidTransactionError and a parser for category, integer cents and account ID; compare a strict loader with a safe loader that records rejected line numbers.",
        "build": "LAB-028: parse transaction rows, raise a domain-specific error, chain conversion causes and implement strict and collect-errors loading policies.",
        "independent": "Add optional line-number context and a batch rejection threshold while ensuring unexpected programming errors remain visible.",
        "testing": "Test valid rows, missing and extra fields, empty values, non-integer and negative amounts, exception causes, strict failure and safe rejection reports.",
        "failure": "Catch Exception around the entire loader and hide a seeded KeyError; replace the broad handler with the exact expected exception types.",
        "assessment_evidence": "A parser, custom exception, strict and safe loaders, tests for expected and unexpected failures and a written policy comparison.",
        "integration_checkpoint": "Commit the parser and loader tests; DAY-029 uses context managers to manage the files those loaders consume.",
        "project_application": "Makes P-001 imports report invalid transactions precisely instead of silently corrupting or discarding ledger data.",
        "recall": ["When should a function raise rather than return a sentinel?", "What information does exception chaining preserve?", "When is collecting invalid rows safer than stopping immediately?"],
        "transfer_from": "Prior build: DAY-026 and DAY-027",
        "transfer_to": "P-001:M-02",
        "transfer_concept": "exception",
        "transfer_reason": "The P-001 module needs explicit failure contracts before its file and persistence boundaries are expanded.",
        "prerequisites": ["DAY-026", "DAY-027"],
        "concepts_independent": ["exception", "try/except", "raise", "custom exception"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-028/README.md",
    },
    "DAY-029": {
        "learning_objective": "Release files and connections reliably under failure.",
        "outcomes": [
            "Use a context manager and explicit encoding to open text files",
            "Explain how the with statement guarantees cleanup when an exception occurs",
            "Implement reliable read and write helpers without swallowing file errors",
        ],
        "guided": "Use pathlib.Path.open inside with blocks to read UTF-8 transaction lines, write a report and count lines without retaining an open handle.",
        "build": "LAB-029: implement UTF-8 file read and write helpers with context managers and tests for normal, empty, missing and exceptional paths.",
        "independent": "Write a report to a temporary sibling file and replace the destination only after the write succeeds; explain resource cleanup versus atomic replacement.",
        "testing": "Test UTF-8 text, empty files, multiple lines, missing files, exceptions during writing and preservation of the previous report on a failed atomic write.",
        "failure": "Remove the with block, observe the file remains open after an early return, then restore the context manager and verify the handle is released.",
        "assessment_evidence": "Tested read and write helpers, exceptional-exit evidence and a short explanation of the context-manager protocol.",
        "integration_checkpoint": "Commit file helpers and tests; DAY-030 streams records without materializing a complete input list.",
        "project_application": "Ensures P-001 ledger and report files are closed reliably and their encoding is explicit.",
        "recall": ["When does __exit__ run?", "Why should a file encoding be explicit?", "Why is a missing file different from an empty file?"],
        "transfer_from": "Prior build: DAY-028",
        "transfer_to": "P-001:M-02",
        "transfer_concept": "context manager",
        "transfer_reason": "The P-001 module uses the same resource-lifetime rule for every file boundary.",
        "prerequisites": ["DAY-028"],
        "concepts_independent": ["context manager", "with statement", "resource leak"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-029/README.md",
    },
    "DAY-030": {
        "learning_objective": "Process large sequences without unnecessary memory use.",
        "outcomes": [
            "Explain the iterable and iterator protocols and recognize iterator exhaustion",
            "Write a generator that yields valid transaction rows without building a second list",
            "Use lazy iteration to calculate running totals and limit how much input is consumed",
        ],
        "guided": "Implement a valid-row generator, a running category-total generator and a take helper; pass a one-pass iterator and observe each yielded value.",
        "build": "LAB-030: stream valid finance transactions and cumulative category totals while consuming only the requested number of source records.",
        "independent": "Create iter_csv_transactions(path) that yields parsed rows under a context manager and can be closed safely when a consumer stops early.",
        "testing": "Test empty and one-pass inputs, invalid rows, generator exhaustion, running totals, zero limit and exact source-consumption counts.",
        "failure": "Replace yield with a list-building implementation and observe the eager allocation; then make take consume one extra item, observe the extra source read and restore the stopping boundary.",
        "assessment_evidence": "A lazy transaction pipeline, tests proving bounded consumption and a comparison of list materialization with generator processing.",
        "integration_checkpoint": "Commit the streaming helpers and tests; DAY-031 integrates functions, modules, errors, files and iteration into the Python structure review.",
        "project_application": "Prepares P-001 to process larger transaction imports without keeping every intermediate collection in memory.",
        "recall": ["What does next() return when an iterator is exhausted?", "When does a generator function execute its body?", "Why can a one-pass iterator not be restarted?"],
        "transfer_from": "Prior build: DAY-023 and DAY-029",
        "transfer_to": "DAY-031",
        "transfer_concept": "generator",
        "transfer_reason": "DAY-031 reuses the generator pipeline while integrating Python structure, validation and resource management.",
        "prerequisites": ["DAY-023", "DAY-029"],
        "concepts_independent": ["iterator", "generator", "lazy evaluation"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-030/README.md",
    },

    "DAY-031": {
        "learning_objective": "Integrate Python functions, modules, exceptions, resources and iteration into a tested application.",
        "outcomes": [
            "Explain how a Python application is divided into modules with clear responsibilities",
            "Trace validated transaction data through parsing, domain logic and reporting without hiding failures",
            "Use context-managed file access and one-pass iteration safely",
            "Run focused tests and explain one deliberate failure and its repair",
        ],
        "guided": "Assemble a small finance import pipeline from separate validation, parsing and reporting modules; use explicit domain errors, a context-managed CSV reader and a generator; then test the public entry point.",
        "build": "LAB-031: integrate a multi-module transaction import pipeline with explicit errors, safe file handling, lazy processing and tests.",
        "independent": "Add a new optional transaction field and a report filter without creating circular imports, leaking file handles or changing the behaviour of existing valid input.",
        "testing": "Test valid and malformed CSV rows, missing files, empty files, invalid amounts, Unicode categories, one-pass input, import side effects and deterministic totals.",
        "failure": "Move file opening to module import time and observe tests fail or resources remain open; move it into a function using with, then rerun the full suite.",
        "assessment_evidence": "A runnable multi-module import pipeline, passing tests for normal/invalid/empty/missing-file cases, a dependency sketch and an explain-back of iteration and resource lifetime.",
        "integration_checkpoint": "Run the lesson and LAB-031 tests from the repository root; show that importing modules has no output or file-system side effects and that the pipeline produces the same totals on repeated runs.",
        "project_application": "Integrates the reusable transaction and reporting foundation for P-001 Personal Finance Manager before the next lessons add decorators, typed records and interfaces.",
        "recall": ["Why should importing a module not start the application?", "What does a context manager guarantee when an exception occurs?", "Why should a one-pass iterator not be consumed twice?"],
        "transfer_from": "Prior build: DAY-026, DAY-027, DAY-028, DAY-029 and DAY-030",
        "transfer_to": "DAY-032",
        "transfer_concept": "closure",
        "transfer_reason": "DAY-032 builds on the functions and module boundaries integrated here by applying reusable higher-order behaviour through decorators.",
        "prerequisites": ["DAY-026", "DAY-027", "DAY-028", "DAY-029", "DAY-030"],
        "concepts_independent": ["module boundary", "exception propagation", "context manager", "generator", "integration test"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-031/README.md",
    },

    "DAY-032": {
        "learning_objective": "Use higher-order functions, closures and decorators to add reusable behaviour without changing a function's core job.",
        "outcomes": [
            "Explain that functions are values that can be passed to and returned from other functions",
            "Write a closure that remembers configuration without relying on global mutable state",
            "Write a decorator that accepts arbitrary positional and keyword arguments and returns the wrapped result",
            "Use functools.wraps to preserve the wrapped function's public metadata",
            "Test decorated functions for return values, exceptions and call behaviour",
        ],
        "guided": "Build a configurable audit decorator for the transaction pipeline that records a call label and successful result while preserving the original function metadata and propagating errors.",
        "build": "LAB-032: implement and test a configurable decorator and a closure-based category threshold checker.",
        "independent": "Create a retry-free validation decorator that counts calls, preserves metadata, supports keyword arguments and never hides exceptions; apply it to a new transaction validation function.",
        "testing": "Test positional and keyword arguments, return values, metadata, multiple decorator applications, closure independence, raised exceptions and side-effect boundaries.",
        "failure": "Remove functools.wraps and inspect the decorated function's name and docstring; then restore it and prove that exceptions still propagate unchanged.",
        "assessment_evidence": "A working decorator, a configured closure, tests for metadata and exception behaviour, and an explanation of when a decorator improves reuse versus obscures control flow.",
        "integration_checkpoint": "Apply the audit decorator to one pipeline function; existing callers receive the same return value and errors, and inspect.signature or __name__ exposes the wrapped function metadata.",
        "project_application": "Adds reusable audit and validation behaviour to P-001 transaction processing without mixing cross-cutting concerns into the core parsing and reporting functions.",
        "recall": ["What makes a function higher-order?", "Where does a closure keep its remembered value?", "Why should a decorator use functools.wraps?"],
        "transfer_from": "DAY-031",
        "transfer_to": "DAY-033",
        "transfer_concept": "function metadata and callable contracts",
        "transfer_reason": "DAY-033 introduces dataclasses and typing to make the records and callable contracts used by these reusable wrappers more explicit.",
        "prerequisites": ["DAY-031"],
        "concepts_independent": ["higher-order function", "closure", "decorator", "wrapper", "functools.wraps"],
        "lesson_path": "book/stage-a-foundations/m03-python-engineering/day-032/README.md",
    },
})


def build_model() -> dict[str, Any]:
    modules: list[dict[str, Any]] = []
    day_counter = 0
    for index, module in enumerate(MODULES, start=1):
        start = day_counter + 1
        days = module["days"]
        lesson_types = MODULE_LESSON_TYPES[module["id"]]
        if len(lesson_types) != len(days):
            raise ValueError(
                f"{module['id']}: {len(lesson_types)} lesson types for {len(days)} days"
            )
        built_days: list[dict[str, Any]] = []
        for local_index, day in enumerate(days):
            day_counter += 1
            day_id = f"DAY-{day_counter:03d}"
            spec = MODULE_DISCIPLINE_DAYS.get(module["id"], {}).get(local_index, "")
            taught, mentioned_only, assessed = _parse_disc_spec(spec)
            mentioned = list(taught)
            for disc in mentioned_only:
                if disc not in mentioned:
                    mentioned.append(disc)
            authored = DAY_CONTENT.get(day_id, {})
            built_days.append({
                "day_id": day_id,
                "global_index": day_counter,
                "title": day["title"],
                "concepts": day["concepts"],
                "objective": authored.get("learning_objective") or day["objective"] or "",
                "authoring_status": "AUTHORED" if authored else "PLANNED",
                "lesson_path": authored.get("lesson_path", ""),
                "authored": authored,
                "outcomes": list(authored.get("outcomes", [])),
                "guided_build": authored.get("guided", ""),
                "build": authored.get("build", ""),
                "independent": authored.get("independent", ""),
                "testing": authored.get("testing", ""),
                "failure": authored.get("failure", ""),
                "assessment_evidence": authored.get("assessment_evidence", ""),
                "integration_checkpoint": authored.get("integration_checkpoint", ""),
                "project_application_text": authored.get("project_application", ""),
                "recall": list(authored.get("recall", [])),
                "concepts_independent": list(authored.get("concepts_independent", [])),
                "lab_id": f"LAB-{day_counter:03d}",
                "assessment_id": f"A-{index:03d}",
                "lesson_type": lesson_types[local_index],
                "module_id": module["id"],
                "module_name": module["name"],
                "stage": module["stage"],
                "stage_name": STAGES[module["stage"]],
                "module_number": index,
                "local_index": local_index,
                "module_day_count": len(days),
                "disciplines_taught": taught,
                "disciplines_mentioned": mentioned,
                "disciplines_assessed": assessed,
                "disciplines_introduced": [],
                "disciplines_practised": [],
                "concepts_revisited": [],
                "concepts_practised": [],
                "projects": [],
                "milestones": [],
                "milestone_kinds": [],
                "new_topic_ids": [],
                "topic_roles": {},
                "prerequisites": [],
                "transfer_from": "",
                "transfer_to": "",
                "transfer_to_day": "",
                "transfer_to_label": "",
                "transfer_concept": "",
                "transfer_reason": "",
                "primary_milestone_id": "",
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
    day_by_id = {d["day_id"]: d for d in all_days}
    local_to_day = {(d["module_id"], d["local_index"]): d for d in all_days}

    # Discipline introduction is the first day that genuinely teaches it.
    introduced_so_far: set[str] = set()
    for day in all_days:
        introduced = [d for d in day["disciplines_taught"] if d not in introduced_so_far]
        for disc in introduced:
            introduced_so_far.add(disc)
        day["disciplines_introduced"] = introduced
        day["disciplines_practised"] = [
            d for d in day["disciplines_taught"] if d not in introduced
        ]

    # First day each concept appears; drives genuine prerequisite links.
    concept_first: dict[str, int] = {}
    for day in all_days:
        for concept in day["concepts"]:
            concept_first.setdefault(concept, day["global_index"])
    for day in all_days:
        day["concepts_revisited"] = [
            c for c in day["concepts"]
            if concept_first[c] < day["global_index"]
        ]
        day["concepts_practised"] = list(day["concepts_revisited"])

    # Attach project milestones only where they genuinely build.
    milestone_by_id = {m["id"]: m for m in PROJECT_MILESTONES}
    milestones_by_module: dict[str, list[dict[str, Any]]] = {}
    for milestone in PROJECT_MILESTONES:
        milestones_by_module.setdefault(milestone["module"], []).append(milestone)
    for day in all_days:
        for milestone in milestones_by_module.get(day["module_id"], []):
            if milestone["start"] <= day["local_index"] <= milestone["end"]:
                day["milestones"].append(milestone["id"])
                if milestone["project"] not in day["projects"]:
                    day["projects"].append(milestone["project"])
        day["milestone_kinds"] = sorted(
            {milestone_by_id[m].get("kind", "phase") for m in day["milestones"]}
        )

    for day in all_days:
        candidates = [milestone_by_id[m] for m in day["milestones"]]
        hard = [m for m in candidates if m.get("kind") != "preparation"]
        chosen = hard or candidates
        if chosen:
            milestone = min(chosen, key=lambda m: (m["end"] - m["start"], m["id"]))
            day["primary_milestone_id"] = milestone["id"]
            day["primary_milestone_name"] = milestone["name"]
            day["primary_milestone_project"] = milestone["project"]
            day["primary_milestone_deliverable"] = milestone["deliverable"]
            day["primary_milestone_kind"] = milestone.get("kind", "phase")
        else:
            day["primary_milestone_id"] = ""
            day["primary_milestone_kind"] = ""

    # New-topic anchors are explicit (module, local_index) pairs. Reinforcement
    # is many-to-many: a day may reinforce several topics and a topic may be
    # reinforced on many days, always after its introduction.
    topic_roles: dict[str, dict[str, list[str]]] = {}
    for topic in NEW_TOPICS:
        for role in ("mention", "intro", "guided", "independent"):
            anchor = topic[role]
            day = local_to_day.get(anchor)
            if day is None:
                raise ValueError(f"{topic['id']} {role} anchor {anchor} has no day")
            topic_roles.setdefault(day["day_id"], {}).setdefault(topic["id"], []).append(role)
        intro_day = local_to_day.get(topic["intro"])
        if intro_day is None:
            raise ValueError(f"{topic['id']} introduction anchor {topic['intro']} has no day")
        for anchor in topic["reinforce"]:
            day = local_to_day.get(anchor)
            if day is None:
                raise ValueError(f"{topic['id']} reinforcement anchor {anchor} has no day")
            if day["global_index"] <= intro_day["global_index"]:
                raise ValueError(
                    f"{topic['id']} reinforcement {anchor} is not after introduction {topic['intro']}"
                )
            roles = topic_roles.setdefault(day["day_id"], {}).setdefault(topic["id"], [])
            if "reinforced" not in roles:
                roles.append("reinforced")
    for day in all_days:
        day["topic_roles"] = topic_roles.get(day["day_id"], {})
        day["new_topic_ids"] = sorted(day["topic_roles"])

    # Prerequisites: authored explicit lists when present; otherwise the
    # introducer day of every revisited concept plus (at module entry) the last
    # day of each prerequisite module. Never a blind previous-day link, never an
    # automatic assessment link.
    for day in all_days:
        authored = day["authored"]
        prereq: set[str] = set()
        if authored and "prerequisites" in authored:
            for prereq_id in authored["prerequisites"]:
                if prereq_id not in day_by_id:
                    raise ValueError(f"{day['day_id']} prerequisite {prereq_id} does not exist")
                if day_by_id[prereq_id]["global_index"] >= day["global_index"]:
                    raise ValueError(f"{day['day_id']} prerequisite {prereq_id} is not earlier")
                prereq.add(prereq_id)
        else:
            if day["local_index"] == 0:
                for module_id in MODULE_PREREQS.get(day["module_id"], []):
                    prereq_module = _module(modules, module_id)
                    prereq.add(prereq_module["days_built"][-1]["day_id"])
            for concept in day["concepts"]:
                first = concept_first.get(concept)
                if first is not None and first < day["global_index"]:
                    prereq.add(f"DAY-{first:03d}")
        day["prerequisites"] = sorted(prereq)

    dependents: dict[str, list[str]] = {}
    for day in all_days:
        for prereq_id in day["prerequisites"]:
            dependents.setdefault(prereq_id, []).append(day["day_id"])

    module_dependents: dict[str, list[str]] = {}
    for module_id, prereqs in MODULE_PREREQS.items():
        for prereq in prereqs:
            module_dependents.setdefault(prereq, []).append(module_id)

    for day in all_days:
        authored = day["authored"]
        if authored and authored.get("transfer_from"):
            day["transfer_from"] = authored["transfer_from"]
        elif day["prerequisites"]:
            day["transfer_from"] = "Prior build: " + ", ".join(day["prerequisites"])
        elif day["global_index"] == 1:
            day["transfer_from"] = (
                "Entry point: no earlier build; establishes the baseline the rest of the curriculum carries forward."
            )
        else:
            day["transfer_from"] = ""

        if authored and authored.get("transfer_to"):
            target = authored["transfer_to"]
            day["transfer_concept"] = authored.get("transfer_concept", "")
            day["transfer_reason"] = authored.get("transfer_reason", "")
            if day["transfer_concept"] and day["transfer_concept"] not in day["concepts"]:
                raise ValueError(
                    f"{day['day_id']} transfer concept {day['transfer_concept']!r} is not one of its concepts"
                )
            if target.startswith("DAY-"):
                if target not in day_by_id:
                    raise ValueError(f"{day['day_id']} transfer target {target} does not exist")
                if day_by_id[target]["global_index"] <= day["global_index"]:
                    raise ValueError(f"{day['day_id']} transfer target {target} is not later")
                day["transfer_to_day"] = target
                day["transfer_to"] = f"{target} - {day_by_id[target]['title']}"
            elif target in milestone_by_id:
                day["transfer_to"] = f"{target} - {milestone_by_id[target]['deliverable']}"
            else:
                raise ValueError(f"{day['day_id']} transfer target {target} is not a day or milestone")
            day["transfer_to_label"] = day["transfer_to"]
        else:
            target_day = ""
            if dependents.get(day["day_id"]):
                target_day = min(
                    dependents[day["day_id"]],
                    key=lambda d: day_by_id[d]["global_index"],
                )
            elif (
                day["local_index"] == day["module_day_count"] - 1
                and module_dependents.get(day["module_id"])
            ):
                next_module = sorted(module_dependents[day["module_id"]])[0]
                target_day = _module(modules, next_module)["days_built"][0]["day_id"]
            if target_day:
                target = day_by_id[target_day]
                day["transfer_to_day"] = target_day
                day["transfer_to"] = f"{target_day} - {target['title']}"
                concept = day["concepts"][0] if day["concepts"] else ""
                day["transfer_concept"] = concept
                day["transfer_reason"] = (
                    f"Concept {concept!r} is reused when {target['title']} is built."
                )
            elif day["primary_milestone_id"]:
                milestone = milestone_by_id[day["primary_milestone_id"]]
                day["transfer_to"] = f"{milestone['id']} - {milestone['deliverable']}"
                concept = day["concepts"][0] if day["concepts"] else ""
                day["transfer_concept"] = concept
                day["transfer_reason"] = (
                    f"Day evidence feeds {milestone['id']} ({milestone['name']})."
                )
            else:
                day["transfer_to"] = ""
                day["transfer_concept"] = ""
                day["transfer_reason"] = ""
            day["transfer_to_label"] = day["transfer_to"]

    # Module-level summaries are unions of what the module's days actually do.
    for module in modules:
        disciplines: list[str] = []
        projects: list[str] = []
        for day in module["days_built"]:
            for disc in day["disciplines_taught"]:
                if disc not in disciplines:
                    disciplines.append(disc)
            for project in day["projects"]:
                if project not in projects:
                    projects.append(project)
        module["disciplines"] = disciplines
        module["projects"] = projects

    authored_count = sum(1 for d in all_days if d["authoring_status"] == "AUTHORED")
    requirement_evidence = _resolve_requirement_evidence(all_days, modules)
    requirements_resolved = _resolve_requirements(all_days, requirement_evidence)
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
        "milestones": PROJECT_MILESTONES,
        "milestone_count": len(PROJECT_MILESTONES),
        "content_conservation": ORIGINAL_BLOCKS,
        "duration_justification": DURATION_JUSTIFICATION,
        "requirements": REQUIREMENTS,
        "defects": DEFECTS,
        "concept_first": concept_first,
        "authored_day_count": authored_count,
        "planned_day_count": total_days - authored_count,
        "requirement_evidence": requirement_evidence,
        "requirements_resolved": requirements_resolved,
        "conservation_resolved": _resolve_conservation(all_days),
        "duration_additions": _resolve_duration_additions(all_days, requirement_evidence),
        "source_audit": _resolve_source_audit(all_days, modules, requirement_evidence),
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


def _requirement_evidence_days(
    req: dict[str, Any], all_days: list[dict[str, Any]],
    local_to_day: dict[tuple[str, int], dict[str, Any]],
) -> list[dict[str, Any]]:
    """Select explicit evidence days for a requirement.

    Cross-cutting requirements use hand-authored anchors. Other requirements
    select days where an explicitly declared discipline is taught or where an
    explicitly referenced project milestone is built. Module membership alone
    is never used as evidence.
    """
    anchors = PROCESS_EVIDENCE_ANCHORS.get(req["id"])
    if anchors:
        return [local_to_day[(module, index)] for module, index in anchors if (module, index) in local_to_day]
    taught: list[dict[str, Any]] = []
    # One explicit first-teaching day per declared discipline and one day per
    # declared project, so every declared item has its own day-level row.
    for disc in req["disciplines"]:
        candidates = [d for d in all_days if disc in d["disciplines_taught"]]
        if candidates and candidates[0] not in taught:
            taught.append(candidates[0])
    for project in req["projects"]:
        candidates = [d for d in all_days if project in d["projects"]]
        if candidates and candidates[0] not in taught:
            taught.append(candidates[0])
    if not taught:
        return []
    authored = [d for d in taught if d["authoring_status"] == "AUTHORED"]
    assessed = [
        d for d in taught
        if d["lesson_type"] == "assessment" and d["assessment_evidence"]
    ]
    chosen: list[dict[str, Any]] = []
    for day in [*taught, *authored[:1], *assessed[:1]]:
        if day not in chosen:
            chosen.append(day)
    return chosen


def _resolve_requirement_evidence(
    all_days: list[dict[str, Any]], modules: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    local_to_day = {(d["module_id"], d["local_index"]): d for d in all_days}
    rows: list[dict[str, Any]] = []
    for req in REQUIREMENTS:
        if req["id"] == "RD-01":
            continue
        for day in _requirement_evidence_days(req, all_days, local_to_day):
            authored = day["authoring_status"] == "AUTHORED"
            is_assessment = (
                authored
                and day["lesson_type"] == "assessment"
                and bool(day["assessment_evidence"])
            )
            if is_assessment:
                evidence_status = "ASSESSED"
            elif authored:
                evidence_status = "AUTHORED"
            else:
                evidence_status = "PLANNED"
            outcome = (
                (day["outcomes"][0] or day["objective"]) if authored else ""
            )
            practical = day["build"] if authored and day["build"] else ""
            criterion = day["assessment_evidence"] if is_assessment else ""
            rows.append({
                "requirement_id": req["id"],
                "source_document": req["source"],
                "source_section": req["section"],
                "requirement_description": req["text"],
                "day_id": day["day_id"],
                "learning_outcome": outcome,
                "practical_activity": practical,
                "assessment_id": day["assessment_id"] if is_assessment else "",
                "assessment_criterion": criterion,
                "project_milestone": day["primary_milestone_id"] or "",
                "evidence_description": (
                    f"{day['day_id']} ({day['module_id']}) teaches {', '.join(day['concepts'])} "
                    f"through {day['lab_id']}; authoring={day['authoring_status'].lower()}."
                ),
                "authoring_status": day["authoring_status"],
                "evidence_status": evidence_status,
                "review_status": "NOT_REVIEWED",
                "verification_status": "UNVERIFIED",
                "reviewer": "",
                "verification_evidence": "",
            })
    return rows


def _resolve_requirements(
    all_days: list[dict[str, Any]], evidence: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    by_req: dict[str, list[dict[str, Any]]] = {}
    for row in evidence:
        by_req.setdefault(row["requirement_id"], []).append(row)
    day_by_id = {d["day_id"]: d for d in all_days}
    resolved: list[dict[str, Any]] = []
    for req in REQUIREMENTS:
        if req["id"] == "RD-01":
            resolved.append({
                **req,
                "day_ids": [], "lab_ids": [], "assessment_ids": [], "milestone_ids": [],
                "resolution": "NAVIGATION_ONLY", "review_status": "NAVIGATION",
                "verified_by": "",
            })
            continue
        rows = by_req.get(req["id"], [])
        day_ids = _unique([r["day_id"] for r in rows])
        assessed = [r for r in rows if r["evidence_status"] == "ASSESSED"]
        if not rows:
            resolution = "NOT_MAPPED"
        elif any(r["evidence_status"] == "PLANNED" for r in rows):
            resolution = "PLANNED"
        elif any(r["evidence_status"] == "ASSESSED" for r in rows):
            resolution = "ASSESSED"
        else:
            resolution = "AUTHORED"
        if resolution in {"MAPPED", "PLANNED", "AUTHORED", "ASSESSED"} and rows:
            # A requirement is VERIFIED only when every evidence row is both
            # reviewed and verified against its criterion.
            if all(
                r["review_status"] in {"REVIEWED", "APPROVED"}
                and r["verification_status"] == "VERIFIED"
                and r["verification_evidence"]
                for r in rows
            ):
                resolution = "VERIFIED"
        resolved.append({
            **req,
            "day_ids": day_ids,
            "lab_ids": _unique([r["practical_activity"].split(":", 1)[0] for r in rows]),
            "assessment_ids": sorted({r["assessment_id"] for r in assessed}),
            "milestone_ids": sorted({r["project_milestone"] for r in rows if r["project_milestone"]}),
            "project_ids": _unique([p for d in day_ids for p in day_by_id[d]["projects"]]) or req["projects"],
            "resolution": resolution,
            "review_status": "NOT_REVIEWED",
            "verified_by": "",
        })
    return resolved


PRESERVATION_DECISION_MAP = {
    "PRESERVED": "PRESERVED",
    "EXPANDED": "EXPANDED",
    "SPLIT": "SPLIT",
    "COMBINED": "MERGED",
    "REORDERED": "REORDERED",
    "REPLACED": "REPLACED_WITH_JUSTIFICATION",
    "NOT_YET_MAPPED": "NOT_YET_MAPPED",
    "DEFECT": "NOT_YET_MAPPED",
}

MAPPING_RELATIONSHIP_MAP = {
    "PRESERVED": "same-objective",
    "EXPANDED": "expanded-in-place",
    "SPLIT": "split-across-days",
    "MERGED": "merged-with-sibling-outcome",
    "REORDERED": "same-objective-reordered",
    "REPLACED_WITH_JUSTIFICATION": "replaced-with-justification",
    "NOT_YET_MAPPED": "unmapped",
}


def _resolve_conservation(all_days: list[dict[str, Any]]) -> list[dict[str, Any]]:
    day_by_id = {d["day_id"]: d for d in all_days}
    rows: list[dict[str, Any]] = []
    for old in BASELINE_OUTCOMES:
        new_ids = [x for x in old.get("new_days", []) if x in day_by_id]
        raw_status = old.get("status", "NOT_YET_MAPPED")
        decision = PRESERVATION_DECISION_MAP.get(raw_status, "NOT_YET_MAPPED")
        if decision != "NOT_YET_MAPPED" and not new_ids:
            decision = "NOT_YET_MAPPED"
        target_days = [day_by_id[x] for x in new_ids]
        targets_authored = bool(target_days) and all(
            d["authoring_status"] == "AUTHORED" for d in target_days
        )
        if not new_ids:
            evidence_status = "UNMAPPED"
        elif targets_authored:
            evidence_status = "AUTHORED"
        else:
            evidence_status = "PLANNED"
        authored_targets = [d for d in target_days if d["authoring_status"] == "AUTHORED"]
        new_outcomes = "; ".join(
            " | ".join(d["outcomes"]) for d in authored_targets
        ) or (
            " | ".join(
                f"PLANNED - outcome not yet authored ({d['day_id']})" for d in target_days
            ) or "UNMAPPED"
        )
        new_practical = "; ".join(
            d["build"] if d["authoring_status"] == "AUTHORED" and d["build"]
            else f"{d['lab_id']}: PLANNED practical activity ({d['day_id']})"
            for d in target_days
        ) or "UNMAPPED"
        new_assessment = "; ".join(
            (d["assessment_evidence"] or f"{d['assessment_id']} (evidence pending)")
            for d in target_days
        ) or "UNMAPPED"
        explanation = (
            f"{old.get('rationale', '').strip()} "
            f"Decision {decision} targets {', '.join(new_ids) or 'no day'} "
            f"with target authoring evidence state {evidence_status.lower()}."
        ).strip()
        rows.append({
            "old_outcome_id": old["outcome_id"],
            "old_day": old.get("old_day", ""),
            "old_module_id": old.get("old_module", ""),
            "old_module_name": old.get("old_module_name", ""),
            "old_title": old.get("old_title", ""),
            "old_objective": old.get("old_objective", ""),
            "old_practical": old.get("old_practical", ""),
            "old_independent": old.get("old_independent", ""),
            "old_testing": old.get("old_testing", ""),
            "new_day_ids": ";".join(new_ids),
            "mapping_status": decision,
            "preservation_decision": decision,
            "mapping_relationship": MAPPING_RELATIONSHIP_MAP[decision],
            "rationale": old.get("rationale", ""),
            "explanation": explanation,
            "concept_overlap": ";".join(old.get("concepts", [])),
            "new_learning_outcomes": new_outcomes,
            "new_practical_activities": new_practical,
            "new_assessment_evidence": new_assessment,
            "assessment_id": old.get("assessment_id", ""),
            "project_milestone": old.get("project_milestone", "") or "-",
            "instructional_evidence": evidence_status,
            "review_status": "NOT_REVIEWED",
            "verification_status": "UNVERIFIED",
        })
    return rows


def _resolve_duration_additions(
    all_days: list[dict[str, Any]], evidence: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for day in all_days:
        if day["global_index"] <= 330:
            continue
        if day["disciplines_introduced"]:
            category = "new mandatory discipline introduction"
            requirement_id = "MC-02"
        elif day["new_topic_ids"]:
            category = "mandatory AI topic practice or assessment"
            requirement_id = "MC-03"
        elif day["lesson_type"] == "assessment":
            category = "module gate / competency assessment"
            requirement_id = "MC-06"
        elif day["primary_milestone_id"]:
            category = "project milestone build"
            requirement_id = "MC-04"
        else:
            category = "sequenced practice required by a later prerequisite"
            requirement_id = "CD-12"
        if requirement_id not in {
            "MC-02", "MC-03", "MC-04", "MC-06", "CD-12", "AS-01", "AS-03",
        }:
            requirement_id = "MC-01"
        competency = f"{day['title']}: {', '.join(day['concepts'])}"
        prereq_text = ", ".join(day["prerequisites"]) or "none (module entry)"
        if day["new_topic_ids"]:
            why_dedicated = (
                f"{day['day_id']} is the explicit anchor where mandatory AI topic "
                f"{', '.join(day['new_topic_ids'])} receives its {day['lesson_type']} treatment; "
                f"the topic has no earlier dedicated day."
            )
            why_not_existing = (
                f"No earlier day teaches {', '.join(day['new_topic_ids'])}; its prerequisites "
                f"({prereq_text}) are only complete at this point in the sequence."
            )
        elif day["disciplines_introduced"]:
            why_dedicated = (
                f"{day['day_id']} is the first day that introduces mandatory discipline "
                f"{', '.join(day['disciplines_introduced'])} with a full guided and independent build."
            )
            why_not_existing = (
                f"Earlier modules do not teach {', '.join(day['disciplines_introduced'])}; "
                f"only {prereq_text} is available before this day."
            )
        elif day["lesson_type"] == "assessment":
            why_dedicated = (
                f"{day['day_id']} is an added gate protecting {day['module_id']} after its "
                f"scope grew with {', '.join(day['concepts'])}."
            )
            why_not_existing = (
                f"An additional gate day is required because the existing {day['module_id']} "
                f"days end with new practice content that needs independent verification."
            )
        elif day["primary_milestone_id"]:
            why_dedicated = (
                f"{day['day_id']} builds milestone {day['primary_milestone_id']} "
                f"({day['primary_milestone_name']}), which has no base-plan day."
            )
            why_not_existing = (
                f"The milestone deliverable {day['primary_milestone_deliverable']} cannot be "
                f"produced by earlier days; it depends on {prereq_text}."
            )
        else:
            why_dedicated = (
                f"{day['day_id']} supplies prerequisite practice for {day['title']} that the "
                f"base 330-day plan did not contain."
            )
            why_not_existing = (
                f"The next dependent day needs {', '.join(day['concepts'])} after {prereq_text}; "
                f"no existing day carries that practice."
            )
        rows.append({
            "day_id": day["day_id"],
            "module_id": day["module_id"],
            "lesson_type": day["lesson_type"],
            "category": category,
            "requirement_id": requirement_id,
            "competency": competency,
            "why_dedicated": why_dedicated,
            "why_not_existing": why_not_existing,
            "prerequisite_knowledge": prereq_text,
            "practical_deliverable": (
                day["build"] if day["authoring_status"] == "AUTHORED" and day["build"]
                else f"{day['lab_id']} (planned deliverable for {day['title']})"
            ),
            "independent_practice": (
                day["independent"] if day["authoring_status"] == "AUTHORED" and day["independent"]
                else f"Planned independent practice applying {', '.join(day['concepts'])}."
            ),
            "assessment_method": (
                f"Module gate {day['assessment_id']} rubric plus the day's testing activity."
                if day["lesson_type"] == "assessment"
                else f"Formative check via {day['lab_id']} and module gate {day['assessment_id']}."
            ),
            "project_integration": day["primary_milestone_id"] or "No direct milestone; supports the module prerequisite chain.",
            "evidence": "; ".join(filter(None, [
                f"{day['lab_id']} planned practical",
                f"{day['assessment_id']} formative or module gate",
                f"milestone {day['primary_milestone_id']}" if day["primary_milestone_id"] else "",
                ", ".join(day["new_topic_ids"] + day["disciplines_introduced"]),
            ])),
            "reason": why_dedicated,
            "review_status": "NOT_REVIEWED",
        })
    return rows


def _resolve_source_audit(
    all_days: list[dict[str, Any]], modules: list[dict[str, Any]],
    evidence: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    sources = [
        ("MASTER-CURRICULUM.md", "scope, sequence, day allocation and stage boundaries"),
        ("PROJECT-MAP.md", "project identity, purpose, milestones and skill mapping"),
        ("CONCEPT-DEPENDENCY-MAP.md", "prerequisite ordering between concepts and modules"),
        ("TECH-STACK-STRATEGY.md", "technology choices and sequencing"),
        ("ASSESSMENT-STRATEGY.md", "evidence, gates and pass criteria"),
        ("LEARNING-METHODOLOGY.md", "teaching cycle and transfer requirement"),
        ("CONTRIBUTING.md", "code, documentation, safety and review rules"),
        ("README.md", "overview and navigation only; not a competing authority"),
    ]
    requirement_by_source: dict[str, list[str]] = {}
    for req in REQUIREMENTS:
        requirement_by_source.setdefault(req["source"], []).append(req["id"])
    day_by_id = {d["day_id"]: d for d in all_days}
    rows = []
    for path, scope in sources:
        req_ids = requirement_by_source.get(path, [])
        meta = SOURCE_AUDIT_META[path]
        ev_rows = [r for r in evidence if r["requirement_id"] in req_ids]
        mapped_days = _unique([r["day_id"] for r in ev_rows])
        mapped_milestones = sorted({r["project_milestone"] for r in ev_rows if r["project_milestone"]})
        req_projects = _unique([
            p for req in REQUIREMENTS if req["source"] == path for p in req["projects"]
        ])
        ev_projects = _unique([
            p for day_id in mapped_days for p in day_by_id[day_id]["projects"]
        ])
        mapped_projects = _unique(req_projects + ev_projects)
        if meta["open_conflicts"]:
            status = "CONFLICTS_UNRESOLVED"
        elif req_ids:
            status = "REQUIREMENTS_MAPPED"
        else:
            status = "INSPECTED"
        rows.append({
            "source_id": meta["source_id"],
            "source": path,
            "scope": scope,
            "sections": meta["sections"],
            "revision": SOURCE_REVISION,
            "requirement_ids": ";".join(req_ids) or "-",
            "mapped_days": ";".join(mapped_days),
            "mapped_projects": ";".join(mapped_projects) or "-",
            "mapped_milestones": ";".join(mapped_milestones) or "-",
            "conflicts": ";".join(meta["open_conflicts"]) or "-",
            "conflict_decision_ids": ";".join(meta["conflict_decisions"]) or "-",
            "review_status": status,
            "reviewer": "",
            "review_date": "",
            "outstanding_work": meta["outstanding_work"],
        })
    for source_id, path in AGENT_SPEC_SOURCES:
        rows.append({
            "source_id": source_id,
            "source": path,
            "scope": "operational authoring specification",
            "sections": "entire document",
            "revision": SOURCE_REVISION,
            "requirement_ids": "-",
            "mapped_days": "",
            "mapped_projects": "-",
            "mapped_milestones": "-",
            "conflicts": "-",
            "conflict_decision_ids": "C-002" if path.endswith("OUTPUT-MANIFEST.md") else "-",
            "review_status": "INSPECTED",
            "reviewer": "",
            "review_date": "",
            "outstanding_work": "Governs authoring quality; not a curriculum scope source.",
        })
    return rows


def model_day(days: list[dict[str, Any]], global_index: int) -> dict[str, Any]:
    return days[global_index - 1]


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


def _authored_build_context(day: dict[str, Any]) -> str:
    if day.get("primary_milestone_id"):
        return (
            f"{day['primary_milestone_project']} - {day['stage_name']} stage; "
            f"module {day['module_id']}; milestone {day['primary_milestone_id']}"
        )
    if day["projects"]:
        return f"{day['projects'][0]} - {day['stage_name']} stage; module {day['module_id']}"
    return f"Module {day['module_id']} ({day['stage_name']}) - no project milestone assigned."


def _build_context(day: dict[str, Any]) -> str:
    return _authored_build_context(day)


def _project_application(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED" and day.get("project_application_text"):
        return day["project_application_text"]
    if day.get("primary_milestone_id"):
        return (
            f"{day['primary_milestone_id']} ({day['primary_milestone_project']}) - "
            f"{day['primary_milestone_name']}: day evidence contributes to "
            f"{day['primary_milestone_deliverable']}."
        )
    return f"PLANNED - project application not yet authored ({day['day_id']})."


def _recall(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return " | ".join(day["recall"])
    return f"PLANNED - recall prompts not yet authored ({day['day_id']})."


def _outcomes(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return " | ".join(day["outcomes"])
    return f"PLANNED - learning outcomes not yet authored ({day['day_id']})."


def _practical(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return day["build"]
    return f"PLANNED - guided build not yet authored ({day['lab_id']})."


def _independent(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return day["independent"]
    return f"PLANNED - independent challenge not yet authored ({day['day_id']})."


def _testing(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return day["testing"]
    return f"PLANNED - testing activity not yet authored ({day['day_id']})."


def _integration_checkpoint(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return day["integration_checkpoint"]
    return f"PLANNED - integration checkpoint not yet authored ({day['day_id']})."


def _failure_experiment(day: dict[str, Any]) -> str:
    if day["authoring_status"] == "AUTHORED":
        return day["failure"]
    return f"PLANNED - failure experiment not yet authored ({day['day_id']})."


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
            "project_milestones": model["milestone_count"],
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
        "project_milestones": [
            {
                **milestone,
                "start_day": _module_day(model["modules"], milestone["module"], milestone["start"]),
                "end_day": _module_day(model["modules"], milestone["module"], milestone["end"]),
            }
            for milestone in model["milestones"]
        ],
        "mandatory_ai_topics": [
            {
                "id": t["id"],
                "name": t["name"],
                "primary_module": t["module"],
                "primary_project": t["project"],
                "primary_milestone": t["milestone"],
                "intro_day": _module_day(model["modules"], t["intro"][0], t["intro"][1]),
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
        "day_id", "stage", "module_id", "module_name", "title", "authoring_status",
        "learning_objective", "learning_outcomes", "prerequisite_day_ids",
        "mandatory_discipline_ids", "disciplines_introduced", "disciplines_practised",
        "disciplines_assessed", "disciplines_mentioned", "new_topic_ids", "topic_roles",
        "concepts_introduced", "concepts_revisited", "concepts_practised",
        "concepts_independent", "guided_build", "practical_activity",
        "independent_challenge", "testing_activity", "failure_experiment",
        "assessment_id", "assessment_evidence", "project_ids", "project_milestone",
        "milestone_kinds", "build_context", "project_application", "transfer_from",
        "transfer_concept", "transfer_reason", "transfer_to", "recall_prompts",
        "integration_checkpoint", "study_hours", "lesson_type",
        "review_status", "reviewer", "review_date", "lesson_path",
    ]
    rows = []
    for day in model["days"]:
        rows.append({
            "day_id": day["day_id"],
            "stage": day["stage"],
            "module_id": day["module_id"],
            "module_name": day["module_name"],
            "title": day["title"],
            "authoring_status": day["authoring_status"],
            "learning_objective": day["objective"],
            "learning_outcomes": _outcomes(day),
            "prerequisite_day_ids": ";".join(day["prerequisites"]),
            "mandatory_discipline_ids": ";".join(day["disciplines_taught"]),
            "disciplines_introduced": ";".join(day["disciplines_introduced"]),
            "disciplines_practised": ";".join(day["disciplines_practised"]),
            "disciplines_assessed": ";".join(day["disciplines_assessed"]),
            "disciplines_mentioned": ";".join(day["disciplines_mentioned"]),
            "new_topic_ids": ";".join(day["new_topic_ids"]),
            "topic_roles": ";".join(
                f"{topic}:{'+'.join(roles)}" for topic, roles in sorted(day["topic_roles"].items())
            ),
            "concepts_introduced": ";".join(day["concepts"]),
            "concepts_revisited": ";".join(day["concepts_revisited"]),
            "concepts_practised": ";".join(day["concepts_practised"]),
            "concepts_independent": ";".join(day["concepts_independent"]),
            "guided_build": day["guided_build"],
            "practical_activity": _practical(day),
            "independent_challenge": _independent(day),
            "testing_activity": _testing(day),
            "failure_experiment": _failure_experiment(day),
            "assessment_id": day["assessment_id"],
            "assessment_evidence": day["assessment_evidence"],
            "project_ids": ";".join(day["projects"]),
            "project_milestone": ";".join(day["milestones"]) or "-",
            "milestone_kinds": ";".join(day["milestone_kinds"]) or "-",
            "build_context": _build_context(day),
            "project_application": _project_application(day),
            "transfer_from": day["transfer_from"],
            "transfer_concept": day["transfer_concept"],
            "transfer_reason": day["transfer_reason"],
            "transfer_to": day["transfer_to"],
            "recall_prompts": _recall(day),
            "integration_checkpoint": _integration_checkpoint(day),
            "study_hours": FOCUSED_HOURS_PER_DAY,
            "lesson_type": day["lesson_type"],
            "review_status": "NOT_REVIEWED",
            "reviewer": "",
            "review_date": "",
            "lesson_path": day.get("lesson_path", ""),
        })
    _write_csv(root / "reference" / "DAY-MAP.csv", columns, rows)


def prev_concepts(model: dict[str, Any], day: dict[str, Any]) -> list[str]:
    return list(day["concepts_revisited"])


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
    lines.append("`reference/project-traceability.csv`, `reference/requirement-traceability.csv`,")
    lines.append("`reference/content-conservation.csv` and `reference/duration-justification.csv`.")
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
    lines.append(f"| Project milestones | {model['milestone_count']} |")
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
    lines.append("| Seq | Project | Name | Prerequisites | Milestones | Stage |")
    lines.append("|---:|---|---|---|---|---|")
    milestone_counts: dict[str, int] = {}
    for ms in model["milestones"]:
        milestone_counts[ms["project"]] = milestone_counts.get(ms["project"], 0) + 1
    for p in sorted(model["projects"], key=lambda x: x["sequence"]):
        prereq = ", ".join(p["prerequisites"]) or "-"
        lines.append(f"| {p['sequence']} | {p['id']} | {p['name']} | {prereq} | {milestone_counts.get(p['id'], 0)} | {p['stage']} |")
    lines.append("")
    lines.append("## Mandatory AI engineering topics")
    lines.append("")
    lines.append("| ID | Topic | First taught | Primary project |")
    lines.append("|---|---|---|---|")
    for t in model["new_topics"]:
        first_day = _module_day(model["modules"], t["intro"][0], t["intro"][1])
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
            lines.append(f"#### {day['day_id']} - {day['title']}")
            lines.append("")
            lines.append(f"- **Stage:** {day['stage']} - {day['stage_name']}")
            lines.append(f"- **Module:** {m['id']} - {m['name']}")
            lines.append(f"- **Authoring status:** {day['authoring_status']}")
            lines.append(f"- **Main learning objective:** {day['objective']}")
            lines.append(f"- **Specific learning outcomes:** {_outcomes(day)}")
            lines.append(f"- **Prerequisites:** {', '.join(day['prerequisites']) or 'none'}")
            lines.append(f"- **Mandatory disciplines:** {', '.join(day['disciplines_taught']) or 'none'}")
            lines.append(f"- **Disciplines introduced:** {', '.join(day['disciplines_introduced']) or 'none'}")
            lines.append(f"- **Mandatory AI topics:** {', '.join(day['new_topic_ids']) or 'none'}")
            topic_role_text = "; ".join(
                "{} = {}".format(topic, ", ".join(roles))
                for topic, roles in sorted(day["topic_roles"].items())
            )
            lines.append(f"- **Topic roles:** {topic_role_text or 'none'}")
            lines.append(f"- **Concepts introduced:** {', '.join(day['concepts'])}")
            lines.append(f"- **Concepts revisited:** {', '.join(day['concepts_revisited']) or 'none'}")
            lines.append(f"- **Concepts applied independently:** {', '.join(day['concepts_independent']) or 'none'}")
            lines.append(f"- **Guided build:** {day['guided_build'] or _practical(day)}")
            lines.append(f"- **Practical implementation:** {_practical(day)}")
            lines.append(f"- **Independent challenge:** {_independent(day)}")
            lines.append(f"- **Testing/debugging:** {_testing(day)}")
            lines.append(f"- **Assessment evidence:** {day['assessment_evidence'] or day['assessment_id']}")
            lines.append(f"- **Related project(s):** {', '.join(day['projects']) or 'none'}")
            lines.append(f"- **Project milestone:** {', '.join(day['milestones']) or 'none'}")
            lines.append(f"- **Milestone kind:** {', '.join(day['milestone_kinds']) or 'none'}")
            lines.append(f"- **Focused study hours:** {FOCUSED_HOURS_PER_DAY}")
            lines.append(f"- **Lesson type:** {day['lesson_type']}")
            lines.append("")
            lines.append("**Transfer to the Next Build**")
            lines.append("")
            lines.append(f"- **Build context:** {_build_context(day)}")
            lines.append(f"- **Project application:** {_project_application(day)}")
            lines.append(f"- **Transfer from:** {day['transfer_from']}")
            lines.append(f"- **Transfer concept:** {day['transfer_concept'] or 'none'}")
            lines.append(f"- **Transfer reason:** {day['transfer_reason'] or 'none'}")
            lines.append(f"- **Transfer to:** {day['transfer_to']}")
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


def _unique(values: list[str]) -> list[str]:
    out: list[str] = []
    for value in values:
        if value and value not in out:
            out.append(value)
    return out


def write_topic_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["discipline_id", "discipline_name", "lesson_ids", "practical_ids",
               "assessment_ids", "project_ids", "first_mention", "first_introduction",
               "first_guided_practice", "first_independent_practice",
               "first_project_application", "first_assessment", "later_reinforcement", "notes"]
    rows = []
    for disc_id, disc_name in DISCIPLINES:
        taught_days = [d for d in model["days"] if disc_id in d["disciplines_taught"]]
        mentioned_days = [d for d in model["days"] if disc_id in d["disciplines_mentioned"]]
        if not taught_days:
            taught_days = mentioned_days
        if not taught_days:
            rows.append({
                "discipline_id": disc_id, "discipline_name": disc_name,
                "lesson_ids": "", "practical_ids": "", "assessment_ids": "",
                "project_ids": "", "first_mention": "", "first_introduction": "",
                "first_guided_practice": "", "first_independent_practice": "",
                "first_project_application": "", "first_assessment": "",
                "later_reinforcement": "", "notes": "No day teaches this discipline; defect.",
            })
            continue
        introduced_days = [d for d in taught_days if disc_id in d["disciplines_introduced"]]
        practised_days = [d for d in taught_days if disc_id in d["disciplines_practised"]]
        assessed_days = [d for d in model["days"] if disc_id in d["disciplines_assessed"]]
        intro_day = introduced_days[0] if introduced_days else taught_days[0]
        guided_day = practised_days[0] if practised_days else intro_day
        independent_day = practised_days[1] if len(practised_days) > 1 else guided_day
        mention_day = mentioned_days[0] if mentioned_days else intro_day
        assessment_source = assessed_days or taught_days
        assessment_ids = _unique([d["assessment_id"] for d in assessment_source])
        project_ids = _unique([p for d in taught_days for p in d["projects"]])
        milestone_day = next((d for d in taught_days if d["milestones"]), None)
        if milestone_day:
            first_project_application = milestone_day["milestones"][0]
        else:
            first_project_application = "-"
        first_module = intro_day["module_id"]
        later_modules = _unique([
            d["module_id"] for d in taught_days if d["module_id"] != first_module
        ])
        rows.append({
            "discipline_id": disc_id,
            "discipline_name": disc_name,
            "lesson_ids": ";".join(d["day_id"] for d in taught_days),
            "practical_ids": ";".join(d["lab_id"] for d in taught_days),
            "assessment_ids": ";".join(assessment_ids),
            "project_ids": ";".join(project_ids),
            "first_mention": mention_day["day_id"],
            "first_introduction": intro_day["day_id"],
            "first_guided_practice": guided_day["day_id"],
            "first_independent_practice": independent_day["day_id"],
            "first_project_application": first_project_application,
            "first_assessment": (assessed_days[0] if assessed_days else intro_day)["assessment_id"],
            "later_reinforcement": ";".join(later_modules) or "-",
            "notes": (
                f"Introduced {intro_day['day_id']} in {first_module}; taught on "
                f"{len(taught_days)} day(s); assessed on {len(assessed_days)} day(s)."
            ),
        })
    _write_csv(root / "reference" / "topic-traceability.csv", columns, rows)


def write_new_topic_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["topic_id", "topic_name", "module_id", "first_mention", "first_introduction",
               "first_guided_practice", "first_independent_practice",
               "first_project_application", "first_assessment", "reinforcement_days",
               "reinforcement_count", "reinforcement_modules", "many_to_many_days", "rationale"]
    rows = []
    modules = model["modules"]
    for t in model["new_topics"]:
        mention_day = _module_day(modules, t["mention"][0], t["mention"][1])
        intro_day = _module_day(modules, t["intro"][0], t["intro"][1])
        guided_day = _module_day(modules, t["guided"][0], t["guided"][1])
        independent_day = _module_day(modules, t["independent"][0], t["independent"][1])
        assessment_module = _module(modules, t["assessment"])
        reinforcement_days = [
            _module_day(modules, module_id, local_index)
            for module_id, local_index in t["reinforce"]
        ]
        reinforcement_modules = _unique([module_id for module_id, _ in t["reinforce"]])
        multi_topic_days = [
            day["day_id"] for day in model["days"]
            if len(day["topic_roles"]) > 1
        ]
        rows.append({
            "topic_id": t["id"],
            "topic_name": t["name"],
            "module_id": t["module"],
            "first_mention": mention_day,
            "first_introduction": intro_day,
            "first_guided_practice": guided_day,
            "first_independent_practice": independent_day,
            "first_project_application": t["milestone"],
            "first_assessment": assessment_module["assessment_id"],
            "reinforcement_days": ";".join(reinforcement_days),
            "reinforcement_count": len(reinforcement_days),
            "reinforcement_modules": ";".join(reinforcement_modules),
            "many_to_many_days": ";".join(multi_topic_days),
            "rationale": t["rationale"],
        })
    _write_csv(root / "reference" / "new-topics-traceability.csv", columns, rows)


def write_project_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["project_id", "project_name", "sequence", "prerequisites", "stage",
               "source_modules", "related_days", "milestones", "disciplines",
               "assessment_ids", "status"]
    rows = []
    for p in sorted(model["projects"], key=lambda x: x["sequence"]):
        milestones = [ms for ms in model["milestones"] if ms["project"] == p["id"]]
        modules_touched = _unique([ms["module"] for ms in milestones])
        related_days = [d["day_id"] for d in model["days"] if p["id"] in d["projects"]]
        disciplines = _unique([disc for ms in milestones for disc in ms["disciplines"]])
        assessment_ids = _unique([
            _module(model["modules"], module_id)["assessment_id"]
            for module_id in modules_touched
        ])
        rows.append({
            "project_id": p["id"],
            "project_name": p["name"],
            "sequence": p["sequence"],
            "prerequisites": ";".join(p["prerequisites"]) or "-",
            "stage": p["stage"],
            "source_modules": ";".join(modules_touched),
            "related_days": ";".join(related_days),
            "milestones": ";".join(ms["id"] for ms in milestones),
            "disciplines": ";".join(disciplines),
            "assessment_ids": ";".join(assessment_ids),
            "status": "PLANNED",
        })
    _write_csv(root / "reference" / "project-traceability.csv", columns, rows)


def write_requirement_traceability(root: Path, model: dict[str, Any]) -> None:
    columns = ["requirement_id", "source_document", "source_section", "curriculum_requirement",
               "declared_discipline_ids", "lesson_ids", "practical_ids", "assessment_ids",
               "milestone_ids", "project_ids", "resolution", "review_status", "verified_by",
               "ambiguity"]
    rows = []
    for req in model["requirements_resolved"]:
        rows.append({
            "requirement_id": req["id"],
            "source_document": req["source"],
            "source_section": req["section"],
            "curriculum_requirement": req["text"],
            "declared_discipline_ids": ";".join(req["disciplines"]),
            "lesson_ids": ";".join(req["day_ids"]),
            "practical_ids": ";".join(req["lab_ids"]),
            "assessment_ids": ";".join(req["assessment_ids"]),
            "milestone_ids": ";".join(req["milestone_ids"]),
            "project_ids": ";".join(req["projects"]),
            "resolution": req["resolution"],
            "review_status": req["review_status"],
            "verified_by": req["verified_by"],
            "ambiguity": req["notes"],
        })
    _write_csv(root / "reference" / "requirement-traceability.csv", columns, rows)


def write_requirement_evidence(root: Path, model: dict[str, Any]) -> None:
    columns = [
        "requirement_id", "source_document", "source_section", "requirement_description",
        "day_id", "learning_outcome", "practical_activity", "assessment_id",
        "assessment_criterion", "project_milestone", "evidence_description",
        "authoring_status", "evidence_status", "review_status", "verification_status",
        "reviewer", "verification_evidence",
    ]
    _write_csv(root / "reference" / "requirement-evidence.csv", columns,
               model["requirement_evidence"])


def write_content_conservation(root: Path, model: dict[str, Any]) -> None:
    columns = ["old_outcome_id", "old_day", "old_module_id", "old_module_name",
               "old_title", "old_objective", "old_practical", "old_independent",
               "old_testing", "new_day_ids", "mapping_status", "preservation_decision",
               "mapping_relationship", "rationale", "explanation", "concept_overlap",
               "new_learning_outcomes", "new_practical_activities",
               "new_assessment_evidence", "assessment_id", "project_milestone",
               "instructional_evidence", "review_status", "verification_status"]
    rows = list(model["conservation_resolved"])
    total_old = len(rows)
    retained = sum(1 for r in rows if r["mapping_status"] not in {"NOT_YET_MAPPED", "DEFECT"})
    rows.append({
        "old_outcome_id": "TOTAL", "old_day": "", "old_module_id": "ALL",
        "old_module_name": "Original 330-day authored outcomes", "old_title": "",
        "old_objective": "", "new_day_ids": "", "mapping_status": "SUMMARY",
        "rationale": f"{retained} of {total_old} original outcomes mapped to integrated days.",
        "concept_overlap": "", "assessment_id": "", "project_milestone": "",
        "instructional_evidence": "",
    })
    _write_csv(root / "reference" / "content-conservation.csv", columns, rows)


def write_duration_justification(root: Path, model: dict[str, Any]) -> None:
    columns = [
        "block", "day_id", "days", "category", "requirement_id", "competency",
        "why_dedicated", "why_not_existing", "prerequisite_knowledge",
        "practical_deliverable", "independent_practice", "assessment_method",
        "project_integration", "evidence", "reason", "review_status",
    ]
    rows = [{
        "block": "BASE-330",
        "day_id": "",
        "days": 330,
        "category": "original 330-day source content",
        "requirement_id": "BASE-330",
        "competency": "All original 330 baseline outcomes (see content-conservation.csv).",
        "why_dedicated": "The 300 core plus 30 former extension days are the conserved baseline.",
        "why_not_existing": "This block is the existing baseline, not an addition.",
        "prerequisite_knowledge": "Not applicable to the baseline block.",
        "practical_deliverable": "Baseline artifacts recorded in content-conservation.csv.",
        "independent_practice": "Baseline independent practice conserved per outcome.",
        "assessment_method": "Baseline module gates A-001..A-020 where mapped.",
        "project_integration": "Baseline project artifacts.",
        "evidence": "MASTER-CURRICULUM.md; PROJECT-MAP.md",
        "reason": "The original core plus former extension content, conserved at outcome granularity in content-conservation.csv.",
        "review_status": "NOT_REVIEWED",
    }]
    for row in model["duration_additions"]:
        rows.append({
            "block": row["day_id"],
            "day_id": row["day_id"],
            "days": 1,
            "category": row["category"],
            "requirement_id": row["requirement_id"],
            "competency": row["competency"],
            "why_dedicated": row["why_dedicated"],
            "why_not_existing": row["why_not_existing"],
            "prerequisite_knowledge": row["prerequisite_knowledge"],
            "practical_deliverable": row["practical_deliverable"],
            "independent_practice": row["independent_practice"],
            "assessment_method": row["assessment_method"],
            "project_integration": row["project_integration"],
            "evidence": row["evidence"],
            "reason": row["reason"],
            "review_status": row["review_status"],
        })
    for row in model["duration_justification"]:
        rows.append({
            "block": "NOTE-" + row["block"],
            "day_id": "",
            "days": 0,
            "category": "allocation note (already counted above)",
            "requirement_id": "-",
            "competency": row["block"],
            "why_dedicated": row["reason"],
            "why_not_existing": "This is a planning note, not an additional day.",
            "prerequisite_knowledge": "See the corresponding allocation category.",
            "practical_deliverable": "Covered by the per-day rows.",
            "independent_practice": "Covered by the per-day rows.",
            "assessment_method": "Covered by the per-day rows.",
            "project_integration": "Covered by the per-day rows.",
            "evidence": "MASTER-CURRICULUM.md",
            "reason": row["reason"],
            "review_status": "NOT_REVIEWED",
        })
    rows.append({
        "block": "TOTAL", "day_id": "", "days": model["total_days"], "category": "sum",
        "requirement_id": "-",
        "competency": "All planned study days.",
        "why_dedicated": "Sum of the conserved baseline and every justified additional day.",
        "why_not_existing": "Not applicable to the total.",
        "prerequisite_knowledge": "Not applicable to the total.",
        "practical_deliverable": "See per-day rows.",
        "independent_practice": "See per-day rows.",
        "assessment_method": "See per-day rows.",
        "project_integration": "See per-day rows.",
        "evidence": f"{model['authored_day_count']} authored days, {model['planned_day_count']} planned days",
        "reason": "330 conserved source days plus one justified row per additional day; matched against the generated day plan by the validator.",
        "review_status": "NOT_REVIEWED",
    })
    _write_csv(root / "reference" / "duration-justification.csv", columns, rows)


def write_defect_register(root: Path, model: dict[str, Any]) -> None:
    lines = [
        "# Defect Register",
        "",
        "Defects found in the pre-refactor generator/validator and their resolution.",
        "Evidence is reproducible from `reference/DAY-MAP.csv` and the traceability CSVs.",
        "",
        "| ID | Defect | Resolution | Status | Evidence |",
        "|---|---|---|---|---|",
    ]
    for defect in model["defects"]:
        lines.append(
            f"| {defect['id']} | {defect['defect']} | {defect['resolution']} | "
            f"{defect['status']} | {defect['evidence']} |"
        )
    lines.append("")
    _write_text(root / "reference" / "DEFECT-REGISTER.md", "\n".join(lines))


def write_source_audit(root: Path, model: dict[str, Any]) -> None:
    audit_columns = [
        "source_id", "source", "scope", "sections", "revision", "requirement_ids",
        "mapped_days", "mapped_projects", "mapped_milestones", "conflicts",
        "conflict_decision_ids", "review_status", "reviewer", "review_date",
        "outstanding_work",
    ]
    _write_csv(root / "reference" / "source-audit.csv", audit_columns, model["source_audit"])
    conservation = model["conservation_resolved"]
    mapped = sum(1 for r in conservation if r["mapping_status"] not in {"NOT_YET_MAPPED", "DEFECT"})
    unmapped = [r for r in conservation if r["mapping_status"] in {"NOT_YET_MAPPED", "DEFECT"}]
    resolutions: dict[str, int] = {}
    for req in model["requirements_resolved"]:
        resolutions[req["resolution"]] = resolutions.get(req["resolution"], 0) + 1
    lines = [
        "# Source Audit",
        "",
        "```yaml",
        "audit_date: 2026-12-16",
        'auditor: "tools/generate_curriculum_plan.py (generated audit; human review pending)"',
        "sources_read:",
        "  - MASTER-CURRICULUM.md",
        "  - PROJECT-MAP.md",
        "  - CONCEPT-DEPENDENCY-MAP.md",
        "  - TECH-STACK-STRATEGY.md",
        "  - ASSESSMENT-STRATEGY.md",
        "  - LEARNING-METHODOLOGY.md",
        "  - CONTRIBUTING.md",
        "  - README.md",
        "status: PARTIAL",
        "status_reason: planning and day-context are traced; lesson bodies and project specs are not generated in this batch",
        "open_conflicts: see reference/SOURCE-DECISIONS.md",
        "```",
        "",
        "## Scope",
        "",
        "This audit maps the eight authoritative sources to the integrated",
        f"{model['total_days']}-day plan. Conflicts are recorded in",
        "`reference/SOURCE-DECISIONS.md`; this document is generated so its counts,",
        "day references and coverage always match the planning artifacts.",
        "It does not claim that lessons or project specifications are complete.",
        "Do not hand-edit: run `python tools/generate_curriculum_plan.py`.",
        "",
        "## Per-source audit",
        "",
        "The machine-readable audit is `reference/source-audit.csv`. Mapped days are the",
        "specific days that evidence a requirement from that source; a source is never",
        "credited with all days merely by being authoritative.",
        "",
        "| Source | Sections | Revision | Requirement IDs | Mapped days | Mapped projects | Conflicts | Decisions | Reviewer | Status |",
        "|---|---|---|---|---:|---|---|---|---|---|",
    ]
    for row in model["source_audit"]:
        mapped_days = [d for d in row["mapped_days"].split(";") if d]
        lines.append(
            f"| {row['source']} | {row['sections']} | {row['revision']} | "
            f"{row['requirement_ids']} | {len(mapped_days)} | {row['mapped_projects']} | "
            f"{row['conflicts']} | {row['conflict_decision_ids']} | "
            f"{row['reviewer'] or 'pending'} | {row['review_status']} |"
        )
    lines += [
        "",
        "## Authoring status",
        "",
        f"- Authored days (lesson activity text present): **{model['authored_day_count']}**",
        f"- Planned days (objective and concepts present, activity text pending): **{model['planned_day_count']}**",
        "",
        "## Non-negotiable counts",
        "",
        "| Requirement | Value | Evidence |",
        "|---|---:|---|",
        f"| Total study days | {model['total_days']} | `DAY-MAP.csv` continuous DAY-001..DAY-{model['total_days']:03d} |",
        f"| Focused hours | {model['total_hours']:,} | {model['total_days']} x {model['focused_hours_per_day']} |",
        f"| Modules | {model['module_count']} | `MODULE-ALLOCATION.csv` module rows |",
        f"| Projects | {model['project_count']} | `project-traceability.csv` rows |",
        f"| Project milestones | {model['milestone_count']} | `curriculum-registry.json` project_milestones |",
        f"| Disciplines | {model['discipline_count']} | `topic-traceability.csv` rows |",
        f"| AI engineering topics | {model['new_topic_count']} | `new-topics-traceability.csv` rows |",
        "",
        "## 1. Discipline coverage",
        "",
        "Day rows below are day-level requirement evidence; module membership alone does not",
        "count as coverage. Authored-day counts show how many of those days already have",
        "lesson activity text.",
        "",
        "| Discipline | Name | Taught days | Authored days | First introduction | Assessments | Projects |",
        "|---|---|---:|---:|---|---:|---:|",
    ]
    for disc_id, disc_name in DISCIPLINES:
        taught = [d for d in model["days"] if disc_id in d["disciplines_taught"]]
        authored = [d for d in taught if d["authoring_status"] == "AUTHORED"]
        intro = [d for d in model["days"] if disc_id in d["disciplines_introduced"]]
        assessed = [d for d in model["days"] if disc_id in d["disciplines_assessed"]]
        projects = _unique([p for d in taught for p in d["projects"]])
        lines.append(
            f"| {disc_id} | {disc_name} | {len(taught)} | {len(authored)} | "
            f"{(intro[0]['day_id'] if intro else '-')} | "
            f"{len(_unique([d['assessment_id'] for d in assessed]))} | {len(projects)} |"
        )
    lines += [
        "",
        "## 2. AI engineering topic coverage",
        "",
        "| Topic | Name | Primary module | Introduction | Guided | Independent | Project application | Assessment | Reinforcement days |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for t in model["new_topics"]:
        reinforcement = ";".join(
            _module_day(model["modules"], module_id, local_index)
            for module_id, local_index in t["reinforce"]
        )
        lines.append(
            f"| {t['id']} | {t['name']} | {t['module']} | "
            f"{_module_day(model['modules'], t['intro'][0], t['intro'][1])} | "
            f"{_module_day(model['modules'], t['guided'][0], t['guided'][1])} | "
            f"{_module_day(model['modules'], t['independent'][0], t['independent'][1])} | "
            f"{t['milestone']} | {_module(model['modules'], t['assessment'])['assessment_id']} | "
            f"{reinforcement} |"
        )
    lines += [
        "",
        "## 3. Project traceability",
        "",
        "| Seq | Project | Prerequisites | Milestones | Related days |",
        "|---:|---|---|---:|---:|",
    ]
    for p in sorted(model["projects"], key=lambda x: x["sequence"]):
        milestones = [ms for ms in model["milestones"] if ms["project"] == p["id"]]
        related = [d["day_id"] for d in model["days"] if p["id"] in d["projects"]]
        lines.append(
            f"| {p['sequence']} | {p['id']} {p['name']} | "
            f"{', '.join(p['prerequisites']) or '-'} | {len(milestones)} | {len(related)} |"
        )
    lines += [
        "",
        "## 4. Content conservation",
        "",
        f"`reference/content-conservation.csv` maps **{mapped} of {len(conservation)}** original",
        "authored outcomes to integrated days at outcome granularity. Each row carries the",
        "old objective, the new day IDs, a mapping status and a concept overlap.",
    ]
    for row in unmapped:
        lines.append(
            f"- `{row['old_outcome_id']}` ({row['old_day']}, {row['old_title']}): "
            f"{row['mapping_status']} - {row['rationale']}"
        )
    lines += [
        "",
        "`reference/duration-justification.csv` gives one justified row per day added beyond",
        f"the original 330-day source plan and sums to {model['total_days']} days.",
        "",
        "## 5. Requirement traceability",
        "",
        "`reference/requirement-traceability.csv` records every substantive source requirement",
        "with day-level evidence, a resolution state and an explicit review status. README.md",
        "is traced as navigation only. Resolution counts:",
        "",
    ]
    for resolution in sorted(resolutions):
        lines.append(f"- `{resolution}`: {resolutions[resolution]}")
    lines += [
        "",
        "No requirement is marked VERIFIED; reviewer fields are empty until human review.",
        "",
        "## 6. Conflict status",
        "",
        "C-001 (core day-table arithmetic), C-002 (artifact paths), C-003 (lesson-type",
        "vocabulary), C-004 (430-day integrated duration) and C-005 (project resequencing)",
        "are recorded in `reference/SOURCE-DECISIONS.md`. No source requirement was removed",
        "or downgraded.",
        "",
    ]
    _write_text(root / "reference" / "SOURCE-AUDIT.md", "\n".join(lines))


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
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


ARTIFACT_FILES = [
    "CURRICULUM-INDEX.md",
    "reference/curriculum-registry.json",
    "reference/DAY-MAP.csv",
    "reference/MODULE-ALLOCATION.csv",
    "reference/topic-traceability.csv",
    "reference/new-topics-traceability.csv",
    "reference/project-traceability.csv",
    "reference/requirement-traceability.csv",
    "reference/requirement-evidence.csv",
    "reference/content-conservation.csv",
    "reference/duration-justification.csv",
    "reference/source-audit.csv",
    "reference/DEFECT-REGISTER.md",
    "reference/SOURCE-AUDIT.md",
]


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
    write_requirement_evidence(root, model)
    write_content_conservation(root, model)
    write_duration_justification(root, model)
    write_defect_register(root, model)
    write_source_audit(root, model)
    return model


def check_artifacts(root: Path) -> int:
    import tempfile

    model = build_model()
    with tempfile.TemporaryDirectory() as td:
        generated_root = Path(td)
        write_all(generated_root)
        drift: list[str] = []
        for relative in ARTIFACT_FILES:
            expected = generated_root / relative
            actual = root / relative
            if not actual.is_file():
                drift.append(f"MISSING {relative}")
            elif expected.read_bytes() != actual.read_bytes():
                drift.append(f"STALE   {relative}")
    print(f"modules={model['module_count']} days={model['total_days']} hours={model['total_hours']} "
          f"projects={model['project_count']} milestones={model['milestone_count']} "
          f"disciplines={model['discipline_count']} topics={model['new_topic_count']}")
    if not drift:
        print("Artifacts are up to date.")
        return 0
    for item in drift:
        print(f"  {item}")
    print(f"{len(drift)} artifact(s) out of date. Run: python tools/generate_curriculum_plan.py")
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate integrated curriculum planning artifacts.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--check", action="store_true",
                        help="Build in memory, compare with committed artifacts, write nothing; exit 1 on drift.")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if args.check:
        return check_artifacts(root)
    model = write_all(root)
    print(f"Wrote integrated plan: modules={model['module_count']} days={model['total_days']} "
          f"hours={model['total_hours']} projects={model['project_count']} "
          f"milestones={model['milestone_count']} "
          f"disciplines={model['discipline_count']} topics={model['new_topic_count']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
