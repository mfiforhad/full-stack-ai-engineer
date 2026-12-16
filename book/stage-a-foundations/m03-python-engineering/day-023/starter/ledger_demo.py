ledger = [("Coffee", 450), ("Rent", 95000), ("Adjustment", 0)]
print(len(ledger))
print(ledger[0])
print(ledger[-1])
print(ledger[1:3])
positive = [amount for _, amount in ledger if amount > 0]
print(positive)
print(sum(positive))
