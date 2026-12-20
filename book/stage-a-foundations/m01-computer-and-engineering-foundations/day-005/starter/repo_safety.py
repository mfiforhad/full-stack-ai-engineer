from pathlib import Path

IGNORED_REQUIRED = {".venv/", ".env", "__pycache__/", "*.pyc"}

def missing_ignore_patterns(path=".gitignore"):
    """Return required safety patterns absent from a .gitignore file."""
    raise NotImplementedError("Read the file and compare exact non-empty lines.")
