from pathlib import Path

from pipeline import category_totals, read_transactions


def main(path: Path) -> dict[str, int]:
    """Read transactions and return category totals."""
    return category_totals(read_transactions(path))


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        raise SystemExit("usage: python main.py PATH")
    print(main(Path(sys.argv[1])))
