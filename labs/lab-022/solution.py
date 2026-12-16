def _clean(text):
    if not isinstance(text, str):
        raise TypeError("description must be text")
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("description must not be empty")
    return cleaned


def receipt_line(description, amount_cents):
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise TypeError("amount_cents must be an integer")
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")
    cleaned = _clean(description)
    whole, cents = divmod(amount_cents, 100)
    return f"USD {whole}.{cents:02d} - {cleaned}"


def text_size(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return len(text), len(text.encode("utf-8"))
