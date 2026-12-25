def add_transaction(rows, row):
    if not isinstance(row, tuple) or len(row) != 3:
        raise TypeError("row must be (category, amount_cents, account_id)")
    category, amount, account = row
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category required")
    if not isinstance(amount, int) or isinstance(amount, bool) or amount < 0:
        raise ValueError("amount must be a non-negative integer")
    if not isinstance(account, str) or not account.strip():
        raise ValueError("account required")
    return list(rows) + [(category.strip(), amount, account.strip())]


def total_for_account(rows, account_id):
    return sum(amount for _category, amount, account in rows if account == account_id)


def format_report(rows):
    totals = {}
    for category, amount, _account in rows:
        totals[category] = totals.get(category, 0) + amount
    lines = [f"{name}: {amount} cents" for name, amount in sorted(totals.items())]
    lines.append(f"Total: {sum(row[1] for row in rows)} cents")
    return "\n".join(lines)
