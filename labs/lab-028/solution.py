class InvalidTransactionError(ValueError):
    pass


def parse_transaction_line(line):
    if not isinstance(line, str):
        raise TypeError("line must be text")
    fields = [field.strip() for field in line.split(",")]
    if len(fields) != 3:
        raise InvalidTransactionError("expected category,amount_cents,account_id")
    category, raw_amount, account = fields
    if not category or not account:
        raise InvalidTransactionError("category and account_id are required")
    try:
        amount = int(raw_amount)
    except ValueError as exc:
        raise InvalidTransactionError("amount_cents must be a whole number") from exc
    if amount < 0:
        raise InvalidTransactionError("amount_cents must not be negative")
    return category, amount, account


def load_transactions(lines):
    return [parse_transaction_line(line) for line in lines]


def safe_load_transactions(lines):
    accepted, rejected = [], []
    for number, line in enumerate(lines, start=1):
        try:
            accepted.append(parse_transaction_line(line))
        except (InvalidTransactionError, TypeError) as exc:
            rejected.append((number, str(exc)))
    return accepted, rejected
