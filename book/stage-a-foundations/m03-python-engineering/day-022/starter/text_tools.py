def clean_description(text):
    raise NotImplementedError("Normalize a non-empty transaction description.")


def truncate(text, limit):
    raise NotImplementedError("Return a safe character-level truncation.")


def format_receipt(description, amount_cents, currency="USD"):
    raise NotImplementedError("Format an integer-cent amount and description.")


def describe_bytes(text):
    raise NotImplementedError("Return character count, byte count and UTF-8 bytes.")
