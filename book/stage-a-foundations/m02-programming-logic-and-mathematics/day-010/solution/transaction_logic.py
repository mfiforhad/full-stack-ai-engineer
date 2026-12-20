def filter_transactions(transactions, minimum_cents):
    selected = []
    for transaction in transactions:
        if transaction["amount_cents"] >= minimum_cents:
            selected.append(transaction)
    return selected

def running_balance(transactions):
    total = 0
    for transaction in transactions:
        total += transaction["amount_cents"]
    return total
