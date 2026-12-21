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

## 1. Context — the problem

A request such as “make the budget app better” does not tell an engineer what to build or how to know it works. Gives P-001 a testable feature brief before implementation.

## 2. Measurable learning outcomes

- Turn a vague task into a testable problem statement.
- Write acceptance criteria that a test can check.
- State what is explicitly out of scope.

## 3. Prerequisites

- DAY-005: complete the earlier lesson and retain its evidence.
- A terminal, text editor and Python 3 are required.

## 4. Key vocabulary

| Term | Plain-language meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| problem statement | problem statement is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| acceptance criterion | acceptance criterion is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| scope | scope is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| definition of done | definition of done is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A problem statement describes the user, the situation and the problem without deciding the implementation too early. An acceptance criterion describes an observable condition that must be true for the work to be accepted. A useful criterion names the relevant input or situation and the expected result. “The report is fast” is vague because it gives no workload or time limit. “For a file with up to 10,000 rows, the report finishes within two seconds on the documented test machine” is measurable. Scope says what the task includes and excludes. Out-of-scope statements protect a small task from quietly becoming a different project.

Do not treat a vague description as proof. Convert each idea into an observable input, action and result. When something fails, record the exact condition that produced the failure.

A problem statement should describe a real user and a specific situation without prematurely prescribing a database, screen or framework. Acceptance criteria should be observable from outside the implementation: a person can provide an input, perform an action and inspect a result. Good criteria avoid words such as “better” unless a measurable comparison is defined. Scope exclusions matter because they stop a small exercise from silently expanding into import, analytics, authentication and deployment work. A traceable brief links each criterion to a test or evidence item.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Vague request] --> B[Identify user and problem]
    B --> C[Write problem statement]
    C --> D[Define observable acceptance criteria]
    D --> E[Name exclusions]
    E --> F[Create matching test cases]
```

In plain language: Start with the user's problem, write measurable conditions, state what is excluded, then create a test for each condition.

## 7. Small example

Vague request: “make adding transactions better.” Measurable criterion: “When the user submits a positive amount and a non-empty description, the program stores one transaction and reports its identifier.” Out of scope: importing bank statements.



Run this tiny Python example:

```python
criterion = "For 10 rows, return 10 results."
print("10 rows" in criterion)
```

Expected output:

```text
True
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read the explanation and run the small example. | Prediction and observation. |
| 90 min | Complete the guided implementation. | Working code and notes. |
| 75 min | Attempt the independent challenge. | Your own solution and acceptance checks. |
| 45 min | Test normal, invalid and boundary cases. | Test output and defect note. |
| 30 min | Recall and explain the model without notes. | Written answers. |
| 15 min | Review the diff and commit. | Focused Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```

Rewrite the vague request “make the budget app better” as a problem statement, three measurable acceptance criteria and an explicit out-of-scope list. Use the starter helper to flag vague words.

1. Read the starter and write down the expected inputs and outputs.
2. Implement one small behaviour at a time.
3. Run the tests after each behaviour.
4. Explain any failure before changing the code.
5. Compare with the separate solution only after your attempt.


## 10. Independent challenge

Review a peer brief and mark every criterion that cannot be tested. Rewrite it so two people would expect the same observable result.

Acceptance criteria:
- The normal case works.
- Invalid and boundary cases are handled deliberately.
- At least one additional test is written by you.
- You can explain why the result is correct.

## 11. Testing and debugging

Check every criterion against a concrete input/output example. Reject a criterion that admits two different interpretations. Include one invalid input and one explicit exclusion.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-006/tests -v
```

Reproduce a failing case with the smallest input, inspect the actual value and error, state a hypothesis, change one thing, then rerun all tests.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Better approach |
| --- | --- | --- | --- |
| Using vague words as requirements. | Two people can interpret them differently. | This makes behaviour harder to predict, reproduce or verify. | State measurable inputs and outcomes. |
| Guessing at a failure. | The actual cause remains unknown. | This makes behaviour harder to predict, reproduce or verify. | Reproduce, inspect, hypothesize and retest. |
| Treating a passing script as proof of completeness. | Important cases may not have been tested. | This makes behaviour harder to predict, reproduce or verify. | Match tests to each acceptance criterion. |

## 13. Retrieval and explain-back

1. What makes an acceptance criterion testable?
2. Why state what is out of scope?
3. How does a problem statement differ from a solution?

Explain the diagram to a beginner and give one example that the diagram does not cover.

## 14. Completion criteria

- [ ] I can explain the learning outcomes in my own words.
- [ ] I completed the guided implementation.
- [ ] I attempted the independent challenge.
- [ ] I ran normal, invalid and boundary tests.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed the evidence.

## 15. Assessment evidence

A-001: submit the artifact, test output and explain-back. Daily evidence prepares for the module gate; it is not a human-approved pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Gives P-001 a testable feature brief before implementation.
No project milestone is assigned to this day in the current day map.

## 17. References and verification

See resources.md. Official references are listed there. This lesson has not yet received independent technical or pedagogical review.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Gives P-001 a testable feature brief before implementation.
- **Transfer from:** Prior build: DAY-005
- **Transfer concept:** definition of done
- **Transfer reason:** DAY-008's module gate grades against an explicit definition of done.
- **Transfer to:** DAY-008 - Module gate - foundations
- **Recall prompts:** What makes an acceptance criterion testable? | Why state out-of-scope items? | How does a problem statement differ from a solution?
- **Integration checkpoint:** Commit the brief; DAY-008's gate checks the definition of done against it.
- **Failure experiment:** Accept a vague criterion (works well) and show the ambiguity it creates during testing.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-006 lightweight problem framing and acceptance criteria. Include source, tests and evidence; exclude secrets and local environment files.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-006"`.
## 20. Instructor solution

The complete reference implementation is in solution/. It is one acceptable approach, not the only valid design.
