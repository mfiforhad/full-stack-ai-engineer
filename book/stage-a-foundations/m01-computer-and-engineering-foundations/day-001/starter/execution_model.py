from pathlib import Path


def execution_stages():
    """Return the simplified stages in order; do not claim this is every CPU step."""
    raise NotImplementedError("Return the six stages from the lesson diagram.")


def diagnose_input(path, max_bytes=1_000_000):
    """Return missing, empty, too_large or ready for a file path."""
    raise NotImplementedError("Use Path.exists() and Path.stat().st_size.")
