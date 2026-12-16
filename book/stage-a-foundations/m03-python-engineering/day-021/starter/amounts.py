def classify(value):
    raise NotImplementedError("Classify None, bool, int, float and str values.")


def validate_amount_cents(value):
    raise NotImplementedError("Return (is_valid, reason) for an integer cent amount.")


def describe_transaction(amount_cents, note):
    raise NotImplementedError("Return a short description or a clear rejection reason.")
