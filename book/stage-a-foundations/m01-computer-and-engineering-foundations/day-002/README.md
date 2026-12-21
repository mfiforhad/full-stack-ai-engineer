---
day_id: DAY-002
title: "Files, paths and permissions"
stage: A
module: 1
mandatory_disciplines: []
prerequisites: ["DAY-001"]
lesson_type: practice
related_projects: []
practical_exercises: ["LAB-002"]
assessment_ids: ["A-001"]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "Module M01 (Foundations and problem understanding) - no project milestone assigned."
project_application: "Keeps P-001 ledger files discoverable and protected as the project tree grows."
transfer_from: "Prior build: DAY-001"
transfer_to: "DAY-004 - Editors, environments and reproducible setup"
recall_prompts:
  - "Why does a relative path break when the working directory changes?"
  - "What does the execute bit mean on a directory?"
  - "How do you see a hidden file?"
integration_checkpoint: "Commit the repaired tree and table; DAY-004 setup will reuse these path rules."
failure_experiment: "Remove the execute bit from a directory and explain the permission-denied result before restoring it."
---

# DAY-002 — Files, paths and permissions

## Why this matters

Programs often fail because they look in the wrong folder or cannot access a file. A path is an address, not the file itself. A relative path is interpreted from the process's current working directory, which may be different from the folder containing your Python file.

## Learning outcomes

You will be able to:
- Tell an absolute path from a relative path.
- Resolve a user-supplied path from a known project folder.
- Explain hidden files and the basic purpose of read, write and execute permissions.
- Prevent a path from escaping a project folder when that is not allowed.

## Understand the working directory

Suppose your project looks like this:

```text
finance-project/
  data/
    transactions.csv
  src/
    report.py
```

If the process starts in `finance-project`, the relative path `data/transactions.csv` points to the data file. If it starts in `finance-project/src`, that same text points somewhere else.

```mermaid
flowchart TD
    A["Process starts"] --> B["Read current working directory"]
    B --> C["Join directory with relative path"]
    C --> D{"Does the resolved path stay inside the project?"}
    D -->|Yes| E["Use the resolved path"]
    D -->|No| F["Reject the path"]
```

An absolute path begins at the filesystem root (for example, `C:\\Users\\you\\project\\data.csv` on Windows or `/home/you/project/data.csv` on Linux). Avoid hard-coding your own absolute path into shared code.

## Guided build

Open `starter/main.py`. Complete `resolve_project_path(project_root, requested_path)` so it:
1. Resolves the project root to an absolute path.
2. Resolves the requested path relative to that root (unless it is already absolute).
3. Checks whether the result is the root itself or a child of the root.
4. Raises `ValueError` if the path escapes the project.

Run the tests against the reference implementation:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

PowerShell equivalent:

```powershell
$env:PYTHONPATH = "solution"
python -m unittest discover -s tests -v
```

## Permissions and hidden files

- **Read** permission allows reading file contents.
- **Write** permission allows changing a file.
- **Execute** on a file commonly allows running it as a program on Unix-like systems.
- **Execute** on a directory commonly means permission to traverse/search that directory.
- A leading dot marks a hidden file on many Unix-like systems (for example, `.env`). Windows uses different hidden-file attributes.

Use `ls -la` on Linux/macOS or `Get-ChildItem -Force` in PowerShell to include hidden entries. Permission commands differ by OS; do not copy a Unix `chmod` command into PowerShell and assume it has the same effect.

## Independent challenge

Repair a script that works only when launched from its own directory. Make its data location explicit and project-relative. Then try a path such as `../outside.txt`; it must be rejected. Explain why the check matters before a program reads or writes files.

## Test and failure experiment

Test a normal relative path, an absolute path inside the project, a missing file path, and a path that tries to escape with `..`. Path resolution and file existence are separate questions: this function resolves and confines a path; it does not promise that the file exists or that permissions allow access.

## Deliverable and transfer

Complete LAB-002 and record the working directory, requested path, resolved path and result for each test. DAY-004 will use the same project-relative discipline when setting up a reproducible environment.

## Official references

- [Python `pathlib`](https://docs.python.org/3/library/pathlib.html)
- [Python `os` path operations](https://docs.python.org/3/library/os.path.html)
- [Microsoft: File and folder permissions](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control)

**Review state:** drafted; technical and pedagogical review still required.
