---
day_id: DAY-012
title: "Logical reasoning and invariants"
stage: A
module: 2
mandatory_disciplines: []
prerequisites: ["DAY-011"]
lesson_type: practice
related_projects: ["P-001","P-001:M-01"]
practical_exercises: ["LAB-012"]
assessment_ids: ["A-002"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01"
project_application: "Protects P-001 money logic with explicit invariants."
transfer_from: "Prior build: DAY-011"
transfer_to: "DAY-020 - Module gate - programming logic and mathematics"
recall_prompts:
  - "What is the difference between a precondition and a postcondition?"
  - "What is an invariant?"
  - "Which edge case breaks a typical balance invariant?"
integration_checkpoint: "Commit the contracts; DAY-020's gate reuses them as correctness criteria."
failure_experiment: "Allow a negative transfer amount and show the invariant that fails downstream."
---

# DAY-012 — Logical reasoning and invariants

## 1. Context — the problem

A function can return a plausible number while breaking an important rule, such as creating money or allowing a balance to become negative. Protects P-001 money logic with explicit invariants.

## 2. Measurable learning outcomes

- State preconditions and postconditions for a function.
- Identify an invariant that must hold before and after a call.
- Find the edge case that breaks an invariant.

## 3. Prerequisites

- DAY-011: complete the earlier lesson and retain its code and tests.
- Python 3, an editor and a terminal.

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| precondition | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| postcondition | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| invariant | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| edge case | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| assertion | A precise name for a part of the program or reasoning process. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

A precondition is something that must be true before a function runs. A postcondition is something that must be true after it finishes successfully. An invariant is a rule that must remain true across every valid state change. For a simple transfer between two non-negative balances, the amount must be positive, the sender must have enough funds, both resulting balances must remain non-negative, and the sum of the two balances must stay the same. These rules turn business expectations into checks. Assertions are useful for internal assumptions, but input validation should return a deliberate error rather than relying on an assertion that may be disabled.

Use the smallest example that demonstrates the rule. Write down the expected result before running it. A good design makes the rule visible in code and easy to test.



A precondition protects a function from invalid starting states. A postcondition describes what the caller may rely on after a successful return. An invariant is a rule that must remain true throughout a sequence of state changes. For a transfer, the total of sender and receiver balances is conserved, and neither balance becomes negative. Validate external input before performing a state transition. Use explicit exceptions for invalid user data; reserve assertions for internal conditions that should be impossible after validation. Test the rule itself, not only the example result.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Receive balances and amount] --> B{Amount positive?}
    B -->|No| X[Reject input]
    B -->|Yes| C{Sender has enough?}
    C -->|No| X
    C -->|Yes| D[Calculate new balances]
    D --> E{Non-negative and total preserved?}
    E -->|No| F[Raise invariant failure]
    E -->|Yes| G[Return new balances]
```

Text equivalent: Check the preconditions first, calculate new values, then verify the postconditions and the invariant before returning.

## 7. Small example

If the sender has 900 cents and the receiver has 100 cents, transferring 250 cents should produce 650 and 350. The total before and after is 1,000 cents. A transfer of -50 or 950 cents must be rejected.



Run this tiny Python example:

```python
before = 900 + 100
after = 650 + 350
print(before == after)
```

Expected output:

```text
True
```
## 8. Five-hour learning plan

| Time | Activity | Evidence |
|---|---|---|
| 45 min | Read, annotate vocabulary and run the example. | Prediction and notes. |
| 90 min | Complete the guided implementation. | Working functions. |
| 75 min | Solve the independent challenge. | Your own implementation. |
| 45 min | Run tests and investigate a failure. | Test log and fix note. |
| 30 min | Recall and explain without notes. | Written answers. |
| 15 min | Review the diff and commit. | Git checkpoint. |

## 9. Guided implementation

Run the lesson checks from this lesson directory:

```bash
python -m unittest discover -s tests -v
```


Annotate a transfer function with its precondition, postcondition and invariant. Add explicit validation and tests for each rule.

1. Read the starter and describe each function's input and output.
2. Implement the simplest function first.
3. Keep state local to the function unless the task explicitly requires shared state.
4. Run tests for ordinary and boundary inputs.
5. Compare your implementation with solution/ only after your attempt.

## 10. Independent challenge

Break one invariant on purpose, find the failing test, and decide whether the code or the stated invariant is wrong. Explain your decision.

Acceptance criteria:
- The result is correct for normal and boundary inputs.
- Invalid input produces a clear, deliberate result.
- The original input is not changed unless mutation is an explicit requirement.
- Add one test that is not already supplied.

## 11. Testing and debugging

Test a valid transfer, zero amount, negative amount, insufficient funds and a transfer that would create a negative balance. Confirm the total is preserved for every valid transfer.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/undefined/day-012/tests -v
```

When a test fails, reproduce it with the smallest input, inspect intermediate values, state a hypothesis and change one thing at a time.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Mistake | Why it fails | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Hidden shared state. | Results depend on earlier calls or test order. | This makes behaviour harder to predict, reproduce or verify. | Pass inputs explicitly and return results. |
| Unstated assumptions. | Callers cannot know which inputs are valid. | This makes behaviour harder to predict, reproduce or verify. | Write preconditions and postconditions. |
| Testing only one example. | Edge cases remain unexamined. | This makes behaviour harder to predict, reproduce or verify. | Add boundary and invalid-input tests. |

## 13. Retrieval and explain-back

1. What is the difference between a precondition and a postcondition?
2. What is an invariant?
3. Which edge case breaks a typical balance invariant?

Explain the diagram and show how one test proves the key rule.

## 14. Completion criteria

- [ ] I can explain the outcomes without copying.
- [ ] I completed the guided implementation.
- [ ] I attempted the independent challenge.
- [ ] I ran normal, boundary and invalid-input tests.
- [ ] I completed the failure experiment.
- [ ] I answered the recall prompts.
- [ ] I committed the code and evidence.

## 15. Assessment evidence

A-002: submit code, tests, a trace or contract table and an explain-back. Daily work is preparation, not a human-approved gate pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Protects P-001 money logic with explicit invariants.
Project ID(s): P-001
Milestone: P-001:M-01


## 17. References and verification

See resources.md. Record the Python version used. Independent technical and pedagogical review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M02; milestone P-001:M-01
- **Project application:** Protects P-001 money logic with explicit invariants.
- **Transfer from:** Prior build: DAY-011
- **Transfer concept:** invariant
- **Transfer reason:** DAY-020's gate grades correctness against the invariants defined here.
- **Transfer to:** DAY-020 - Module gate - programming logic and mathematics
- **Recall prompts:** What is the difference between a precondition and a postcondition? | What is an invariant? | Which edge case breaks a typical balance invariant?
- **Integration checkpoint:** Commit the contracts; DAY-020's gate reuses them as correctness criteria.
- **Failure experiment:** Allow a negative transfer amount and show the invariant that fails downstream.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-012 logical reasoning and invariants. Include code, tests and a short learning note.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-012"`.
## 20. Instructor solution

The reference implementation is in solution/. It demonstrates one acceptable design; compare the reasoning and test coverage, not only the final output.
