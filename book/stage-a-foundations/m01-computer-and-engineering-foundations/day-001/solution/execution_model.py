from pathlib import Path


def execution_stages():
    return [
        "source file on storage",
        "interpreter reads source",
        "operating system manages a process",
        "process uses memory",
        "CPU executes instructions",
        "output or file operation",
    ]


def diagnose_input(path, max_bytes=1_000_000):
    file_path = Path(path)
    if not file_path.exists():
        return "missing"
    if not file_path.is_file():
        return "not_a_file"
    size = file_path.stat().st_size
    if size == 0:
        return "empty"
    if size > max_bytes:
        return "too_large"
    return "ready"
