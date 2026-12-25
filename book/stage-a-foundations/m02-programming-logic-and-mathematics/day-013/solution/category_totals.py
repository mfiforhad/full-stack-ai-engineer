def group_by_category(transactions):
    groups = {}
    for transaction in transactions:
        category = transaction["category"]
        groups.setdefault(category, []).append(transaction)
    return groups

def totals_by_category(transactions):
    totals = {}
    for transaction in transactions:
        category = transaction["category"]
        totals[category] = totals.get(category, 0) + transaction["amount_cents"]
    return totals
