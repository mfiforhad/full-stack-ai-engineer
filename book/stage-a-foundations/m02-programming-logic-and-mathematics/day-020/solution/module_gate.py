from pathlib import Path
REQUIRED = {"logic-tests.txt", "invariant-checks.txt", "money-policy.md", "statistics-report.md", "debugging-note.md"}
def missing_gate_evidence(folder):
    root=Path(folder)
    return sorted(name for name in REQUIRED if not (root/name).is_file())
