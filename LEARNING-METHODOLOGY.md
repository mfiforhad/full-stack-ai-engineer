# Learning Methodology

## 1. The central principle

Learn engineering by solving problems, building systems, testing
assumptions and improving working software.

The recurring cycle is:

**Problem → Learn → Build → Test → Break → Improve → Explain → Transfer**

Do not study a technology as a list of features detached from a real
need. Introduce a concept when it helps solve the current problem, then
revisit it later at greater depth. Every build ends by stating what it
transfers into the next build, so learning compounds instead of
resetting.

## 2. Who this course is designed for

The course assumes no professional programming background. It should be
understandable to a learner who is unfamiliar with terminals, Git,
mathematics, databases or web development.

Therefore: - Define unfamiliar words before relying on them. - Never
assume a command-line operation is obvious. - Explain what code does,
why it exists and what would happen without it. - Use small examples
before large applications. - Introduce abbreviations only after
explaining the full term. - Separate essential concepts from optional
advanced details. - Provide a route to recover when a learner gets
stuck.

Beginner-friendly does not mean technically shallow. It means building
the foundations carefully enough to support advanced work.

## 3. Five-hour study-day structure

A suggested five-hour session:

  ------------------------------------------------------------------------
                          Time Activity              Purpose
  ---------------------------- --------------------- ---------------------
                    45 minutes Problem and concept   Understand the task
                                                     and the idea that
                                                     solves it

                    90 minutes Guided implementation Build a small working
                                                     example with
                                                     explanation

                    75 minutes Independent challenge Apply the concept
                                                     without copying

                    45 minutes Testing and debugging Find edge cases,
                                                     inspect failures and
                                                     fix defects

                    30 minutes Notes and active      Explain the idea from
                               recall                memory

                    15 minutes Git checkpoint        Commit work and
                                                     record the next step

                   **5 hours** **Total**             
  ------------------------------------------------------------------------

The times are a guide, not a reason to rush. Difficult topics may
require more time and a second study session.

## 4. Weekly rhythm

Use a six-study-day cycle followed by a rest day:

-   Study days 1--5: new concepts and practical work.
-   Study day 6: integration, revision, code review, practical
    assessment and remediation.
-   Rest day: recover. Optional light reading is not a substitute for
    rest.

A review day should not become another content-heavy day. Its purpose is
to discover whether knowledge can be used independently.

## 5. How every lesson should teach

A strong lesson follows this sequence:

1.  **Context:** What real problem are we trying to solve?
2.  **Outcome:** What should the learner be able to do at the end?
3.  **Prerequisites:** What must already be understood?
4.  **Plain-language explanation:** Explain the concept without hiding
    behind jargon.
5.  **Concrete analogy or example:** Connect it to something familiar,
    while noting where the analogy stops being accurate.
6.  **Visual model:** Use a diagram, timeline, table or request/data
    flow where useful.
7.  **Small example:** Demonstrate the concept in isolation.
8.  **Guided implementation:** Build a meaningful feature step by step.
9.  **Independent challenge:** Change requirements or introduce an
    unfamiliar case.
10. **Tests and debugging:** Verify behavior, including failure and edge
    cases.
11. **Common mistakes:** Explain symptoms, causes and fixes.
12. **Explain-back:** Ask the learner to describe the concept in their
    own words.
13. **Completion criteria:** Define observable evidence of
    understanding.
14. **Transfer to the Next Build:** State what was built, which project
    milestone it feeds, the dependency it relies on (`transfer_from`),
    what it unlocks (`transfer_to`), recall prompts, an integration
    checkpoint and one deliberate failure experiment.
15. **Git checkpoint:** Save the work with a meaningful commit.

Do not provide a complete solution before the learner has had a genuine
opportunity to attempt the task. Solutions should be available for
review after the exercise, not used as a substitute for thinking.

## 6. Teach mathematics from first principles

Do not assume algebra, statistics or probability fluency.

Use this progression: - Begin with a practical question. - Use numbers,
objects, tables or a small simulation. - Explain the pattern in ordinary
language. - Introduce notation only after the learner understands the
idea. - Work through a simple example. - Ask the learner to solve a
similar problem. - Connect the math to engineering decisions.

