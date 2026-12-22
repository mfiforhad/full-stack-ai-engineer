from pathlib import Path


class InvalidTransactionError(ValueError):
    pass


def parse_row(row, line_number):
    raise NotImplementedError


def read_transactions(path: Path):
    raise NotImplementedError


def category_totals(rows):
    raise NotImplementedError
