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
