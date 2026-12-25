def format_amount(amount_cents):
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise TypeError("amount_cents must be an integer")
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")
    whole, cents = divmod(amount_cents, 100)
    return f"USD {whole}.{cents:02d}"


def make_transaction(category, amount_cents, account_id, note=""):
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be non-empty text")
    if not isinstance(account_id, str) or not account_id.strip():
        raise ValueError("account_id must be non-empty text")
    return {
        "category": category.strip(),
        "amount_cents": amount_cents,
        "account_id": account_id.strip(),
        "note": note.strip() if isinstance(note, str) else "",
    }


def category_total(rows, category):
    return sum(
        row["amount_cents"]
        for row in rows
        if row["category"] == category
    )


def only_account(rows, account_id):
    return [row for row in rows if row["account_id"] == account_id]


def make_category_reporter(category):
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be non-empty text")
    selected = category.strip()

    def report(rows):
        return category_total(rows, selected)

    return report
