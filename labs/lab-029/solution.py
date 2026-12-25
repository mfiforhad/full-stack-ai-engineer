from pathlib import Path


def read_transactions(path):
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return [line.rstrip("\r\n") for line in handle]


def write_report(path, lines):
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        for line in lines:
            handle.write(str(line) + "\n")


def count_lines(path):
    with Path(path).open("r", encoding="utf-8") as handle:
        return sum(1 for _line in handle)
