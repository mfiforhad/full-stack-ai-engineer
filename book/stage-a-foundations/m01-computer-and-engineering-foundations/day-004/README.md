---
day_id: DAY-004
title: "Editors, environments and reproducible setup"
stage: A
module: 1
mandatory_disciplines: ["D-012"]
prerequisites: ["DAY-003"]
lesson_type: introduction
related_projects: []
practical_exercises: ["LAB-004"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Gives P-001 a reproducible environment before its money logic is written."
transfer_from: "Prior build: DAY-003"
transfer_to: "DAY-005 - Git as a safety net"
recall_prompts:
  - "What problem does a virtual environment solve?"
  - "Why is a floating version not reproducible?"
  - "How do you rebuild from a lockfile?"
integration_checkpoint: "Commit the lockfile and setup target; DAY-005 puts them under version control."
failure_experiment: "Install a floating version, show the resolved version changes over time, then restore the pinned lockfile."
---

# DAY-004 — Editors, environments and reproducible setup

## 1. Context — the problem

A program can work on one computer and fail on another because the Python interpreter or installed packages differ. An editor is where you change files; an interpreter is the program that runs Python code. A virtual environment isolates project packages. A dependency declaration records what the project needs, while a lock snapshot records the exact resolved versions used for a reproducible installation. This day creates the setup baseline before P-001's finance logic grows.

## 2. Measurable learning outcomes

- Create and activate an isolated virtual environment.
- Pin dependencies in a lock snapshot and reinstall from it.
- Explain why an unpinned install is not reproducible.

## 3. Prerequisites

- DAY-003: terminal, shell arguments and exit statuses.
- Python 3 installed and available as `python` (or use your platform's documented launcher).

## 4. Key vocabulary

| Term | Meaning | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| --- | --- | --- |
| Interpreter | Program that executes Python source. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Virtual environment | Project-local Python environment with isolated package installation. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Dependency | A package required by the project. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Pin | An exact version constraint, such as `package==1.2.3`. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |
| Lock snapshot | A record of the exact resolved package versions for an environment. | In this lesson, it identifies a specific input, operation or state that can be inspected and tested. |

## 5. First-principles explanation

The same Python source can behave differently if different interpreters or package versions are used. A virtual environment gives each project a separate package location and activation scripts that select its interpreter. It does not install a separate operating system or make all machine details identical. Reproducibility also depends on the Python version, platform, package index, build tools and native libraries. A requirements file with broad ranges is a dependency declaration; a frozen list of exact versions is a snapshot. Keep both the setup instructions and the snapshot under version control, then prove them by rebuilding from a clean folder.

A virtual environment selects a project-specific interpreter context and package directory, but it does not freeze the operating system or every native dependency. The editor may choose a different interpreter from the terminal, so compare the interpreter path in both places. A dependency pin records an intended version; a lock snapshot records a resolved set. Reproducibility is strongest when the Python version, package versions, installation command and platform assumptions are documented and a second clean environment proves the instructions.

A reliable explanation makes assumptions visible. Record the input shape, allowed range, units, expected output and failure conditions before changing the program. Keep the demonstration small enough to calculate by hand. Compare the observed value with the predicted value at each function boundary, not only at the final screen. If two designs appear equivalent, compare their behaviour with missing data, unusual values, repeated calls, different working directories and a clean environment. Prefer an explicit rule over a hidden default. A test name should describe the condition and expected result. A debugging note should preserve the command, environment, actual output, hypothesis, correction and regression check so another learner can reproduce the reasoning.## 6. Visual model

### Visual model

```mermaid
flowchart TD
    A[Clone project] --> B[Choose Python interpreter]
    B --> C[Create virtual environment]
    C --> D[Install pinned dependencies]
    D --> E[Run tests]
    E --> F[Record resolved versions]
    F --> G[Rebuild in a clean directory]
```

The sequence is: choose the interpreter, isolate packages, install the declared versions, test, record the resolution and repeat the setup elsewhere.

## 7. Small example

Run `python --version`, then `python -m venv .venv`. Activate with `source .venv/bin/activate` on POSIX shells or `.venv\\Scripts\\Activate.ps1` in PowerShell. Run `python -m pip --version` and `deactivate`. Compare the interpreter path before and after activation.



Run this tiny Python example:

```python
environment_name = "project-isolated"
print(environment_name)
```

Expected output:

```text
project-isolated
```
## 8. Five-hour learning plan

| Time | Work | Evidence |
|---|---|---|
| 45 min | Read and inspect interpreter paths. | Version/path note. |
| 90 min | Create and populate the environment. | Setup script and snapshot. |
| 75 min | Rebuild in a second directory. | Clean rebuild log. |
| 45 min | Compare installed versions and test. | Version diff and test output. |
| 30 min | Explain pin vs lock snapshot. | Recall answers. |
| 15 min | Commit setup files. | Git commit. |

## 9. Guided implementation

Run the reproducible setup target and lesson checks from this lesson directory:

```bash
make -f solution/Makefile setup
python -m unittest discover -s tests -v
```

1. Inspect `starter/environment_tools.py` and complete the two functions.
2. From the lesson root, run `make -f solution/Makefile setup` to create the virtual environment and install from the lock snapshot.
3. Check the interpreter and pip paths selected by the Makefile.
4. Capture the resolved packages with `python -m pip freeze --all > requirements.lock.txt`.
5. Create a second environment and install from that snapshot with `python -m pip install -r requirements.lock.txt`. Compare the result and record the commands in README.
6. Compare the package lists and run the tests. Record any platform-specific differences.


## 10. Independent challenge

Change a dependency pin in a disposable copy. Decide whether the code or dependency should change, then document the evidence behind the decision. Add a Makefile setup target and prove it works from a clean directory.

**Acceptance criteria**
- The Makefile setup target creates the virtual environment and installs from the committed lock snapshot.
- The interpreter and package versions are recorded.
- A second clean environment can be rebuilt from the same files.
- The README explains platform-specific activation and Make requirements.

## 11. Testing and debugging

Run `python -m unittest discover -s book/stage-a-foundations/m01-computer-and-engineering-foundations/day-004/tests -v`. Repeat setup from a clean directory. If a package cannot be installed, inspect the Python and pip paths before changing versions. Do not suppress errors to make setup appear successful.



Debugging routine: reproduce the failure, record the exact input and output, state a hypothesis, inspect the smallest relevant value, change one thing, and rerun normal, invalid and boundary tests.
## 12. Common mistakes

| Symptom | Cause | This makes behaviour harder to predict, reproduce or verify. | Fix |
| --- | --- | --- | --- |
| Package installs globally. | Environment is not active or wrong interpreter used. | This makes behaviour harder to predict, reproduce or verify. | Compare `python` and `pip` paths. |
| Setup differs on another machine. | Interpreter/platform details are missing. | This makes behaviour harder to predict, reproduce or verify. | Record versions and test a clean setup. |
| Lock file is hand-edited carelessly. | Resolved dependencies may become inconsistent. | This makes behaviour harder to predict, reproduce or verify. | Regenerate with the chosen package tool and rerun tests. |

## 13. Retrieval and explain-back

1. What does a virtual environment isolate?
2. Why is a floating version not reproducible?
3. What evidence proves a clean rebuild?

Explain the difference between a dependency declaration and a lock snapshot without using the word “same”.

## 14. Completion criteria

- [ ] Created and activated an environment.
- [ ] Recorded the interpreter and package versions.
- [ ] Rebuilt in a clean directory.
- [ ] Ran the tests and recorded results.
- [ ] Explained at least one limitation of a lock snapshot.
- [ ] Committed the setup artifacts.

## 15. Assessment evidence

A-001: submit the setup script, lock snapshot, clean-room rebuild log and a short explanation of version drift. This is daily preparation, not a human-approved module pass.



**Pass rule:** observable evidence passes when the submitted artifact runs, every stated acceptance criterion is demonstrated by a test or inspection, and the learner can explain the result and its boundary behaviour without copying the solution.
## 16. Project connection

Gives P-001 a reproducible environment before its money logic is written.
No project milestone is assigned to this day in the current day map.

## 17. References and verification

See [resources.md](resources.md). Version-specific package commands must be confirmed against the installed Python/pip version; independent review is pending.



| Reference | Runtime / snapshot | Verification note |
|---|---|---|
| [Official Python documentation](https://docs.python.org/) | Python 3.13.7 target baseline | Reference snapshot 2026-12-16; local execution and platform-specific commands must be confirmed before learner release. |

The reference baseline is not a claim that this draft has been independently tested. CI package execution and human review remain required.
## 18. Transfer to the Next Build

- **Build context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.
- **Project application:** Gives P-001 a reproducible environment before its money logic is written.
- **Transfer from:** Prior build: DAY-003
- **Transfer concept:** lockfile
- **Transfer reason:** DAY-005 commits the lockfile and treats environment changes as reviewable diffs.
- **Transfer to:** DAY-005 - Git as a safety net
- **Recall prompts:** What problem does a virtual environment solve? | Why is a floating version not reproducible? | How do you rebuild from a lockfile?
- **Integration checkpoint:** Commit the lockfile and setup target; DAY-005 puts them under version control.
- **Failure experiment:** Install a floating version, show the resolved version changes over time, then restore the pinned lockfile.

## 19. Git checkpoint

Suggested commit: `learn: complete DAY-004 reproducible setup`. Include setup scripts, lock snapshot and instructions; exclude `.venv/`.



Run: `git add README.md resources.md starter/ solution/ tests/ && git commit -m "learn: complete DAY-004"`.
## 20. Instructor solution

Compare your work with `solution/environment_tools.py`. The reference solution validates exact name==version lines; it is deliberately a small teaching check, not a complete requirements-file parser. Run the Makefile from the lesson root with `make -f solution/Makefile setup` and `make -f solution/Makefile test`. On Windows, use Git Bash or WSL with GNU Make installed.
