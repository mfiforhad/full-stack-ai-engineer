def _validate_record(transaction):
    if not isinstance(transaction, tuple) or len(transaction) != 2:
        raise TypeError("transaction must be a two-item tuple")
    description, amount_cents = transaction
    if not isinstance(description, str) or not description.strip():
        raise ValueError("description must be non-empty text")
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise TypeError("amount_cents must be an integer")
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")


def add_transaction(ledger, transaction):
    if not isinstance(ledger, list):
        raise TypeError("ledger must be a list")
    _validate_record(transaction)
    return ledger + [transaction]


def remove_transaction(ledger, index):
    if not isinstance(index, int) or isinstance(index, bool):
        raise TypeError("index must be an integer")
    if index < 0 or index >= len(ledger):
        raise IndexError("index out of range")
    return ledger[:index] + ledger[index + 1 :]


def recent_transactions(ledger, count):
    if not isinstance(count, int) or isinstance(count, bool):
        raise TypeError("count must be an integer")
    if count < 0:
        raise ValueError("count must not be negative")
    if count == 0:
        return []
    return ledger[-count:]


def positive_amounts(ledger):
    return [amount for _, amount in ledger if amount > 0]


def running_total(ledger):
    total = 0
    totals = []
    for _, amount in ledger:
        total += amount
        totals.append(total)
    return totals


def descriptions_longer_than(ledger, minimum_length):
    return [
        description
        for description, _ in ledger
        if len(description.strip()) > minimum_length
    ]


def sign_summary(ledger):
    positive = sum(1 for _, amount in ledger if amount > 0)
    non_positive = len(ledger) - positive
    return positive, non_positive
