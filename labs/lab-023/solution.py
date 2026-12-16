def recent(ledger, count):
    if not isinstance(count, int) or isinstance(count, bool):
        raise TypeError("count must be an integer")
    if count < 0:
        raise ValueError("count must not be negative")
    if count == 0:
        return []
    return ledger[-count:]


def positive_total(ledger):
    amounts = [amount for _, amount in ledger if amount > 0]
    return sum(amounts)


def summary(ledger):
    net_total = sum(amount for _, amount in ledger)
    positive_count = sum(1 for _, amount in ledger if amount > 0)
    return len(ledger), net_total, positive_count


def without_first(ledger):
    return ledger[1:]
