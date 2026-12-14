# Full-Stack AI Engineer --- Assessment Strategy

## 1. Philosophy

Measure demonstrated engineering ability. Reading, watching videos,
copying a tutorial or reaching the last day is not sufficient. The
learner must explain, build independently, test, debug, defend
trade-offs and document.

## 2. Assessment layers

  -----------------------------------------------------------------------
  Layer                   Frequency               Evidence
  ----------------------- ----------------------- -----------------------
  Daily retrieval         Every study day         Recall, explain-back,
                                                  code checkpoint

  Practical lab           2--4 per module         Working code, tests,
                                                  debugging notes

  Weekly integration      Every sixth study day   Combined feature,
                                                  review, practical quiz

  Module gate             End of module           Practical
                                                  implementation and
                                                  explanation

  Project milestone       Each milestone          Demo, tests, README,
                                                  architecture notes

  Security/reliability    Relevant milestones     Threat model, failure
  review                                          tests, runbook

  Capstone defense        Final 12 days           Deployed product,
                                                  presentation, unseen
                                                  change
  -----------------------------------------------------------------------

## 3. Daily completion checklist

-   [ ] Explain the problem the concept solves.
-   [ ] Define new terms without copying.
-   [ ] Complete guided implementation.
-   [ ] Complete an independent task with limited help.
-   [ ] Test normal and edge cases.
-   [ ] Debug a defect or inspect a failure mode.
-   [ ] Explain a design trade-off.
-   [ ] Complete the Transfer to the Next Build step: state what this
      build unlocks, answer the recall prompts and record the integration
      checkpoint and failure experiment.
-   [ ] Commit work and write a short learning note.

If the learner cannot explain or reproduce the result, revisit it before
adding more abstractions.

## 4. Weekly review day

Every sixth study day: rebuild a small feature from memory; integrate
concepts; review readability/correctness/security; run tests and fix a
seeded bug; explain key ideas; update known/uncertain/forgotten notes;
assign targeted revision. Do not rush new content into review day.

## 5. Module gate rubric

Score each dimension 0--4:

    Score Meaning
  ------- ----------------------------------------------------------
        0 Cannot perform task, even with guidance
        1 Follows tutorial but cannot explain/adapt
        2 Completes familiar task with prompts; gaps remain
        3 Implements independently, tests and explains trade-offs
        4 Adapts to unfamiliar requirements and diagnoses failures

Dimensions: conceptual understanding; independent implementation;
testing/debugging; correctness/edge cases; security/reliability
awareness; documentation/communication.

**Pass rule:** average at least 3, with no critical dimension below 2.
Critical security, tenant-isolation, data-integrity and AI-tool-safety
defects must be fixed regardless of average.

## 6. Practical competency assessments

**Programming/CS:** write small programs without complete solutions;
trace unfamiliar code; choose data structures; explain practical
complexity; debug failing tests.

**Frontend:** build responsive semantic UI from a brief; accessible
forms and errors; API loading/empty/failure states; keyboard navigation;
Playwright user journeys.

**Database:** produce ERD and normalized schema; write joins/CTEs/window
functions/transactions; choose indexes; read EXPLAIN; demonstrate
isolation/race conditions; restore backup and explain recovery point.

**Backend:** typed API with validation/errors/pagination; auth and
server-side authorization; idempotent retryable operation;
unit/integration/contract tests; timeout/retry/cancellation explanation.

**Security:** STRIDE-style threat model; identify/fix OWASP risks;
tenant-isolation negative tests; safe secrets and least privilege;
explain payment sandbox/webhook verification.

**Distributed/production:** background job with retries/idempotency;
duplicate delivery and DLQ; logs/metrics/traces; load test and
bottleneck analysis; SLO/alert; backup/restore drill.

**Product/business:** problem statement and workflow; user stories and
testable acceptance criteria; prioritised backlog; outcome metrics;
trace requirements to code/tests.

**Data engineering:** ingest with data contract;
normalize/validate/deduplicate; idempotent replay and schema evolution;
lineage/freshness/quality; explain permission/deletion propagation to
indexes.

**ML:** define features/labels and valid split; baseline and metrics;
detect leakage/overfitting; error and threshold analysis; reproducible
report; serve model and measure inference.

**LLM/RAG/agents:** direct provider integration; structured output
validation and provider failure handling; least-privilege tool; RAG
citations and permission-aware retrieval; golden evaluation set;
prompt-injection defenses and human approval; quality/latency/cost
measurement.

**Model and adaptation engineering:** explain transformer/attention and
context-window limits; design a fair benchmark and detect contamination;
justify model selection; build a retrieval evaluation with labeled
queries; decide against or for fine-tuning using measured baselines;
evaluate a multimodal feature; measure serving latency/throughput/cost;
design gateway routing/fallback; and run a feedback-to-reassessment
loop.

Each of the 33 modules ends with one assessment gate (A-001–A-033).
Gates combine implementation, explanation and transfer evidence; they
are listed in `reference/DAY-MAP.csv` and summarized in
`ASSESSMENT-STRATEGY.md`.

