transactions = [
    ("Food", 450, "A1"),
    ("Rent", 95000, "A2"),
    ("Food", 300, "A1"),
    ("Travel", 1200, "A3"),
]

by_category = {}
for category, amount, _ in transactions:
    by_category.setdefault(category, []).append(amount)
print(by_category)

totals = {category: sum(amounts) for category, amounts in by_category.items()}
print(totals)
print(sorted({account for _, _, account in transactions}))
print(totals.get("Travel", 0))
