def valid_rows(rows):
    for row in rows:
        if (
            isinstance(row, tuple)
            and len(row) == 3
            and isinstance(row[0], str)
            and isinstance(row[1], int)
            and not isinstance(row[1], bool)
            and row[1] >= 0
            and isinstance(row[2], str)
        ):
            yield row


def transaction_stream(rows):
    yield from valid_rows(rows)


def running_category_totals(rows):
    totals = {}
    for category, amount_cents, _account_id in valid_rows(rows):
        totals[category] = totals.get(category, 0) + amount_cents
        yield category, totals[category]


def take(items, limit):
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 0:
        raise ValueError("limit must be a non-negative integer")
    iterator = iter(items)
    result = []
    while len(result) < limit:
        try:
            result.append(next(iterator))
        except StopIteration:
            break
    return result
