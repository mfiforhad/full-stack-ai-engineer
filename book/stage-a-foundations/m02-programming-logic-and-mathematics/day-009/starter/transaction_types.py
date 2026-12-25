def make_transaction(amount_cents, description, category):
    raise NotImplementedError("Validate and return a typed transaction dictionary.")

def total_cents(amount_cents, quantity):
    raise NotImplementedError("Return an integer-cent total and reject booleans.")
