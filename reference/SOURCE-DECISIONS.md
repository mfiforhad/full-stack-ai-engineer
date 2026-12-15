# Source Decisions and Conflict Log

This file records contradictions and ambiguities found while auditing the
eight authoritative source documents. Per `agent-spec/SOURCE-OF-TRUTH.md`,
conflicts are **recorded, not silently resolved**. Each entry states the exact
sources, the impact, the working interpretation, and the owner decision that is
still required.

## Precedence used for interpretation

1. `MASTER-CURRICULUM.md` — scope, module order, day counts, graduate outcomes.
2. `PROJECT-MAP.md` — project identity, purpose, skill mapping.
3. `CONCEPT-DEPENDENCY-MAP.md` — prerequisites and learning order.
4. `TECH-STACK-STRATEGY.md` — technology choices and sequencing.
5. `ASSESSMENT-STRATEGY.md` — evidence and pass criteria.
6. `LEARNING-METHODOLOGY.md` — pedagogy.
7. `CONTRIBUTING.md` — quality, safety and review rules.
8. `README.md` — navigation and overview only.

When two of these documents disagree, the higher-precedence document governs for
its own subject area. If the conflict cannot be resolved without changing scope,
it is recorded here and escalated to the curriculum owner. Do not invent days,
projects, disciplines or evidence to make a count pass.

---

## C-001 — Core module day table sums to 298, stated core total is 300

- **Source:** `MASTER-CURRICULUM.md`
- **Sections:** "Core curriculum --- 300 days" module table and the line
  "**Total** **300**".
- **Conflict:** The per-module day counts in the table sum to **298**, not the
  stated **300**:

  | Module | Days |
  |---|---:|
  | 1 Computer and engineering foundations | 8 |
  | 2 Programming logic and mathematics | 12 |
  | 3 Python engineering | 20 |
  | 4 Data structures and algorithms | 12 |
  | 5 Internet, networking and developer tools | 8 |
  | 6 HTML, CSS and UI foundations | 12 |
  | 7 JavaScript and TypeScript | 18 |
  | 8 React, Next.js and frontend engineering | 22 |
  | 9 SQL and relational database design | 16 |
  | 10 PostgreSQL, SQLAlchemy and FastAPI | 22 |
  | 11 Software architecture and professional API engineering | 14 |
  | 12 Testing, security and quality engineering | 14 |
  | 13 Advanced database and performance engineering | 16 |
  | 14 Async, messaging and distributed systems | 16 |
  | 15 Cloud, DevOps and infrastructure engineering | 16 |
  | 16 LLM and generative AI engineering | 16 |
  | 17 RAG, agents and advanced AI systems | 20 |
  | 18 Production AI engineering and evaluations | 12 |
  | 19 Advanced system design and enterprise architecture | 12 |
  | 20 Capstone and professional engineering assessment | 12 |
  | **Table sum** | **298** |
  | **Stated total** | **300** |

- **Impact:** A generator that trusts only the table would produce 328 total
  days (298 core + 30 extension) instead of the non-negotiable 330.
- **Working interpretation (not a source edit):** The stated totals — 300 core,
  30 mandatory extension, 330 total — are authoritative and non-negotiable. The
  table is accepted as the module sequence, but its arithmetic is treated as an
  unresolved defect in the source. The two unallocated core days **must not be
  invented, duplicated, or dropped** by a generator. They require an explicit
  curriculum-owner allocation.
- **Validator behavior:** The validator enforces exactly 300 unique core day IDs
  and exactly 30 extension day IDs in strict mode. It does **not** enforce the
  298-day per-module table as a sum, because doing so would contradict the
  controlling 300-day total. It reports this decision in non-strict output so
  the issue stays visible.
- **Required owner action:** Confirm where the two remaining core days belong
  (for example, a module review/integration allocation) and update
  `MASTER-CURRICULUM.md` in a dedicated, reviewed change. Until then, treat the
  300-day total as the target and keep this entry open.
- **Status (original):** OPEN — awaiting curriculum-owner decision. Retained for
  historical traceability; see the resolution below.

### C-001 resolution (2026-12-14)

- **Decision status:** RESOLVED — allocation corrected in this change; the
  original discrepancy text above is preserved unchanged.
- **Root cause:** The original 20-module table was authored before the additive
  mandatory-topic register was merged. The register added substantial required
  outcomes (domain modeling, data governance, accounting, privacy, supply-chain,
  feature flags, chaos, FinOps) into existing modules without re-checking that
  the per-module day arithmetic still summed to the stated 300. Modules 3 and 9
  absorbed the densest prerequisite-critical additions while remaining among the
  tightest allocations, creating beginner-overload risk and weakening the
  Python→data-structures and SQL→ORM readiness gates.