## 7. Project rubric

  Dimension                                        Weight
  -------------------------------------------- ----------
  Problem understanding and requirements              10%
  Functional correctness and UX                       20%
  Architecture and data modeling                      15%
  Testing/debugging evidence                          15%
  Security and privacy                                15%
  Reliability, observability and performance          15%
  Documentation and communication                     10%
  **Total**                                      **100%**

90--100: strong production-minded work; risks explicit. 80--89:
competent with manageable gaps. 70--79: works but has important
weaknesses. Below 70: revise before claiming completion.

**Critical override:** severe data exposure, broken tenant isolation,
unsafe unbounded tool execution or data-integrity defect prevents a pass
until fixed.

## 8. Required portfolio evidence

By graduation, target: 1. At least 8 substantial documented projects. 2.
At least 3 deployed applications. 3. One full-stack business app with
requirements, acceptance criteria and tests. 4. One database/concurrency
project with reproducible correctness tests. 5. One multi-tenant app
with isolation/authorization evidence. 6. One data pipeline with
contracts, quality, lineage and replay. 7. One ML experiment with
dataset methodology, baseline and evaluation. 8. One RAG app with
citations, access control and retrieval evaluation. 9. One AI product
with tool safety, human escalation, cost and quality monitoring. 10. One
system design document with capacity/failure analysis. 11. One threat
model/security assessment. 12. One load-test report and operational
runbook. 13. One recovery drill report with RPO/RTO assumptions. 14. One
technical presentation defending trade-offs.

## 9. Capstone --- final 12 days

Choose a coherent product scenario: ERP/SaaS, e-commerce, booking,
document intelligence, AI support or another approved problem.

1.  Discover users/problem and define success metrics.
2.  Write requirements, stories and acceptance criteria.
3.  Design architecture, data model, API contract and threat model.
4.  Build core vertical slice.
5.  Add validation, auth/authz, tests and auditability.
6.  Add data/AI capability if relevant, with evaluation set.
7.  Add background work/realtime only when justified.
8.  Containerize and deploy through CI/CD.
9.  Add logs, metrics, traces, health checks and SLO.
10. Run security/load/failure tests and fix critical defects.
11. Complete docs, runbook, recovery notes and demo.
12. Defend choices and implement a small unseen change.

Defense questions: What business problem is solved? Which requirements
are tested? What are data invariants? What happens when a dependency
fails? What are major threats? How is AI quality/safety measured? What
are bottlenecks/costs? How is data restored? What changes first at 10×
usage?

## 10. Remediation and graduation

Below-gate learners receive targeted exercises and retests, not
automatic repetition of entire modules. Revisit important ideas after
roughly 1 day, 1 week, 1 month and before relevant project milestones.
Maintain an error log (symptom, root cause, fix, prevention, lesson) and
rebuild selected features from memory.

Course completion requires passing practical gates and presenting
portfolio evidence. Job readiness is a target competency, not a promise
of employment; outcomes also depend on communication, interviews, market
conditions and continued practice.

## 11. Mandatory assessment matrix for the added topics

All rows are required graduation evidence. A topic may be assessed inside an existing project milestone or a focused lab, but it must have a named artifact, test and pass result.

