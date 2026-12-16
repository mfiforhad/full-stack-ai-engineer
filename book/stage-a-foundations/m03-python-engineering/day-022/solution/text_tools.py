def clean_description(text):
    if not isinstance(text, str):
        raise TypeError("description must be text")
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("description must not be empty")
    return cleaned


def truncate(text, limit):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not isinstance(limit, int) or isinstance(limit, bool):
        raise TypeError("limit must be an integer")
    if limit < 0:
        raise ValueError("limit must not be negative")
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "..."


def format_receipt(description, amount_cents, currency="USD"):
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise TypeError("amount_cents must be an integer")
    if amount_cents < 0:
        raise ValueError("amount_cents must not be negative")
    if not isinstance(currency, str) or not currency.strip():
        raise ValueError("currency must be non-empty text")
    cleaned = clean_description(description)
    whole, cents = divmod(amount_cents, 100)
    return f"{currency.strip()} {whole}.{cents:02d} - {cleaned}"


def describe_bytes(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    encoded = text.encode("utf-8")
    return len(text), len(encoded), encoded
