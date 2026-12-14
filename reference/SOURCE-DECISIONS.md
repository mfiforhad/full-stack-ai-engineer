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
- **Status:** OPEN — awaiting curriculum-owner decision.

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
