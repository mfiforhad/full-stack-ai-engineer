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
