import csv
from pathlib import Path


class InvalidTransactionError(ValueError):
    """Invalid transaction input."""


def parse_row(row, line_number):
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
            f"line {line_number}: amount must be integer cents"
        ) from exc
    if amount < 0:
        raise InvalidTransactionError(
            f"line {line_number}: amount cannot be negative"
        )
    return category, amount, account


def read_transactions(path: Path):
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        for line_number, row in enumerate(csv.reader(handle), start=1):
            if row:
                yield parse_row(row, line_number)


def category_totals(rows):
    totals = {}
    for category, amount, _account in rows:
        totals[category] = totals.get(category, 0) + amount
    return totals
