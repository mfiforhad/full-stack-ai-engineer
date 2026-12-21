def validate_transaction(record: dict) -> None:
    if not isinstance(record,dict):
        raise TypeError("transaction must be a dictionary")
    for key in ("description","category"):
        value=record.get(key)
        if not isinstance(value,str) or not value.strip():
            raise ValueError(f"{key} must be non-empty text")
    amount=record.get("amount_cents")
    if type(amount) is not int:
        raise TypeError("amount_cents must be an integer, not bool or text")
    if amount < 0:
        raise ValueError("amount_cents cannot be negative")
