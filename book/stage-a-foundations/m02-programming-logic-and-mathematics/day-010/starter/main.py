def filter_transactions(records: list[dict], minimum_cents: int) -> list[dict]:
    """Return records whose amount_cents is at least the minimum."""
    # TODO: return a new list; do not mutate records.
    raise NotImplementedError

def running_balance(records: list[dict]) -> int:
    """Return the sum of amount_cents, starting from zero."""
    # TODO: use an accumulator and a loop.
    raise NotImplementedError
