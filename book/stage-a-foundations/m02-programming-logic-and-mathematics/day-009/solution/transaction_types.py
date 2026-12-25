def make_transaction(amount_cents, description, category):
    if isinstance(amount_cents, bool) or not isinstance(amount_cents, int):
        raise TypeError("amount_cents must be an integer, not a boolean")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("description must be non-empty text")
    if not isinstance(category, str) or not category.strip():
        raise ValueError("category must be non-empty text")
    return {"amount_cents": amount_cents, "description": description.strip(), "category": category.strip()}

def total_cents(amount_cents, quantity):
    if isinstance(amount_cents, bool) or not isinstance(amount_cents, int): raise TypeError("amount_cents must be int")
    if isinstance(quantity, bool) or not isinstance(quantity, int): raise TypeError("quantity must be int")
    return amount_cents * quantity
