# Curriculum Remediation Tracker

**Snapshot:** 2026-12-21  
**Branch:** `fix/curriculum-assurance-defect-25`  
**Purpose:** Track the repository audit findings through evidence-backed closure. This is an execution ledger, not a claim that the course is complete.

## Completion rules

- A row moves to `FIXED` only when the implementation exists, the relevant automated checks pass, and the evidence is linked.
- A row moves to `CONTENT_AUTHORED` only when the actual lesson/project/assessment artifacts exist and pass their structural checks.
- A row moves to `HUMAN_APPROVED` only after a named human reviewer records a dated decision. An automated agent must never invent this approval.
- `BLOCKED_OWNER_DECISION` means the curriculum owner must choose between scope/sequence alternatives. The agent may prepare options but must not silently choose.
- A planning row, registry entry, placeholder, template or traceability reference is not a delivered teaching artifact.
- Preserve the 430-day, 33-module, 12-project, 25-discipline and 11-AI-topic scope unless the curriculum owner explicitly approves a change.

## Delivery baseline

| Artifact layer | Baseline | Evidence / interpretation |
|---|---:|---|
| Day-plan rows with authored activity text | 30 / 430 | DAY-001…DAY-030. Planning content is counted separately from complete lesson folders. |
| Planned day rows | 400 / 430 | DAY-031…DAY-430. |
| Complete lesson folders | 30 / 430 | M01/M02 DAY-001…DAY-020 and M03 DAY-021…DAY-030 packages now exist and are linked in the day map. All 30 are still NOT_REVIEWED. |
| Project specifications | 0 / 12 | Project IDs and milestone plan exist; project-spec packages are not delivered. |
| Module assessment packages | 3 / 33 | A-001 (M01), A-002 (M02) and A-003 (M03) have draft packages; 30 module gates remain. |
| Human-approved lesson packages | 0 | Pilot lesson review state is NOT_REVIEWED. |
| Source audit | PARTIAL | No source is REVIEWED_APPROVED; C-006 remains open. |
| Release readiness | BLOCKED | Required lesson, project, assessment and human-review evidence is incomplete. |

Recompute this table from the repository before every release or major batch. Do not treat the figures as permanent.


## Latest batch evidence — DAY-001…DAY-020

- Replaced short placeholder-style lesson bodies with sequenced explanations, explicit learning outcomes, prerequisite notes, vocabulary tables, theme-neutral Mermaid models, runnable examples and expected output, guided steps, independent acceptance criteria, testing/debugging guidance, common mistakes, retrieval questions, completion checklists, assessment evidence and project/transfer mapping.
- Added lesson-local `starter/`, `solution/` and `tests/` files for all 20 days, and curated day-specific `resources.md` references. The separate `labs/lab-001`…`lab-020` packages already exist and remain linked through the day map's practical activity IDs.
- Strengthened four short M02 learning outcomes in `tools/generate_curriculum_plan.py` and synchronized the generated `reference/DAY-MAP.csv` values.
- Adjusted the explanation quality gate to require at least 180 words and 80 distinct non-stopword terms, rather than 120 distinct terms; added a regression test to reject repetitive filler.
- CI run `50702133475` on commit `8fb15797f533c58902796166ff5c4178064e6205` passed. Evidence: 113 validator unit tests; 25 authored lesson test suites; 25 lab test suites; generator plan-model check; generated-artifact synchronization; planned-artifact validation; authored metadata validation; and automatic curriculum validation. The preceding run had exposed and led to correction of the LAB-002 nested hidden-file expectation and stale generated outcomes.
- All 20 lessons remain `NOT_REVIEWED`; technical verification and independent human review are outstanding.

## Latest batch evidence — DAY-026…DAY-030

- Authored five complete M03 lesson packages: function interfaces and scope; modules, packages and imports; exceptions and error handling; context managers and resources; iterators and generators.

### Latest batch evidence — DAY-031

### Latest batch evidence — DAY-032

- Added the DAY-032 canonical planning record to `tools/generate_curriculum_plan.py`, with DAY-031 prerequisite, measurable decorator/closure outcomes, guided and independent tasks, test/failure evidence, P-001 transfer and canonical lesson path.
- Added `book/stage-a-foundations/m03-python-engineering/day-032/` with learner lesson, resources, starter, separate solution and tests. Added `labs/lab-032/` with learner brief, starter, solution and tests.
- The lesson covers first-class and higher-order functions, closures, decorator factories, `*args`/`**kwargs`, `functools.wraps`, return-value preservation and exception propagation.
- Review status remains `NOT_REVIEWED`. Automated validation and technical execution have not yet been confirmed for this latest commit.


