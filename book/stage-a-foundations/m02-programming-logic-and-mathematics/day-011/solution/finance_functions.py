def add_transaction(transactions, amount_cents, description):
    if isinstance(amount_cents, bool) or not isinstance(amount_cents, int): raise TypeError("amount_cents must be int")
    if not isinstance(description, str) or not description.strip(): raise ValueError("description required")
    return [*transactions, {"amount_cents": amount_cents, "description": description.strip()}]

def summarize(transactions):
    total = 0
    for item in transactions: total += item["amount_cents"]
    return {"count": len(transactions), "total_cents": total}

def format_amount(amount_cents):
    sign = "-" if amount_cents < 0 else ""
    absolute = abs(amount_cents)
    return f"{sign}{absolute // 100}.{absolute % 100:02d}"
