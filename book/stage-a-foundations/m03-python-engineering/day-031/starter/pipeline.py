import csv
from pathlib import Path
from typing import Iterator


class InvalidTransactionError(ValueError):
    """A CSV transaction row does not satisfy the finance rules."""


def parse_row(row: list[str], line_number: int) -> tuple[str, int, str]:
    """Convert one CSV row into a validated transaction."""
    if len(row) != 3:
        raise InvalidTransactionError(
            f"line {line_number}: expected 3 columns, got {len(row)}"
        )
    category, raw_amount, account = (value.strip() for value in row)
    if not category or not account:
        raise InvalidTransactionError(
            f"line {line_number}: category and account are required"
        )
    try:
        amount = int(raw_amount)
    except ValueError as exc:
        raise InvalidTransactionError(
            f"line {line_number}: amount must be an integer number of cents"
        ) from exc
    if amount < 0:
        raise InvalidTransactionError(
            f"line {line_number}: amount cannot be negative"
        )
    return category, amount, account


def read_transactions(path: Path) -> Iterator[tuple[str, int, str]]:
    """Yield validated records while the file is safely open."""
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        for line_number, row in enumerate(reader, start=1):
            if not row:
                continue
            yield parse_row(row, line_number)


def category_totals(
    rows: Iterator[tuple[str, int, str]],
) -> dict[str, int]:
    totals: dict[str, int] = {}
    for category, amount, _account in rows:
        totals[category] = totals.get(category, 0) + amount
    return totals