Example: explain a taxi fare as a starting fee plus a cost for each
kilometre before introducing a linear equation. Teach probability with
repeated trials or simple counts before formal notation.

Math should be taught when it becomes useful: algorithm complexity,
percentages and rates, latency distributions, statistics, ML metrics,
embeddings and optimization. Advanced math should not become an
unnecessary gate before a learner can begin building useful AI
applications.

## 7. Teach just in time, then deepen

Introduce a concept at the first point where it solves a real problem,
and revisit it later with more demanding examples.

  -----------------------------------------------------------------------
  First encounter         Introduce now           Revisit later
  ----------------------- ----------------------- -----------------------
  First API               HTTP, JSON, status      API contracts,
                          codes, validation       versioning, caching

  First login             Password hashing,       OAuth/OIDC, threat
                          sessions, auth vs       modeling, identity
                          authorization           lifecycle

  First booking           Transactions,           MVCC, isolation, locks,
                          constraints,            deadlocks
                          idempotency             

  First slow query        Query plan and indexes  Planner statistics,
                                                  index trade-offs,
                                                  workload tuning

  First background job    Queue, retries and      Outbox/inbox, DLQ,
                          idempotency             delivery semantics

  First deployment        Environment variables,  CI/CD, Terraform,
                          containers, HTTPS       Kubernetes, SLOs

  First LLM call          Tokens, context,        Routing, evaluation,
                          provider errors and     governance and cost
                          structured output       controls

  First AI evaluation     Golden cases and a      Retrieval evaluation,
                          regression baseline     fine-tuning decisions
                                                  and release gates

  First foundation-model  Tokenization, context   Model selection,
  study                   windows, attention      fine-tuning and
                                                  multimodal work

  First RAG feature       Ingestion, chunking,    Hybrid search,
                          embeddings and          reranking, access
                          retrieval               control and retrieval
                                                  evaluation

  First tool-using AI     Schemas, validation and Bounded agents,
                          least privilege         context harness,
                                                  approval, red teaming
                                                  and incident response

  First served model      Latency, throughput and Gateways, routing,
                          cost measurement        production AI
                                                  operations

  First user feedback     Signal capture and      Dataset updates,
                          triage                  re-evaluation and
                                                  continuous improvement
  -----------------------------------------------------------------------

Do not teach a topic only once. Important concepts should appear in
several contexts with increasing complexity.

## 8. Build multiple projects, not one oversized project

Each project should have a clear learning purpose and a manageable
scope. The portfolio moves from small programs to full-stack business
products, database/concurrency systems, realtime applications, data
pipelines, ML services and AI products.

For each project, use three stages:

1.  **Learning version:** prove the core concept with the smallest
    useful implementation.
2.  **Engineering version:** add validation, data integrity, tests,
    security and maintainable structure.
3.  **Production-minded version:** add deployment, observability,
    performance, recovery and operational documentation where
    appropriate.

Do not add Kubernetes, microservices, agents or complex infrastructure
merely to make a project look advanced. Every added component must solve
a demonstrated problem.

## 9. Active recall and spaced revision

After learning a concept: - Close the lesson and explain it from
memory. - Rebuild a small example without looking. - Answer questions
that require comparison and reasoning. - Revisit it the next day, the
next week and about a month later. - Reuse it in a later project.

Keep a learning log with: - What I can now do. - What I can explain. -
What still confuses me. - The bug or mistake I encountered. - How I
diagnosed it. - What I will practise next.

Maintain an error log. A useful entry records the symptom, root cause,
fix, prevention and lesson learned.

## 10. Transfer to the Next Build

Each lesson carries machine-readable transfer metadata:
`build_context`, `project_application`, `transfer_from`, `transfer_to`,
`recall_prompts`, `integration_checkpoint` and `failure_experiment`.
Before marking a lesson complete, the learner:

1. States what was built and which project milestone it advances.
2. Names the earlier capability it depends on and checks it still works.
3. Answers the recall prompts without notes.
4. Runs the integration checkpoint (tests plus project connection).
5. Performs the failure experiment, records the observed failure and the
   fix.

A lesson with empty or generic transfer fields is incomplete.

## 11. Debugging is a core skill

Teach a repeatable debugging routine:

