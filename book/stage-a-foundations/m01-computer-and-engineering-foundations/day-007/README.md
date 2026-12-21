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

## 1. Context — the problem

A program may fail only in one terminal because its environment differs, or it may expose a credential by printing or committing it. Protects P-001 from committed credentials and makes its failures diagnosable.

## 2. Measurable learning outcomes

- Set a breakpoint and inspect process state step by step.
- Use environment variables for configuration without committing secrets.
- Scan a repository for accidental secrets.

## 3. Prerequisites

- DAY-001: complete the earlier lesson and retain its evidence.
- DAY-004: complete the earlier lesson and retain its evidence.
- A terminal, text editor and Python 3 are required.

## 4. Key vocabulary

| Term | Plain-language meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| debugger | debugger is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| breakpoint | breakpoint is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| stack frame | stack frame is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| environment variable | environment variable is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| secret | secret is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| secret scanning | secret scanning is a named idea used to describe one part of this task. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

Debugging is a repeatable investigation. First reproduce the failure. A breakpoint pauses execution at a chosen line so you can inspect the current values and the call stack. Step over a function to run it as one unit; step into it to inspect its internal work. Environment variables are configuration values supplied to a process by its environment. They keep credentials out of source files, but they are not a complete secret-management system: they can still leak through logs, process inspection, crash reports or misconfigured deployment settings. A secret scan searches tracked files for patterns that resemble credentials. The supplied teaching helper recognizes two deliberately limited example shapes and returns only line numbers and pattern names, never the token text. The sample pre-commit hook scans staged text files and blocks a detected match. It is not a substitute for a maintained scanner such as Gitleaks or an organization's secret-scanning service. Install the sample hook only in a disposable practice repository; copy it to .git/hooks/pre-commit and make it executable. A clean scan is useful evidence, not proof that no secret exists.

Do not treat a vague description as proof. Convert each idea into an observable input, action and result. When something fails, record the exact condition that produced the failure.

A debugger reveals program state at a point in time; it does not explain the cause by itself. Inspect local variables, function arguments and the call stack, then step through the smallest relevant section. Environment variables are inherited by child processes and may be visible to privileged local users or leak into logs. A scanner only recognizes patterns it has been taught to detect, so false negatives are possible. Use a maintained scanner in real projects, keep credentials out of logs, and rotate any genuine value that has been exposed.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Reproduce the bug] --> B[Set a breakpoint]
    B --> C[Inspect values and call stack]
    C --> D[Form a hypothesis]
    D --> E[Change one thing]
    E --> F[Run tests again]
    F --> G[Scan repository for secrets]
```

In plain language: Reproduce, pause, inspect, form a hypothesis, make one change, retest, then check that no credential was added to the repository.

## 7. Small example

Run naive_round(2.675) and observe the surprising result. Use a debugger breakpoint inside the function to inspect the input and return value. In a separate shell, set a harmless variable such as DEMO_MODE=1 and read it with os.environ.

```python
print(round(2.675, 2))
```

Expected output: 2.67. The value is a binary floating-point approximation, so this result may differ from the decimal expectation.



Run this tiny Python example:

```python
setting_present = False
print("missing configuration" if not setting_present else "ready")
```

Expected output:

```text
missing configuration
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

Debug the deliberately surprising rounding call in naive_round(2.675). Set a breakpoint, inspect the input and returned value, and explain why the observed 2.67 differs from a hand expectation of 2.68. Then run solution/scan_staged.py against a file containing a clearly fake token, copy solution/pre-commit to .git/hooks/pre-commit in a disposable repository, and confirm the hook blocks the fake token.

1. Read the starter and write down the expected inputs and outputs.
2. Implement one small behaviour at a time.
3. Run the tests after each behaviour.
4. Explain any failure before changing the code.
5. Compare with the separate solution only after your attempt.


## 10. Independent challenge

Diagnose a script that works in one terminal but fails in another because a required environment variable is absent. Add a safe missing-configuration message and prove the pre-commit hook rejects a fake credential without printing the token.

Acceptance criteria:
- The normal case works.
- Invalid and boundary cases are handled deliberately.
- At least one additional test is written by you.
- You can explain why the result is correct.

## 11. Testing and debugging

Reproduce the environment mismatch, confirm the fix in both shells, run the unit tests and scan a clean repository. Confirm the scan detects a deliberately fake token pattern.

Run:
```bash
python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-007/tests -v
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

1. What does a breakpoint let you inspect?
2. Why keep secrets out of the repository?
3. What does a secret scan look for?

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

Protects P-001 from committed credentials and makes its failures diagnosable.
No project milestone is assigned to this day in the current day map.

## 17. References and verification

See resources.md. Official references are listed there. This lesson has not yet received independent technical or pedagogical review.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Protects P-001 from committed credentials and makes its failures diagnosable.
- **Transfer from:** Prior build: DAY-001, DAY-004
- **Transfer concept:** secret scanning
- **Transfer reason:** DAY-008 assesses secret hygiene using the scan added here.
- **Transfer to:** DAY-008 - Module gate - foundations
- **Recall prompts:** What does a breakpoint let you inspect? | Why keep secrets out of the repository? | What does a secret scan look for?
- **Integration checkpoint:** Commit the fix and the scan hook; DAY-008 assesses debugging and secret hygiene.
- **Failure experiment:** Introduce a fake API key, let the scan catch it, and explain the difference between a secret in code and a secret in the environment.

## 19. Git checkpoint

Suggested commit: learn: complete DAY-007 debugging routines and safe secret handling. Include source, tests and evidence; exclude secrets and local environment files.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-007"`.
## 20. Instructor solution

The complete reference implementation is in solution/. It is one acceptable approach, not the only valid design.
