def add_transaction(transactions, amount_cents, description):
    raise NotImplementedError("Return a new list with one validated transaction appended.")

def summarize(transactions):
    raise NotImplementedError("Return count and total cents without changing the input.")

def format_amount(amount_cents):
    raise NotImplementedError("Format integer cents as a simple decimal string.")
