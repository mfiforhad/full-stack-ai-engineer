def _validate(transactions):
    if not isinstance(transactions, list):
        raise TypeError("transactions must be a list")
    for record in transactions:
        if not isinstance(record, tuple) or len(record) != 3:
            raise TypeError("each record must be (category, amount_cents, account_id)")
        category, amount_cents, account_id = record
        if not isinstance(category, str) or not category.strip():
            raise ValueError("category must be non-empty text")
        if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
            raise TypeError("amount_cents must be an integer")
        if amount_cents < 0:
            raise ValueError("amount_cents must not be negative")
        if not isinstance(account_id, str) or not account_id.strip():
            raise ValueError("account_id must be non-empty text")


def index_by_category(transactions):
    _validate(transactions)
    index = {}
    for category, amount_cents, _ in transactions:
        index.setdefault(category, []).append(amount_cents)
    return index


def category_totals(transactions):
    _validate(transactions)
    totals = {}
    for category, amount_cents, _ in transactions:
        totals[category] = totals.get(category, 0) + amount_cents
    return totals


def account_ids(transactions):
    _validate(transactions)
    return {account_id for _, _, account_id in transactions}


def require_category(totals, category):
    if category not in totals:
        raise KeyError(f"category not found: {category}")
    return totals[category]


def safe_category(totals, category):
    return totals.get(category, 0)


def tuple_key_totals(transactions):
    _validate(transactions)
    totals = {}
    for category, amount_cents, account_id in transactions:
        key = (account_id, category)
        totals[key] = totals.get(key, 0) + amount_cents
    return totals


def has_account(transactions, account_id):
    return account_id in account_ids(transactions)


def category_report(totals):
    return sorted(totals.items(), key=lambda item: item[0])
