# A-001 — Foundations module gate

**Module:** M01 — Computer and engineering foundations  
**Days assessed:** DAY-001 through DAY-008  
**Status:** Authored draft; not human-reviewed or approved.

## Purpose

Demonstrate that a learner can work safely and reproducibly in a development environment before beginning programming logic. This is a practical gate, not a multiple-choice recall quiz.

## Candidate task

Starting from a clean checkout of a small provided project:

1. Explain the simplified path from source file to running process and predict the layer responsible for three file/input failures.
2. Repair a project-relative file path and document the working directory and permission assumptions.
3. Build a shell pipeline that filters and reports log errors, including exit-status behaviour.
4. Recreate the virtual environment from the committed setup and dependency snapshot.
5. Show a meaningful Git commit history, branch and merge, and recover a deleted file.
6. Debug a planted defect with a breakpoint and inspect the relevant values.
7. Demonstrate that a fake secret is detected and that no real credential is committed.

## Evidence to submit

- Execution trace and failure prediction table.
- Repaired project tree and path/permission notes.
- Pipeline script, output report and exit-code table.
- Setup instructions, interpreter version and clean rebuild log.
- Git graph, merge-resolution diff and recovery note.
- Debugging note showing reproduction, hypothesis, fix and regression test.
- Secret-scan output and repository status.

## Rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| Computer/process model | 10 | Separates storage, process, memory, CPU and OS responsibilities. |
| Paths and permissions | 10 | Resolves paths independently of launch directory and explains platform limits. |
| Shell and exit status | 15 | Correct pipeline, streams, redirection and failure status. |
| Reproducible setup | 20 | Clean environment rebuild succeeds from documented artifacts. |
| Git workflow | 15 | Coherent commits, branch, merge, conflict resolution and recovery. |
| Debugging | 15 | Reproduces and diagnoses the planted defect with evidence. |
| Secret hygiene | 15 | No real secret committed; fake secret detection demonstrated. |

**Pass rule:** at least 75/100 overall, with no zero in reproducible setup, Git workflow, debugging or secret hygiene. Any failed critical criterion requires remediation and a fresh retest with a different planted defect.

## Assessor guidance

Use a clean checkout. Do not award credit for screenshots without reproducible commands or files. Do not ask the learner to disclose a real credential. If a real secret is found, stop the exercise and follow the organization's revocation/rotation procedure.

## Review record

Reviewer: pending  
Review date: pending  
Technical verification: pending  
Pedagogical verification: pending
