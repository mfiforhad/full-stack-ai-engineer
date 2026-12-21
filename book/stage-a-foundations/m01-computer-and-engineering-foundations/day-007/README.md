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
