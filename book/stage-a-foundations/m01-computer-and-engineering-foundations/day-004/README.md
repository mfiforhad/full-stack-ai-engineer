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

## Why this matters

A program can work on one computer and fail on another because the computers use different Python versions or installed packages. A virtual environment gives a project its own package-installation area. A pinned dependency file records exact package versions so another person can recreate the same dependency set.

## Learning outcomes

You will be able to:
- Create and activate a project virtual environment.
- Explain why a virtual environment does not install a separate Python interpreter.
- Identify floating versus pinned dependency declarations.
- Rebuild an environment from a pinned dependency file.

## Create the environment

From the project root:

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip --version
```

**macOS / Linux / Git Bash**

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

The environment contains its own package installation location. Activation changes which environment executables your shell finds first. If activation is unavailable, you can call the environment's Python executable directly.

## Dependency pins

A floating requirement such as `requests>=2` permits multiple versions. An exact pin such as `requests==2.32.3` asks the installer for that specific version. Pins improve repeatability, but they do not by themselves guarantee that every operating system, Python version or platform will resolve identical transitive dependencies. A production lock file should record the full resolved dependency graph and hashes using a suitable tool.

```mermaid
flowchart TD
    A["Read dependency declarations"] --> B["Create isolated environment"]
    B --> C["Install declared versions"]
    C --> D["Run tests"]
    D --> E{"Same result on clean rebuild?"}
    E -->|Yes| F["Record setup evidence"]
    E -->|No| G["Inspect version and platform differences"]
```

## Guided build

Open `starter/main.py`. Complete `unpinned_requirements` so it returns dependency lines that do not specify an exact `==` version. Comments and blank lines should be ignored. Complete `validate_pins` so it reports those lines instead of silently accepting them.

Run the tests:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

Then create `requirements.txt` for your own small project. This lesson's code uses only the Python standard library, so it does not need third-party runtime dependencies.

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: active dependencies are pinned; a clean environment rebuild completes; the interpreter and package snapshot are recorded.
- The learner explains which platform details a dependency file does not capture.


Create a fresh environment in a second folder. Install from your dependency file, run the same tests, and record:
- Operating system and Python version.
- Exact setup commands.
- Dependency file contents.
- Test command and result.

Do not commit the `.venv` directory. Add it to `.gitignore`.

## Failure experiment

Temporarily add an unpinned dependency declaration to a copy of your requirements file. Run the checker and explain why the result is less reproducible. Restore the original file after the experiment.

## Deliverable and transfer

Complete LAB-004 with a setup script, dependency declaration, `.gitignore` and clean rebuild log. DAY-005 will place these setup files under version control so changes can be reviewed.

## Official references

- [Python `venv`](https://docs.python.org/3/library/venv.html)
- [Python Packaging User Guide: Installing packages](https://packaging.python.org/en/latest/tutorials/installing-packages/)
- [pip: Requirements file format](https://pip.pypa.io/en/stable/reference/requirements-file-format/)

**Review state:** drafted; technical and pedagogical review still required.


## Context — the problem

**Canonical day-map title:** Editors, environments and reproducible setup

Prepare a Python project so another learner can recreate its interpreter and dependency setup. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Create and activate an isolated virtual environment
- Pin dependencies in a lockfile and reinstall from it
- Explain why an unpinned install is not reproducible

## Prerequisites

- Complete DAY-003 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| editor | A tool used to create and change text files. | A text-editing application used to author source and configuration. |
| virtual environment | A project-specific place for Python packages. | An isolated Python installation context with its own site-packages and executables. |
| dependency | A package or tool that another program needs. | An external component required for an application to run or build. |
| lockfile | A record of exact dependency choices. | A machine-readable resolved dependency graph, often including hashes and platform metadata. |

## First-principles explanation

A Python project depends on an interpreter and may depend on third-party packages. Installing every package globally can cause projects to interfere with one another. A virtual environment gives a project an isolated package installation location and scripts that use the selected interpreter. It does not create a completely separate operating system or necessarily install a new Python version. Dependency declarations describe which packages are needed. A floating range allows more than one version; an exact pin asks for a particular version. A full lockfile usually records the resolved dependency graph and may include hashes and environment markers. A requirements file with only direct pins may still leave transitive versions or platform differences unresolved. Reproducible setup therefore requires a documented interpreter, dependency snapshot, clean installation command and test run.


A virtual environment changes where Python looks for installed packages and which executable a shell finds first. The interpreter itself is selected when the environment is created. A package installer resolves direct requirements and their transitive dependencies, then installs distributions such as wheels or source archives. Platform tags and Python compatibility influence which distribution can be used. A robust lock captures resolved versions and may include hashes so downloaded artifacts can be checked. Environment markers can select dependencies for different platforms. The setup instructions should record the interpreter, installer, dependency snapshot and test command; activation alone is not proof that the environment is reproducible.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Read dependencies"] --> B["Create virtual environment"]
    B --> C["Install pinned versions"]
    C --> D["Run tests"]
    D --> E["Record rebuild evidence"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
def is_exact_pin(text):
    return text.count("==") == 1 and bool(text.split("==", 1)[1].strip())
print(is_exact_pin("demo==1.2"))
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

1. Create and activate a virtual environment.
2. Inspect the interpreter and package list.
3. Rebuild in a clean folder and compare the recorded versions.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: active dependencies are pinned; a clean environment rebuild completes; the interpreter and package snapshot are recorded.
- The learner explains which platform details a dependency file does not capture.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- What does a virtual environment isolate?
- What is the difference between a range and an exact pin?
- Why may a requirements file not fully lock dependencies?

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

This foundation supports P-001 (Personal Finance Manager): Gives P-001 a reproducible environment before its money logic is written. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Gives P-001 a reproducible environment before its money logic is written.

**transfer_from:** Prior build: DAY-003

**transfer_to:** DAY-005 - Git as a safety net

**recall_prompts:**
- What problem does a virtual environment solve?
- Why is a floating version not reproducible?
- How do you rebuild from a lockfile?

**integration_checkpoint:** Commit the lockfile and setup target; DAY-005 puts them under version control.

**failure_experiment:** Install a floating version, show the resolved version changes over time, then restore the pinned lockfile.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-004 practice"
```
