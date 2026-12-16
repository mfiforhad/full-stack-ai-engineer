values = [1250, 12.5, "Coffee", True, None, 0, "", "0"]
for value in values:
    print(repr(value), type(value).__name__, bool(value))
