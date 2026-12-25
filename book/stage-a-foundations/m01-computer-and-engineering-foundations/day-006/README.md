---
day_id: DAY-006
title: "Lightweight problem framing and acceptance criteria"
stage: A
module: 1
mandatory_disciplines: []
prerequisites: ["DAY-005"]
lesson_type: introduction
related_projects: []
practical_exercises: ["LAB-006"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Gives P-001 a testable feature brief before implementation."
transfer_from: "Prior build: DAY-005"
transfer_to: "DAY-008 - Module gate - foundations"
recall_prompts:
  - "What makes an acceptance criterion testable?"
  - "Why state out-of-scope items?"
  - "How does a problem statement differ from a solution?"
integration_checkpoint: "Commit the brief; DAY-008's gate checks the definition of done against it."
failure_experiment: "Accept a vague criterion (works well) and show the ambiguity it creates during testing."
---

# DAY-006 — Lightweight problem framing and acceptance criteria

## Start with the problem, not the code

“Make the budget app better” is not a useful instruction. It does not say who has a problem, what they are trying to do, or how anyone will know the change worked. A short problem brief gives a developer and a tester the same target.

## Outcomes

You will turn a vague request into a problem statement, write observable acceptance criteria, and name what is outside the task.

## Three parts of a small brief

1. **User and situation:** who is trying to do what?
2. **Problem and impact:** what is difficult or impossible today?
3. **Desired outcome:** what should become possible, without prescribing an unnecessary implementation?

Example: “A person tracking monthly spending cannot tell which category is over budget. They need a category total for a selected month so they can decide where to adjust spending.”

An acceptance criterion describes behaviour that can be observed. A good criterion names a starting condition, an action and an expected result.

```mermaid
flowchart TD
    A["Vague request"] --> B["Identify user and situation"]
    B --> C["Describe problem and impact"]
    C --> D["Write observable acceptance criteria"]
    D --> E["Name exclusions"]
    E --> F["Create a matching test for each criterion"]
```

## Guided build

Open `starter/main.py`. Complete the `Criterion` data model and `validate_criterion`. Each criterion must include a non-empty Given, When and Then statement. Reject vague phrases such as “works well”, “fast” or “user-friendly” unless the brief defines a measurable threshold.

Run the solution tests:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: every criterion has an observable input/output example; at least two exclusions are explicit.
- A peer can interpret the brief without asking what “better” means.


Write a brief for adding one transaction to P-001. Include:
- One sentence describing the user problem.
- Three acceptance criteria with observable outcomes.
- At least two explicit out-of-scope items.
- One test case for every criterion.

Ask a peer to interpret the brief without asking you questions. If they can reasonably implement a different behaviour, clarify the criterion.

## Common mistake

“System should be easy to use” is an opinion, not a test. Replace it with observable behaviour, such as “When the description is blank, the form shows a message and does not save the transaction.” The exact user interface can be designed later.

## Failure experiment and deliverable

Take one vague criterion and ask two people what it means. Record their different interpretations, then rewrite it so both expect the same observable result. Complete LAB-006 and commit the brief. DAY-008 will use the definition of done as part of the foundations gate.

## Official references

- [Agile Alliance: Acceptance criteria](https://www.agilealliance.org/glossary/acceptance-criteria/)
- [Atlassian: User stories and acceptance criteria](https://www.atlassian.com/agile/project-management/user-stories)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Lightweight problem framing and acceptance criteria

Turn a vague request into a small problem brief that another person can test. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Turn a vague task into a testable problem statement
- Write acceptance criteria that a test can check
- State what is explicitly out of scope

## Prerequisites

- Complete DAY-005 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| problem statement | A short description of a user problem and its impact. | A bounded statement of actor, context, unmet need and desired outcome. |
| acceptance criterion | A condition that shows a feature behaves as required. | A testable statement of observable system behaviour. |
| scope | The boundary of work included in a task. | The explicit set of outcomes, constraints and exclusions for a change. |
| definition of done | The checks required before work is accepted. | A shared completion standard expressed as verifiable criteria. |

## First-principles explanation

A problem statement describes a need before choosing a solution. It identifies who is affected, the situation, the difficulty and the outcome that would help. Acceptance criteria translate that outcome into observable behaviour that a person can check. A criterion should be specific enough that two people can agree whether it passed. “Make the app better” is not testable because it does not define a result. “When a signed-in user submits a blank description, the transaction is not saved and a validation message appears” is testable because it identifies a condition and expected behaviour. Scope states what the task includes and excludes. Explicit exclusions prevent a small task from silently growing into a large one. A definition of done collects the checks that must pass before the work is accepted. Each acceptance criterion should have at least one example or test that demonstrates it.


A useful brief names the stakeholder, the actor and the workflow where the problem occurs. It separates the user's pain point from the proposed solution and states the outcome that would improve the situation. Acceptance criteria provide a test oracle: an observable result that lets a reviewer decide pass or fail. Good criteria cover the normal path, an invalid path and an important boundary. Assumptions and constraints make hidden decisions visible; exclusions protect the task from scope creep. Traceability connects each criterion to an example, a test and later assessment evidence. Non-functional needs such as response time or accessibility must also be measurable rather than described with vague adjectives.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Describe user problem"] --> B["Write measurable criteria"]
    B --> C["Name exclusions"]
    C --> D["Create a test per criterion"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
criteria = ["When input is blank, show an error."]
print(bool(criteria[0].strip()))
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

1. Write a one-sentence problem statement.
2. Create three Given/When/Then criteria.
3. Write one concrete test and one explicit exclusion for each relevant behaviour.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: every criterion has an observable input/output example; at least two exclusions are explicit.
- A peer can interpret the brief without asking what “better” means.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- What makes an acceptance criterion observable?
- Why should a brief state exclusions?
- How is a problem statement different from an implementation plan?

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

This foundation supports P-001 (Personal Finance Manager): Gives P-001 a testable feature brief before implementation. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Gives P-001 a testable feature brief before implementation.

**transfer_from:** Prior build: DAY-005

**transfer_to:** DAY-008 - Module gate - foundations

**recall_prompts:**
- What makes an acceptance criterion testable?
- Why state out-of-scope items?
- How does a problem statement differ from a solution?

**integration_checkpoint:** Commit the brief; DAY-008's gate checks the definition of done against it.

**failure_experiment:** Accept a vague criterion (works well) and show the ambiguity it creates during testing.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-006 practice"
```
