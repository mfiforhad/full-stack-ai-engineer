from pathlib import Path

IGNORED_REQUIRED = {".venv/", ".env", "__pycache__/", "*.pyc"}

def missing_ignore_patterns(path=".gitignore"):
    lines = set(Path(path).read_text(encoding="utf-8").splitlines())
    return sorted(IGNORED_REQUIRED - lines)