| Topic | Required evidence / practical task | Pass condition |
|---|---|---|
| Product discovery and requirements engineering | Interview/observation synthesis, problem statement, workflow, stories, acceptance criteria, NFRs, prioritized MVP and traceability matrix | A reviewer can trace user evidence → requirement → acceptance test → implemented behavior and metric. |
| Domain modeling and business rules | Glossary, domain model, state diagram, invariants and rule-focused tests | Invalid transitions and invariant violations are rejected; model terms match business language. |
| Accounting and financial fundamentals | Chart of accounts, balanced journal posting, reconciliation and precision tests in ledger simulator | Every posted journal balances; duplicate/retried posting is safe; no money is created/destroyed; decimal precision is justified. |
| Accessibility and inclusive design | Keyboard-only user journey, semantic/accessibility tree inspection, form-error and focus tests, contrast/reduced-motion review | Core flows work without a pointer; names/roles/states and errors are exposed; documented manual checks pass. |
| Internationalization/localization | Locale switch, translated strings, plural/date/number/currency tests and RTL layout test | No hard-coded user-facing strings in covered flows; locale-sensitive output is correct; layout remains usable in RTL. |
| Browser rendering and networking internals | Annotated render/request lifecycle and DevTools performance/network investigation | Correctly explains DOM/CSSOM/layout/paint/compositing and DNS/TCP/TLS/HTTP; identifies a measured bottleneck. |
| Data modeling and data governance | ERD/data contract, owner/steward, classification, quality rules, retention and lineage record | Data has an accountable owner, defined quality/permission rules and lifecycle; changes are traceable. |
| Privacy engineering | Data inventory, privacy threat model, minimization/access/retention/deletion implementation and verification | Sensitive data is not exposed in logs/traces; deletion/export/access controls are tested across derived stores where applicable. |
| API contract design | OpenAPI contract, error schema, compatibility/versioning policy and generated/client validation | Contract is reviewed before implementation; invalid requests and stable error behavior are tested. |
| Contract and consumer-driven testing | Consumer expectation and provider verification in CI, including a breaking-change exercise | Incompatible provider change fails before release; contract tests complement integration tests. |
| Feature flags | Targeted and percentage rollout, kill switch, audit record and rollback exercise | Flag behavior is server-authorized, observable, reversible and does not leave unsafe default behavior. |
| Software supply-chain security | CI dependency/secret scan, SBOM, image scan and artifact signing/verification evidence | Build artifacts are traceable; policy failures block release; remediation is documented. |
| Chaos engineering | Written hypothesis, isolated fault injection, telemetry, recovery report and remediation | Failure is contained; expected degradation/recovery is measured; abort criteria and cleanup are demonstrated. |
| FinOps/cloud cost optimization | Tagged cost report, budget/alert, unit cost per tenant/request/AI task and optimization comparison | Cost allocation is explainable; optimization is supported by measured cost and quality/latency impact. |
| Data engineering foundations | Re-runnable ingestion pipeline, contracts, validation, deduplication, lineage, freshness and replay report | Reruns are idempotent; bad rows are quarantined with reasons; lineage and quality are inspectable. |
| ML fundamentals and model evaluation | Baseline, valid split, metrics, leakage/error analysis and limitations report | Metric and split fit the task; leakage is checked; conclusions do not overclaim. |
| AI governance and risk assessment | Intended-use statement, risk register, misuse cases, accountable owner and release gates | High-impact risks have controls, owner, residual-risk decision and escalation path. |
| AI data provenance | Trace from output to model/prompt/config, source/document versions, permissions and evaluation record | A sampled output can be reconstructed and source authorization verified. |
| Model serving and inference optimization | Deployed inference endpoint, latency/throughput/memory benchmark and optimization comparison | Input validation and failure handling work; optimization has measured benefit without unacceptable quality loss. |
| Human-in-the-loop workflows | Approval queue, confidence/risk threshold, reviewer action, escalation and audit trail | Consequential action pauses for authorized review; rejection, timeout and escalation are tested. |
| MLOps fundamentals | Dataset/experiment version, registry entry, deployment, monitoring/drift signal and rollback | Model release is reproducible and can be monitored and rolled back. |
| Model Context Protocol (MCP) | MCP server/client integration exposing a bounded tool/resource; authorization and negative tests | Tool schemas validate; permissions are enforced server-side; untrusted arguments cannot exceed granted capability. |
| AI observability and tracing | Trace spanning request, model, retrieval and tool calls with latency/token/cost/error metadata | A failed or costly AI request can be diagnosed end-to-end without logging secrets or unnecessary PII. |
| AI red teaming | Prompt-injection, data-leakage, unsafe-tool and misuse test suite with findings | Critical cases are mitigated or explicitly blocked by release gate; residual risks and retests are recorded. |
| Data labeling and dataset quality | Annotation guide, sampled QA, disagreement analysis, versioned dataset and bias/coverage checks | Labels are operationally defined; quality is measured; dataset version and known limitations are documented. |
| Transformer and foundation-model fundamentals | Tokenizer walkthrough, attention/context-window exercise and model-limits report | Explains tokenization, attention and context limits; predictions about model behavior match observed results. |
| Model selection and benchmarking | Reproducible benchmark on a golden set, baseline comparison and contamination check | Selection is evidence-based; benchmarks are fair and contamination is addressed; trade-offs are explicit. |
| Fine-tuning and PEFT | Decision memo, PEFT/LoRA experiment, split discipline and regression evaluation | Baselines are established first; adaptation improves measured quality without regressions; rollback is defined. |
| Retrieval evaluation | Labeled query set, recall/faithfulness metrics and failure diagnosis | Retrieval quality is measured, not assumed; failures are classified and tied to fixes. |
| Early LLM evaluation | Golden cases and regression baseline established at first LLM integration | Quality/cost/latency are measured before feature refinement and re-run on change. |
| Multimodal engineering | Image/audio input feature with grounding and failure analysis | Modality handling is validated; cross-modal failures are identified and evaluated. |
| Inference optimization | Benchmark comparing baseline and optimized inference (batching/quantization) | Optimization shows measured benefit without unacceptable quality loss; cost is reported. |
| AI gateways and model routing | Provider adapter with routing, quotas, fallback and migration exercise | Failover works; cost/quota policy is enforced; routing decisions are observable. |
| Context and harness engineering | Harness design with context budget, tool state and recovery | Context limits are handled deliberately; harness behavior is tested, not implicit. |
| User feedback and continuous improvement | Feedback capture, triage, dataset update and re-evaluation cycle | Feedback is ethically sourced and triaged; updates are validated offline before rollout and re-monitored. |

## 12. Mandatory topic completion gate

Add a 0–4 score for each row above using the existing module-gate rubric. **Pass requires at least 3** for every mandatory topic, or a documented remediation/retest plan before graduation. A critical privacy, accounting-integrity, authorization, supply-chain or unsafe-AI-tool defect is an automatic hold regardless of average score. The assessment index must link each topic to its project/lab, artifact, test command and result.
