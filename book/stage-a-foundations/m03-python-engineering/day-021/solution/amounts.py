def classify(value):
    if value is None:
        return "missing"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "text"
    return "other"


def validate_amount_cents(value):
    if value is None:
        return False, "amount is missing"
    if isinstance(value, bool):
        return False, "boolean is not an amount"
    if isinstance(value, float):
        return False, "float is not accepted; use integer cents"
    if isinstance(value, int):
        if value < 0:
            return False, "amount must not be negative"
        return True, "valid integer amount"
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return False, "amount text is empty"
        digits = text[1:] if text.startswith(("+", "-")) else text
        if not digits.isdigit():
            return False, "amount text must be whole cents"
        number = int(text)
        if number < 0:
            return False, "amount must not be negative"
        return True, "valid whole-number text"
    return False, f"unsupported type {type(value).__name__}"


def describe_transaction(amount_cents, note):
    valid, reason = validate_amount_cents(amount_cents)
    if not valid:
        return f"invalid: {reason}"
    if not isinstance(note, str) or not note.strip():
        return "invalid: note is empty"
    return f"{amount_cents} cents: {note.strip()}"
