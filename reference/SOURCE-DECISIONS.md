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
- **Status:** RESOLVED.

---

## Handling new conflicts

To add an entry:

1. Quote or precisely cite the conflicting sections and line-level evidence.
2. State which requirement or count is affected.
3. Apply the precedence order above to choose a working interpretation.
4. Record the open question and owner action; do not edit source scope silently.
5. Reference the decision ID from the affected audit/traceability row.
