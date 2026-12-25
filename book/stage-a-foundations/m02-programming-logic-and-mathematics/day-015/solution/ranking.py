def top_n_by_amount(transactions, n):
    if isinstance(n, bool) or not isinstance(n, int): raise TypeError("n must be an integer")
    if n < 0: raise ValueError("n must not be negative")
    return sorted(transactions, key=lambda row: row["amount_cents"], reverse=True)[:n]