1.  Reproduce the problem.
2.  Read the complete error message.
3.  Identify the layer where the failure occurs.
4.  Reduce the problem to the smallest failing case.
5.  Form a hypothesis.
6.  Inspect evidence with logs, a debugger, tests or query plans.
7.  Change one thing at a time.
8.  Verify the fix and add a regression test.
9.  Record the root cause.

Do not teach learners to randomly change code until the error
disappears.

## 12. Use AI tools responsibly

AI assistants can explain, suggest tests and help investigate unfamiliar
errors, but they can also produce incorrect, insecure or outdated code.

Learners should: - Attempt the problem before requesting a full
solution. - Ask for hints or explanations before asking for finished
code. - Verify claims against tests and reliable documentation. -
Understand every line they submit. - Never paste secrets or private data
into unapproved services. - Treat generated code and tool output as
untrusted input. - Record significant AI assistance when a project or
assessment requires disclosure.

Assessments should include tasks that require independent reasoning and
small unseen changes.

## 13. Completion means demonstrated ability

A lesson or module is complete when the learner can implement the
required behavior, test normal and failure cases, explain the design and
identify important risks.

The assessment standard is defined in `ASSESSMENT-STRATEGY.md`. Calendar
progress alone is not evidence of competence.

## 14. Teaching the mandatory engineering disciplines

The existing Problem → Learn → Build → Test → Break → Improve → Explain cycle applies to every new topic. These disciplines are not lecture-only additions. Each must appear at the point where its prerequisite knowledge exists and recur in a later, more realistic project.

### Required teaching sequence

1. **Discover before building:** begin projects with user/stakeholder evidence, problem framing, workflows, assumptions, requirements, acceptance criteria and measurable outcomes.
2. **Model the business before coding rules:** create a glossary, domain model, state transitions and invariants. Validate rules with examples and counterexamples.
3. **Understand money before implementing money:** teach decimal precision, currency, chart of accounts, debit/credit and balanced journal posting before the ledger project.
4. **Understand the platform before optimizing it:** trace browser rendering and network requests before performance tuning; use DevTools evidence rather than guesswork.
5. **Design for people with different needs and locales:** accessibility is practiced from semantic HTML onward; localization starts with Unicode and locale-aware formatting, then expands to translation workflows and RTL.
6. **Treat data as governed assets:** every meaningful dataset identifies purpose, owner, classification, quality, permissions, lineage, retention and deletion behavior.
7. **Design contracts before independent integration:** define API schemas and compatibility rules, then test provider behavior against consumer expectations.
8. **Secure the path from source to deployment:** teach dependency hygiene early, then SBOM, artifact provenance, scanning, signing and verification in CI/CD.
9. **Release progressively:** implement flags, percentage rollout, telemetry-based promotion, kill switch and cleanup; flags do not replace authorization.
10. **Test failure deliberately and safely:** chaos exercises require a written hypothesis, isolated target, blast-radius limit, abort condition, telemetry and remediation.
11. **Make cost visible:** calculate unit costs and compare optimization choices against reliability, latency and quality.
12. **Operate data and models reproducibly:** version datasets, labels, experiments, prompts and models; evaluate before release and monitor after release.
13. **Govern AI actions and outputs:** use provenance, red teaming, tracing and human approval wherever risk or consequence warrants it.
14. **Teach MCP as a security boundary:** students validate schemas and authorize every tool operation; model-provided arguments and remote tool descriptions are untrusted.

### Lesson additions for these topics

For each applicable lesson, include:
- A real scenario and the stakeholder or system affected.
- Prerequisites and a dependency link.
- A diagram or concrete data/request/state example.
- An implementation, inspection or decision exercise.
- At least one invalid, adversarial, failure or edge case.
- Tests or observable evidence and a pass criterion.
- A short decision record explaining trade-offs and what would change at production scale.

### Inclusive and responsible teaching rules

- Provide keyboard-operable exercises and avoid relying on color alone.
- Use accessible documents, semantic examples and readable diagrams.
- Use synthetic or licensed data; do not require learners to disclose personal information.
- Present financial exercises as simulations, never as real banking or investment advice.
- Keep chaos tests isolated and authorized.
- Never expose real secrets, private prompts, personal data or customer records in AI traces or teaching fixtures.
- Treat automated scanners and model-generated judgments as evidence inputs, not final proof.