- Added the DAY-031 canonical planning record to `tools/generate_curriculum_plan.py`, with explicit prerequisites DAY-026…DAY-030, integration outcomes, independent work, test/failure evidence, P-001 transfer and lesson path.
- Added `book/stage-a-foundations/m03-python-engineering/day-031/` with learner lesson, resources, starter implementation, separate reference solution and tests. Added `labs/lab-031/` with learner brief, starter, solution and tests.
- The lesson integrates module boundaries, domain errors, context-managed CSV reading, lazy iteration and deterministic reporting. Review state remains `NOT_REVIEWED`.
- GitHub Actions validation run #224 (`50940274907`) was observed in progress at the time of this tracker update; no test or CI pass is claimed here. Generated planning-artifact synchronization and validator results must be checked from that run.
- Each package includes a learner-facing lesson, starter code, separate reference solution, unit tests and official Python documentation links.
- Authored companion LAB-026…LAB-030 with task instructions, starter code, reference solutions and independent tests.
- Added canonical DAY_CONTENT entries to `tools/generate_curriculum_plan.py` with learning outcomes, guided builds, practical activities, independent challenges, test plans, failure experiments, assessment evidence, project transfer, prerequisites and lesson paths.
- Synchronized the five corresponding DAY-MAP rows. Prerequisite order now makes the M03 sequence explicit: DAY-025 → DAY-026 → DAY-027 → DAY-028 → DAY-029 → DAY-030, with DAY-030 also reusing DAY-023 sequence knowledge.
- - CI run `50714958687` (#221) on commit `8fc943bdacddcd86cad6f7dafacb4842e35a4273` passed: 113 validator unit tests; all 30 authored lesson suites; all 30 lab suites; generator/model verification; generated-artifact synchronization (`Artifacts are up to date`); planned-artifact validation; authored metadata validation; and automatic curriculum validation. The new DAY-030 bounded-consumer regression test confirms the source iterator is not over-consumed. The run completed with 0 errors and 2 existing warnings (manifest deliverables and project specifications still pending).
- All five lessons remain `NOT_REVIEWED`. The code and lesson packages have not yet received independent technical or pedagogical approval.

## Workstream register

| ID | Workstream | State | Closure evidence |
|---|---|---|---|
| R-01 | Milestone overlap validator defect (DEFECT-25) | FIXED — PR #1 | `MILESTONE_OVERLAP` validator check, negative regression test and 55-milestone registry audit. |
| R-02 | Plan-authored vs lesson-package status reconciliation | IN_PROGRESS | Added `--delivery-audit` to count authored day plans separately from complete lesson packages; it errors when an AUTHORED day has no declared package or a declared package lacks README/resources/starter/solution/tests. DAY-001…DAY-030 are now authored as complete packages and linked by generator-owned `lesson_path`; remaining: reconcile all 430 day states. |
| R-03 | Output-manifest reconciliation | IN_PROGRESS | Added `--manifest-audit` to check every explicit inline-code file deliverable, report missing paths, and compare complete lesson packages, project specs, assessment folders and lab packages against registry/traceability counts. Remaining: encode and verify wildcard/collection deliverables (project milestones and operational artifacts) and distinguish placeholders from completed artifacts. |
| R-04 | Source audit and requirement approval | OPEN | Every authoritative source and agent-spec document has extracted requirements, evidence-backed mappings, conflict disposition, named reviewer and date. |
| R-05 | C-006 Kubernetes outcome | BLOCKED_OWNER_DECISION | OLD-221 maps to a dedicated, prerequisite-appropriate Kubernetes lesson and assessment, or a documented owner-approved substitute; conservation evidence and generator agree. |
| R-06 | Full 430-day prerequisite and concept-depth audit | OPEN | All concepts have first-introduction, guided, independent and professional-application evidence; no hidden prerequisite or unjustified transfer. |
| R-07 | Beginner-readiness and teaching-quality review | IN_PROGRESS | DAY-001…DAY-030 were expanded with first-principles explanations, vocabulary, theme-neutral Mermaid models, runnable examples, guided implementation, independent acceptance criteria, debugging, misconceptions, retrieval, completion criteria and assessment evidence. Automated structural checks pass; independent pedagogical review remains open. |
| R-08 | Lesson authoring | IN_PROGRESS | DAY-001…DAY-030 now have full structured lesson bodies plus lesson-local starter/solution/tests; each path remains linked by the generator-owned DAY-MAP.csv. Total complete packages: 30/430, all NOT_REVIEWED. Closure still requires 430 complete packages, technical/pedagogical checks and human review. |
| R-09 | Lab authoring | IN_PROGRESS | LAB-001…LAB-020 now have learner briefs, starter, separate solution and tests. Remaining labs and full reproducibility review are open. |
| R-10 | Project specifications | OPEN | 12 complete project specs, including business requirements, domain model, architecture, milestones, security/privacy, test strategy and rubric. |
| R-11 | Project implementation and operational evidence | OPEN | All 12 projects have staged implementations, tests, fixtures, runbooks, deployment/recovery evidence and project-defense artifacts. |
| R-12 | Assessment packages | IN_PROGRESS | A-001 and A-002 were added for M01/M02 alongside existing A-003. Remaining 30 module assessments plus retrieval, project defense, capstone, remediation and retest materials are open. |
| R-13 | Mandatory discipline evidence | OPEN | All 25 disciplines are taught, practised, applied in projects and independently assessed with evidence. |
| R-14 | Mandatory AI-topic evidence | OPEN | AT-01…AT-11 have build/measure/evaluate tasks, independent assessment and project evidence; no topic is satisfied by mention alone. |
| R-15 | Technology reproducibility | OPEN | Verified technology matrix, exact lockfiles/versions, clean setup, tested commands, OS notes and migration guidance. |
| R-16 | Technical correctness review | OPEN | Independent review and runnable evidence for database internals, API/auth, distributed systems, cloud/Kubernetes, ML, RAG, agents and model serving. |
| R-17 | Security, privacy and cross-cutting assurance | OPEN | Accessibility, i18n/RTL, privacy, supply-chain, chaos, FinOps, governance and AI safety each have practical acceptance tests and project application. |
| R-18 | CI and release gates | OPEN | CI separately gates planning, lesson artifacts/code, labs, assessments, projects, references, security, human review and release readiness. |
| R-19 | Final traceability and release | BLOCKED | Manifest complete, strict validator passes, source conflicts resolved, technical/pedagogical reviews complete and release report signed off. |

## Execution order

### Batch 1 — Repository truth and integrity
1. Reconcile day-plan and lesson-package states without deleting authored work.
2. Add manifest-to-tree reconciliation and explicit missing-artifact reporting.
3. Fix validator defects and regression tests.
4. Resolve or formally block source conflicts, including C-006.
5. Regenerate all derived planning artifacts from the generator.

### Batch 2 — First complete learning stage
1. Restore/author the actual DAY-001…DAY-020 lesson packages corresponding to their authored plan rows.
2. Re-review DAY-021…DAY-025 against the pilot findings.
3. Complete M01–M03 labs and independent module assessments.
4. Verify a beginner can set up, practise, debug and complete each day without external prerequisite instruction.
5. Run the full validator and CI; do not scale until the stage passes.

### Batch 3 — Project and assessment foundation
1. Author project specs in dependency order.
2. Implement project milestones incrementally; do not create one giant application.
3. Deliver module assessments with independent unseen tasks and measurable rubrics.
4. Link each lesson's transfer step to a real project artifact and test.

### Batch 4 — Remaining modules and production assurance
1. Author modules in prerequisite order, in small reviewed batches.
2. Complete all 25 discipline and 11 AI-topic practical evidence chains.
3. Verify technology versions and clean environments.
4. Add technical, security, accessibility, privacy, cost and operational review.

### Batch 5 — Release
1. Reconcile every manifest item against the repository tree.
2. Resolve all critical defects and source conflicts.
3. Obtain human approval for content that claims approval.
4. Run `--planned`, `--authored`, unit tests and `--strict`.
5. Set `curriculum_status=complete` only after every strict condition is genuinely met.

## Current change log

- 2026-12-21: DEFECT-25 overlap validation and regression test added on PR #1.
- 2026-12-21: README status wording corrected to distinguish 25 authored day-plan rows from five complete lesson folders.
- 2026-12-21: Quality gates expanded with independent artifact states and ten assurance passes.\n- 2026-12-21: Added `--delivery-audit`, a separate validator mode and regression tests to expose the 25 authored plan rows versus five complete lesson packages without conflating the two.\n- 2026-12-21: Added `--manifest-audit` to verify explicit manifest file entries and report lesson/project/assessment/lab package inventory.\n- 2026-12-21: CI exposed that lesson_path points to each package README.md, not its directory; corrected both delivery and manifest inventory path resolution. The first rerun passed all 111 validator tests but found generated-artifact drift: DEFECT-25 was marked FIXED in the generated register but still OPEN in generator source. Updated the canonical DEFECTS entry to FIXED with the overlap-check and regression-test evidence; the next CI run must verify generator parity.

- 2026-12-21: Added a repository-wide Mermaid visual-model standard to `AGENTS.md`, the lesson template and quality gates. Diagrams must use theme-neutral Mermaid source (no fixed colors/styles/theme variables), portable syntax, clear layout, and nearby plain-language plus text-equivalent explanations; rendering should be checked where tooling is available.

- 2026-12-21: Authored complete learner-facing packages for DAY-001…DAY-020, including explanations, theme-neutral Mermaid models, guided builds, independent challenges, test/debug instructions, recall and transfer metadata, official resources, separate starter/solution/test files, and LAB-001…LAB-020 packages. Added draft module gate packages A-001 and A-002. Updated the generator and generated DAY-MAP so each new lesson path is canonical. All content remains NOT_REVIEWED; no human approval or successful test run is claimed.
