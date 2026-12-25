from pathlib import Path


def read_transactions(path):
    path = Path(path)
    with path.open("r", encoding="utf-8", newline="") as handle:
        return [line.rstrip("\r\n") for line in handle]


def write_report(path, lines):
    path = Path(path)
    with path.open("w", encoding="utf-8", newline="") as handle:
        for line in lines:
            handle.write(f"{line}\n")


def count_open_handles(path):
    # Demonstration helper: the context manager closes the handle on exit.
    with Path(path).open("r", encoding="utf-8") as handle:
        return sum(1 for _ in handle)
