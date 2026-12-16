description = "Café — notebook"
print(len(description))
print(description[:4])
print(description.encode("utf-8"))
print(len(description.encode("utf-8")))
print(f"Item: {description[:4]} | bytes: {len(description.encode('utf-8'))}")
