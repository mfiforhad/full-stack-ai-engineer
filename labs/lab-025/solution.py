def validate(row):
    if not isinstance(row, tuple) or len(row) != 3:
        raise TypeError("row must be (category, amount_cents, account_id)")
    category, amount_cents, account_id = row
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be non-empty text")
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise TypeError("amount_cents must be an integer")
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")
    if not isinstance(account_id, str) or not account_id.strip():
        raise ValueError("account_id must be non-empty text")
    return category.strip(), amount_cents, account_id.strip()


def add(rows, row):
    return rows + [validate(row)]


def receipt(row):
    category, amount_cents, account_id = validate(row)
    whole, cents = divmod(amount_cents, 100)
    return f"USD {whole}.{cents:02d} - {category} ({account_id})"


def report(rows):
    totals = {}
    accounts = set()
    total = 0
    for row in rows:
        category, amount_cents, account_id = validate(row)
        total += amount_cents
        totals[category] = totals.get(category, 0) + amount_cents
        accounts.add(account_id)
    lines = ["P-001 Finance Report"]
    for category, amount_cents in sorted(totals.items()):
        whole, cents = divmod(amount_cents, 100)
        lines.append(f"{category}: USD {whole}.{cents:02d}")
    whole, cents = divmod(total, 100)
    lines.append(f"Total: USD {whole}.{cents:02d}")
    lines.append(f"Accounts: {', '.join(sorted(accounts))}")
    return "\n".join(lines)


def copy_rows(rows):
    return list(rows)


def account_report(rows, account_id):
    selected = [row for row in rows if validate(row)[2] == account_id]
    total = sum(validate(row)[1] for row in selected)
    whole, cents = divmod(total, 100)
    return f"{account_id}: USD {whole}.{cents:02d} ({len(selected)} records)"
