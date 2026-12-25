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

**Acceptance criteria**

- Acceptance criteria: relative paths resolve from the project root; hidden files are discoverable; permission bits are reported without claiming Windows ACL equivalence.
- The learner explains a permission-denied result and restores the original permission.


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


## Context — the problem

**Canonical day-map title:** Files, paths and permissions

Find files reliably from different starting folders and understand the access rules that can allow or deny an operation. This lesson is part of the sequenced foundation stage. Use the prerequisite work already completed; do not skip the small observations and jump straight to the reference solution.

## Measurable learning outcomes

- Resolve absolute and relative paths and explain why relative paths break when the working directory changes
- Read and change file permissions deliberately
- Find hidden files and explain why a tool may not see them

## Prerequisites

- Complete DAY-001 before beginning this lesson. You need Python 3 and a terminal. Use PowerShell on Windows for general commands; use Git Bash or WSL only where the exercise explicitly requires Bash.

## Key vocabulary

| Term | Plain-language meaning | Precise meaning |
|---|---|---|
| absolute path | A path that starts at the filesystem root. | A fully qualified filesystem location independent of the working directory. |
| relative path | A path interpreted from a starting folder. | A filesystem location resolved against the process working directory or another base. |
| file permission | A rule controlling access to a file or folder. | Filesystem access rights such as read, write and execute/search. |
| hidden file | A file a normal listing may not show. | A platform-specific hidden attribute or naming convention, often a leading dot. |

## First-principles explanation

A filesystem stores files inside folders, and a path names a location in that structure. An absolute path starts from the filesystem root; a relative path needs a starting folder. For a running program, that starting folder is often the current working directory, which is set by the shell or launcher. It is not automatically the folder containing the Python file. Permissions determine whether a user or process may read, change or traverse a location. On Unix-like systems, directory execute permission usually means permission to search or traverse it; Windows commonly uses access-control lists and attributes instead. Hidden-file behaviour also differs: a leading dot is a convention on many Unix-like systems, while Windows has a separate hidden attribute. Resolve paths deliberately and test permission behaviour on the operating system you use.


Path handling has platform details. A symbolic link can redirect a path; a mount point connects a filesystem; a drive letter or UNC path identifies a Windows location. Unix-like filesystems commonly track ownership, group membership, mode bits and inode metadata, while Windows access-control lists can grant more detailed rights. Canonicalization resolves dot segments and symbolic links, but a path can still change between checking and opening it. That race is one reason a security-sensitive file operation must combine validation with safe operating-system APIs. Case sensitivity, path separators and Unicode normalization can also affect whether two path strings identify the same file.

## Visual model

The diagram shows the main idea in a small number of steps. It is a learning model, not a complete map of every internal operation.

```mermaid
flowchart TD
    A["Choose project root"] --> B["Resolve requested path"]
    B --> C{"Inside project boundary?"}
    C -->|Yes| D["Use resolved path"]
    C -->|No| E["Reject path"]
```

## Small example

Run this short example before attempting the larger exercise:

```python
from pathlib import Path
root = Path("project")
print((root / "data.csv").as_posix())
# Expected output: project/data.csv
```

**Expected output**

```text
project/data.csv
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

1. Create the project tree from the lesson example.
2. Run the path helper with a relative path and an absolute path.
3. Try a path outside the project and record whether it is rejected.

Use the lesson package's `starter/`, `solution/` and `tests/` folders. Run the reference tests from this day folder with:

```bash
PYTHONPATH=solution python -m unittest discover -s tests -v
```

## Independent challenge

**Acceptance criteria**

- Acceptance criteria: relative paths resolve from the project root; hidden files are discoverable; permission bits are reported without claiming Windows ACL equivalence.
- The learner explains a permission-denied result and restores the original permission.

## Testing and debugging

Test a normal case first so you know what success looks like. Then test an invalid case and a boundary case such as empty input, zero, a missing file or a value exactly at a threshold. If a result is wrong, reproduce it with the smallest input, record the actual output, state one hypothesis, and use a focused print or breakpoint to debug the responsible step. Change one thing at a time, rerun the failing case, and then run the regression tests. Keep the command and result in your notes.

## Common mistakes

| Symptom | Likely cause | Correction | Verification |
|---|---|---|---|
| The result differs from the prediction | An input or assumption was not recorded | Write down the exact input and expected output | Rerun the same case |
| The program works only on one machine | A path, shell or environment assumption is hidden | Make the assumption explicit in setup or code | Repeat from a clean folder |
| A test passes but the task is still wrong | The test covers only the happy path | Add invalid and boundary cases | Run the full test set |

## Retrieval and explain-back

- How does a relative path get its starting point?
- What does execute permission mean on a directory?
- How does your operating system represent hidden files?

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

This foundation supports P-001 (Personal Finance Manager): Keeps P-001 ledger files discoverable and protected as the project tree grows. The work is not yet a complete project milestone; it prepares the learner to build the project in the correct sequence.

## References and verification

| Source | Version / date | Use in this lesson |
|---|---|---|
| Python official documentation — https://docs.python.org/ | Python 3.13.7 compatibility target; reference snapshot 2026-12-16 | Confirm standard-library behaviour; runtime execution for this batch is not claimed. |
| Python tutorial — https://docs.python.org/3/tutorial/ | Same reference baseline; not independently re-verified in this authoring pass | Read the concept-specific section after the lesson. |

## Transfer to the next build

**build_context:** Module M01 (Foundations and problem understanding) - no project milestone assigned.

**project_application:** Keeps P-001 ledger files discoverable and protected as the project tree grows.

**transfer_from:** Prior build: DAY-001

**transfer_to:** DAY-004 - Editors, environments and reproducible setup

**recall_prompts:**
- Why does a relative path break when the working directory changes?
- What does the execute bit mean on a directory?
- How do you see a hidden file?

**integration_checkpoint:** Commit the repaired tree and table; DAY-004 setup will reuse these path rules.

**failure_experiment:** Remove the execute bit from a directory and explain the permission-denied result before restoring it.

## Git checkpoint

Save the work in a reviewable commit after tests and notes are complete:

```bash
git add .
git commit -m "learn: complete DAY-002 practice"
```
