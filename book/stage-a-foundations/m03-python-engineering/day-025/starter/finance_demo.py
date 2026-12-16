ledger = [
    ("Food", 450, "A1"),
    ("Rent", 95000, "A2"),
    ("Food", 300, "A1"),
]

total = sum(amount for _, amount, _ in ledger)
by_category = {}
for category, amount, _ in ledger:
    by_category[category] = by_category.get(category, 0) + amount
accounts = sorted({account for _, _, account in ledger})
print(f"Total: {total} cents")
print(sorted(by_category.items()))
print(accounts)
