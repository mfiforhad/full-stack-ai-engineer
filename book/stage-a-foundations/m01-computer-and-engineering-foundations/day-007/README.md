---
day_id: DAY-007
title: "Debugging routines and safe secret handling"
stage: A
module: 1
mandatory_disciplines: ["D-012"]
prerequisites: ["DAY-001","DAY-004"]
lesson_type: practice
related_projects: []
practical_exercises: ["LAB-007"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Protects P-001 from committed credentials and makes its failures diagnosable."
transfer_from: "Prior build: DAY-001, DAY-004"
transfer_to: "DAY-008 - Module gate - foundations"
recall_prompts:
  - "What does a breakpoint let you inspect?"
  - "Why keep secrets out of the repository?"
  - "What does a secret scan look for?"
integration_checkpoint: "Commit the fix and the scan hook; DAY-008 assesses debugging and secret hygiene."
failure_experiment: "Introduce a fake API key, let the scan catch it, and explain the difference between a secret in code and a secret in the environment."
---

# DAY-007 — Debugging routines and safe secret handling

## Debug by collecting evidence

Debugging is the process of finding why actual behaviour differs from expected behaviour. A reliable routine is: reproduce the problem, inspect the evidence, form one hypothesis, change one thing, and run a regression check. Guessing and changing many lines at once makes the cause harder to find.

## Outcomes

You will reproduce a defect, inspect values at a breakpoint, record a useful debugging note, and avoid exposing credentials in source code or logs.

## A repeatable debugging loop

```mermaid
flowchart TD
    A["Reproduce the problem"] --> B["Record input and actual output"]
    B --> C["Set a breakpoint or add a focused log"]
    C --> D["Inspect values and program state"]
    D --> E["State one testable hypothesis"]
    E --> F["Make the smallest correction"]
    F --> G["Run the failing case and regression tests"]
    G --> H{"Does the evidence support the fix?"}
    H -->|No| C
    H -->|Yes| I["Write the debugging note"]
```

## Guided build: inspect a defect

Open `starter/main.py`. Implement `summarize_debug_state` so it reports whether required configuration keys exist without returning their values. A debug report should say “API key: present”, not print the key itself.

Use a fake environment mapping in the tests. Never paste a real credential into a lesson, issue, terminal transcript or commit.

## Safe configuration

A secret is a value that should not be public, such as a password or API token. Keep it outside tracked source files. Environment variables are one way to provide configuration at runtime; they are not automatically a secure vault. Limit who can read process environments, avoid printing secret values, and use a dedicated secret manager in production systems.

A repository scanner can find some suspicious patterns, but it can miss encoded or split secrets and can flag harmless examples. Treat a scan as one layer of defence, not proof that no secret exists.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: missing configuration is reported without exposing a value; the defect is reproduced and fixed; the scan detects a fake token.
- The learner records the hypothesis and regression check.


Create a small program that needs a setting named `DEMO_API_KEY`. Supply a fake value through an environment variable. Make the program report only whether the setting exists. Add tests for missing and present values. Confirm the value never appears in program output.

## Failure experiment

Use the literal fake value `not-a-real-secret` in a temporary file and run the lesson scanner. Remove it and inspect Git status. If a real credential is ever committed, revoke or rotate it immediately; deleting the file does not remove the value from history.

## Deliverable and transfer

Complete LAB-007 with a breakpoint/debugging note, a redacted configuration report and a scan result. DAY-008 checks that you can reproduce and diagnose a problem without leaking credentials.

## Official references

- [Python debugger (pdb)](https://docs.python.org/3/library/pdb.html)
- [Python logging](https://docs.python.org/3/library/logging.html)
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Debugging routines and safe secret handling

Use a repeatable debugging routine and protect configuration values that should not be public. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Set a breakpoint and inspect process state step by step
- Use environment variables for configuration without committing secrets
- Scan a repository for accidental secrets

## Prerequisites

- Complete DAY-001, DAY-004 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| debugger | A tool for pausing and inspecting a running program. | A runtime inspection tool for stepping through execution and examining state. |
| breakpoint | A marked place where execution pauses. | A debugger instruction to suspend execution at a chosen location. |
| environment variable | A named setting supplied to a process. | A key-value configuration entry inherited from the process environment. |
| secret scanning | Checking files for exposed credentials. | Pattern- and entropy-based detection of potentially sensitive tokens in content and history. |

## First-principles explanation

Debugging begins when actual behaviour differs from expected behaviour. First reproduce the problem with a known input and record the command and output. A debugger can pause execution at a breakpoint so you can inspect variables and the call stack at that moment. Use the evidence to write one hypothesis about the cause, then make the smallest change that can test it. After the correction, rerun the original case and related regression tests. Configuration is another frequent source of failure: a program may work in one terminal because an environment variable is present and fail in another where it is absent. A secret such as an API token should not be placed in source code or printed in logs. Environment variables can supply runtime configuration, but access to process environments must still be controlled. Secret scanning helps find common patterns but cannot prove that a repository contains no secrets.


A debugger exposes the call stack, stack frames and local variables at a chosen point. Step over runs the current line; step into enters a called function; continue resumes execution until the next breakpoint. A traceback shows where an unhandled exception travelled. Reproduction and isolation reduce the input until the defect is understandable. Instrumentation and logs can help, but they must redact credentials and personal data. Least privilege limits who can read secrets; a vault or secret manager controls storage and access; rotation replaces a credential; revocation disables one that may be exposed. Scanners have false positives and false negatives, so review findings and never treat a clean scan as proof of safety.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Reproduce failure"] --> B["Pause and inspect state"]
    B --> C["Form one hypothesis"]
    C --> D["Make smallest fix"]
    D --> E["Run regression checks"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
settings = {"DEMO_TOKEN": "fake-value"}
print("DEMO_TOKEN" in settings)
# Expected output:
# True
```

**Expected output**

```text
True
```

## Learning plan

| Time | Activity | Evidence |
|---|---|---|
| 30 min | Recall prerequisites and read the lesson | Three written predictions |
| 60 min | Work through the small example | Command and observed output |
| 90 min | Complete the guided implementation | Working code or documented workflow |
| 90 min | Attempt the independent challenge | Tests and acceptance evidence |
| 30 min | Review mistakes and explain the result | Short learning note |

## Guided implementation

1. Run the failing example and record the exact output.
2. Set a breakpoint and inspect the relevant value.
3. Apply one fix and rerun the original case plus a regression test.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: missing configuration is reported without exposing a value; the defect is reproduced and fixed; the scan detects a fake token.
- The learner records the hypothesis and regression check.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- What does a breakpoint let you inspect?
- What makes a debugging hypothesis testable?
- Why should a secret never appear in logs?

## Completion criteria

- [ ] I can explain the main idea without reading the lesson aloud.
- [ ] I completed the guided implementation and ran its command.
- [ ] I attempted the independent challenge and met its acceptance criteria.
- [ ] I tested normal, invalid and boundary cases.
- [ ] I recorded one failure, my hypothesis, the correction and the regression result.

## Assessment evidence

**Assessment package:** A-001


**Pass rule:** the learner must provide observable artifacts for every listed outcome, and all required tests for normal, invalid and boundary cases must pass. A screenshot or a copied solution alone is not sufficient. The assessor may change the input and ask the learner to explain the result.

## Project connection

This foundation supports P-001 (Personal Finance Manager): Protects P-001 from committed credentials and makes its failures diagnosable. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Protects P-001 from committed credentials and makes its failures diagnosable.

**transfer_from:** Prior build: DAY-001, DAY-004

**transfer_to:** DAY-008 - Module gate - foundations

**recall_prompts:**
- What does a breakpoint let you inspect?
- Why keep secrets out of the repository?
- What does a secret scan look for?

**integration_checkpoint:** Commit the fix and the scan hook; DAY-008 assesses debugging and secret hygiene.

**failure_experiment:** Introduce a fake API key, let the scan catch it, and explain the difference between a secret in code and a secret in the environment.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-007 practice"
```
