from pathlib import Path
REQUIRED_EVIDENCE = {"setup.log", "git-log.txt", "debug-note.md", "secret-scan.txt"}
def missing_evidence(folder):
    root = Path(folder)
    return sorted(name for name in REQUIRED_EVIDENCE if not (root / name).is_file())