- **Alternatives considered:**
  1. Spread one day into two arbitrary large modules (e.g., 8 and 17) — rejected
     because it would satisfy arithmetic without a learning purpose.
  2. Add both days to Module 20 (capstone) — rejected because it does not fix
     any prerequisite or beginner-readiness gap.
  3. Add one new standalone module — rejected because it would break the
     20-module structure and the registry/template contract without need.
  4. Reduce or compress another module to fund the days — rejected because the
     task forbids removing or weakening scope.
- **Educational reasoning:** The task requires two educationally justified days.
  Both selected modules are prerequisite gates explicitly named in
  `CONCEPT-DEPENDENCY-MAP.md` ("Before frameworks: build/debug small programs
  independently"; "Before ORM: write joins, constraints and transactions in
  SQL"). Module 3 is the beginner's first large programming module (20 days) and
  absorbs testable business rules, validation, structured logging and safe
  dependency management. Module 9 (16 days) absorbs three mandatory disciplines
  at once (D-002 domain modeling, D-007 data governance, D-003 financial schema)
  on top of SQL mechanics, and it gates the ORM/FastAPI module. One additional
  integration/consolidation day in each module provides spaced review, an
  integrated mini-build, seeded-defect debugging and a module gate without
  introducing new terminology or moving advanced material earlier.
- **Final allocation:**
  - Module 3 Python engineering: 20 → **21** days (adds one consolidation and
    gate day before data structures).
  - Module 9 SQL and relational database design: 16 → **17** days (adds one
    integration and gate day before PostgreSQL/ORM).
  - All other core modules unchanged. Core total remains **300**.
  - Extension unchanged at 6 + 10 + 10 + 4 = **30**; grand total **330**.
- **Affected modules:** 3 and 9. Downstream ranges shift automatically because
  day numbers are contiguous (`DAY-001`…`DAY-300`); no IDs are renumbered and no
  topic is removed.
- **Consequences for prerequisites/projects/assessments:** Module 4 now starts at
  `DAY-042`; Module 10 now starts at `DAY-131`; all later module ranges shift by
  two days in total. Project milestone days and assessment evidence are resolved
  against the corrected 330-day index (`CURRICULUM-INDEX.md`). No prerequisite
  edge changes direction; no project is added or removed.
- **Validation evidence:** `CURRICULUM-INDEX.md`, `reference/DAY-MAP.csv` and
  `reference/MODULE-ALLOCATION.csv` sum to 300 core + 30 extension = 330;
  `python tools/validate_curriculum.py` reports the structural state; see the
  final report for exact commands and results.
- **Superseding decision:** The 300+30 structure described here was replaced by
  the integrated 430-day design in **C-004**. The C-001 arithmetic record is
  retained for history; the current curriculum has no separate extension.

---

## C-004 — Integrated 430-day duration replaces 300 core + 30 extension

- **Source:** Task brief (authoritative for this change) plus
  `MASTER-CURRICULUM.md`'s mandatory-topic register and
  `reference/new-topics-traceability.csv` requirements.
- **Conflict:** The source curriculum defines 330 days (300 core + 30 extension)
  but also adds 11 mandatory AI engineering topics (transformer
  fundamentals, model selection, fine-tuning/PEFT, retrieval evaluation, early
  LLM evaluation, multimodal, inference optimization, AI gateways, data-pipeline
  operations, context/harness engineering, user feedback), each requiring an
  introduction, guided and independent practice, a project application and an
  assessment. Folding those topics *and* integrating the 30 extension days
  cannot be done inside 330 days without removing or compressing existing
  source subjects.
- **Resolution:** Adopt one integrated journey of **430 study days / 2,150
  focused hours**, 33 modules across Stages A–I, no separate extension pathway.
  The former extension material is folded into the mainline where its
  prerequisites live: product discovery early (M05), data pipelines (M17)
  before RAG (M23), ML foundations (M18) before model selection (M20) and
  serving (M28), governance/MLOps with production AI (M30). All 12 projects, 25
  disciplines and 11 AI topics remain mandatory.
- **Alternatives considered:** (1) keep 330 days and compress subjects —
  rejected because it removes source scope; (2) keep a separate extension after
  a shortened core — rejected because it preserves a disconnected pathway and
  defers prerequisite-dependent topics; (3) add optional electives — rejected
  because the topics are mandatory.
- **Impact:** Registry is schema version 2 with counts derived from the module
  list; day IDs run continuously `DAY-001`…`DAY-430`; the old `pathway`,
  `extension_group`, `core`, `extension` and `extension_allocation` concepts are
  removed. The validator enforces the new structure and rejects legacy keys.
- **Validator behavior:** Counts, module ranges and sequencing are read from
  `reference/curriculum-registry.json`; strict mode requires 430 continuous day
  rows, 33 module allocations, non-empty transfer metadata, 12 project specs and
  complete discipline/topic traceability. Planned mode additionally requires
  `reference/content-conservation.csv` (all 330 original days retained) and
  `reference/duration-justification.csv` (blocks summing to 430) to match the
  registry totals, so the duration cannot silently drift.
- **Status:** RESOLVED — applied in this change.

---

## C-005 — Project delivery order differs from numeric project IDs

- **Source:** `PROJECT-MAP.md`, `CONCEPT-DEPENDENCY-MAP.md` (data before RAG; ML
  fundamentals before model serving), and the task brief's ordering rules.
- **Conflict:** The source project IDs are stable (`P-001`…`P-012`), but the
  skill dependencies require the data pipeline project (`P-011`) before the RAG
  project (`P-007`) and the ML serving project (`P-012`) before the production AI
  platform (`P-010`). Numeric ID order would violate the dependency order.
- **Resolution:** Keep all stable IDs and names unchanged, and add an explicit
  `sequence` field (1–12) plus `prerequisites` to the registry and project
  traceability. Delivery order is: P-001, P-002, P-003, P-005, P-004, P-006,
  P-011, P-012, P-007, P-008, P-009, P-010.
- **Impact:** No project is added, removed or renamed. The validator checks
  unique contiguous sequences, acyclic prerequisites, and the two hard
  constraints (P-011 before P-007; P-012 before P-010).
- **Status:** RESOLVED — applied in this change.

---

## C-002 — Planning artifact paths differ between task brief and agent-spec

- **Sources:** Task brief (authoritative for this change) vs
  `agent-spec/OUTPUT-MANIFEST.md`, `agent-spec/GENERATION-WORKFLOW.md`,
  `agent-spec/SOURCE-AUDIT-TEMPLATE.md`, `agent-spec/README.md`.
- **Conflict:** The agent-spec documents place the planning index under `book/`
  (`book/CURRICULUM-INDEX.md`, `book/DAY-MAP.csv`) and use lowercase
  `reference/source-audit.md`. The task requires root `CURRICULUM-INDEX.md`,
  `reference/DAY-MAP.csv`, `reference/MODULE-ALLOCATION.csv`,
  `reference/SOURCE-AUDIT.md` and three traceability CSVs at `reference/`.
- **Resolution:** Adopt the task paths as canonical: `CURRICULUM-INDEX.md` at the
  repository root and all machine-readable planning/traceability files under
  `reference/` with the task's exact names and casing. `book/` is reserved for
  generated lesson and course material. Update `agent-spec/OUTPUT-MANIFEST.md`,
  `GENERATION-WORKFLOW.md`, `SOURCE-AUDIT-TEMPLATE.md`, `README.md`, the validator
  manifest fallback and its tests so there is one source of truth.
- **Impact:** No day, project, discipline or assessment count changes. This is a
  path/naming decision only.
- **Status:** RESOLVED — applied in the same change that adds the planning index.

---

## C-003 — Lesson-type vocabulary differs between task brief and validator

- **Sources:** Task brief vs `agent-spec/LESSON-TEMPLATE.md` and
  `tools/validate_curriculum.py`.
- **Conflict:** The task names five lesson types
  (`introduction`, `practice`, `integration`, `review`, `assessment`). The
  template/validator previously allowed `introduction`, `revisit`, `review`,
  `capstone`, and the generated index uses `practice` and `integration`.
- **Resolution:** Adopt the task's five values as canonical and document them in
  `LESSON-TEMPLATE.md`. Retain `revisit` and `capstone` as accepted legacy aliases
  in the validator so older fixtures remain valid, but new lessons must use the
  canonical five. `assessment` replaces `capstone` as the gate-day type.
- **Impact:** Metadata vocabulary only; no scheduling or count change.
- **Status:** RESOLVED — applied in the same change.

---

## R-001 — Older "independent/optional extension" wording (resolved by terminology fix)

- **Sources:** `MASTER-CURRICULUM.md`, `README.md`, `PROJECT-MAP.md`.
- **Conflict:** Earlier text described the 30-day extension as an "independent
  extension" and referred to an "optional branch", which reads as optional and
  contradicts `AGENTS.md` and the mandatory-topic policy.
- **Resolution:** Terminology normalized to **30-Day Mandatory Extension** in
  `MASTER-CURRICULUM.md`, `README.md`, `PROJECT-MAP.md`, `AGENTS.md`,
  `CONTRIBUTING.md` and the `agent-spec/` documents. No day counts changed.
- **Status:** RESOLVED (historical; the extension was later folded into the
  integrated 430-day mainline by C-004).

---

## C-006 — Old DAY-221 Kubernetes outcome has no dedicated integrated day

- **Sources:** baseline 330-day authored day map (commit
  `e9c0cff1172db0808ad9a8b13589717cf7001543`) vs the integrated 430-day plan
  (`reference/curriculum-registry.json`, `reference/DAY-MAP.csv`).
- **Conflict:** baseline outcome `OLD-221` ("Kubernetes: pods, services and
  rollout", objective "Operate a container after Docker fundamentals.") fell on
  cloud/DevOps day `DAY-221`. In the integrated plan `DAY-221` is M15
  "Review and integration - messaging". Outcome-level conservation maps 329 of
  330 baseline outcomes; `OLD-221` is the single `NOT_YET_MAPPED` row with
  concept overlap `pod;service;ingress;rollout` and instructional evidence
  `UNMAPPED`.
- **Resolution:** Do not fabricate a Kubernetes day or silently compress the
  outcome into a generic container day. Keep the gap recorded in
  `reference/content-conservation.csv` with rationale and `UNMAPPED` evidence.
  Container and deployment safety remain covered elsewhere in the integrated
  plan, but orchestration depth is unresolved.
- **Required owner action:** Allocate a dedicated integrated day for
  Kubernetes/orchestration depth, or explicitly approve a narrower substitute
  and update the baseline mapping decision.
- **Status:** OPEN — tracked in the generated source audit and content
  conservation; not silently resolved.

---

## C-007 — Authored day metadata is separated from planned day skeletons

- **Source:** task brief for the planning-model refactor vs the pre-existing
  generator (`tools/generate_curriculum_plan.py`).
- **Conflict:** the previous generator produced generic, repeated activity and
  transfer text for every day, so planning artifacts looked complete while no
  day had real instructional content. Treating that text as authored evidence
  would be fabricated validation evidence.
- **Resolution:** Day rows now carry `authoring_status`: `AUTHORED` days
  (pilot M01–M02, `DAY-001`…`DAY-020`) carry real guided, practical,
  independent, testing, failure, assessment, project-application and transfer
  content; the remaining days are `PLANNED` with objective/concepts only and
  explicit `PLANNED - ...` activity markers. Planned days may leave transfer
  fields empty until authored. `--planned` validates planning integrity;
  `--authored` rejects generic filler in any day and requires full content for
  authored days; `--strict` still requires every day authored plus all
  deliverable lessons/projects.
- **Impact:** No day, module, discipline, topic or project is removed; the
  430-day scope is unchanged. The pilot is an honest status marker, not a
  reduction in scope.
- **Status:** RESOLVED for the planning model; authoring of the remaining 410
  days and project specs remains open.

---

## C-008 — Day-level discipline evidence and milestone dependency corrections

- **Sources:** `MASTER-CURRICULUM.md` (mandatory disciplines),
  `PROJECT-MAP.md` (project identities/prerequisites),
  `CONCEPT-DEPENDENCY-MAP.md` (prerequisite ordering).
- **Conflict:** Module-level discipline inheritance could claim discipline
  coverage without any day teaching or assessing it, and the milestone graph
  contained milestones classified only as generic phases, preparation
  milestones with prerequisites/ordering issues, and project prerequisites that
  had no milestone-level dependency (for example P-007 requiring P-011).
- **Resolution:** Requirements and project traceability now require day-level
  teaching/assessment evidence for every declared discipline (no module
  inheritance). Milestones use canonical `P-###:M-##` IDs with explicit
  `kind` (`phase`, `preparation`, `completion`): exactly one latest
  `completion` milestone per project building on a non-completion milestone,
  and at most one earliest prerequisite-free `preparation` milestone.
  Milestone prerequisites are acyclic and point to earlier modules or earlier
  days within the same module. Project prerequisites must be backed by
  milestone-level dependencies, including P-011 before P-007 and P-012 before
  P-010; the supporting milestone edges were corrected accordingly.
- **Impact:** No project, milestone count, module or day count changed; only
  evidence resolution and dependency edges were corrected.
- **Status:** RESOLVED — validated by `--planned` and the validator test suite.

---

## Handling new conflicts

To add an entry:

1. Quote or precisely cite the conflicting sections and line-level evidence.
2. State which requirement or count is affected.
3. Apply the precedence order above to choose a working interpretation.
4. Record the open question and owner action; do not edit source scope silently.
5. Reference the decision ID from the affected audit/traceability row.
