def validate_record(record):
    if not isinstance(record, tuple) or len(record) != 3:
        raise TypeError("record must be (category, amount_cents, account_id)")
    category, amount_cents, account_id = record
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be non-empty text")
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise TypeError("amount_cents must be an integer")
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")
    if not isinstance(account_id, str) or not account_id.strip():
        raise ValueError("account_id must be non-empty text")
    return category.strip(), amount_cents, account_id.strip()


def add_record(ledger, record):
    if not isinstance(ledger, list):
        raise TypeError("ledger must be a list")
    return ledger + [validate_record(record)]


def format_record(record):
    category, amount_cents, account_id = validate_record(record)
    whole, cents = divmod(amount_cents, 100)
    return f"USD {whole}.{cents:02d} - {category} ({account_id})"


def summarize(ledger):
    if not isinstance(ledger, list):
        raise TypeError("ledger must be a list")
    total = 0
    totals = {}
    accounts = set()
    for record in ledger:
        category, amount_cents, account_id = validate_record(record)
        total += amount_cents
        totals[category] = totals.get(category, 0) + amount_cents
        accounts.add(account_id)
    return total, totals, accounts


def render_report(ledger):
    total, totals, accounts = summarize(ledger)
    lines = ["P-001 Finance Report"]
    for category, amount_cents in sorted(totals.items()):
        whole, cents = divmod(amount_cents, 100)
        lines.append(f"{category}: USD {whole}.{cents:02d}")
    whole, cents = divmod(total, 100)
    lines.append(f"Total: USD {whole}.{cents:02d}")
    lines.append(f"Accounts: {', '.join(sorted(accounts))}")
    return "\n".join(lines)


def copy_ledger(ledger):
    if not isinstance(ledger, list):
        raise TypeError("ledger must be a list")
    return list(ledger)


def report_for_account(ledger, account_id):
    rows = [record for record in ledger if record[2] == account_id]
    total, _, _ = summarize(rows)
    whole, cents = divmod(total, 100)
    return f"{account_id}: USD {whole}.{cents:02d} ({len(rows)} records)"
