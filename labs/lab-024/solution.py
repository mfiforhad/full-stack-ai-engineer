def totals_by_category(records):
    totals = {}
    for category, amount_cents, _ in records:
        totals[category] = totals.get(category, 0) + amount_cents
    return totals


def unique_accounts(records):
    return {account_id for _, _, account_id in records}


def account_total(records, account_id):
    return sum(
        amount_cents
        for _, amount_cents, record_account in records
        if record_account == account_id
    )


def has_duplicate_account(records):
    seen = set()
    for _, _, account_id in records:
        if account_id in seen:
            return True
        seen.add(account_id)
    return False


def sorted_totals(records):
    return sorted(totals_by_category(records).items())
