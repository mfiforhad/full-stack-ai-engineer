def add_transaction(records: list[dict], record: dict) -> list[dict]:
    return [*records, record]

def summarize(records: list[dict]) -> dict[str,int]:
    return {"total_cents":sum(item["amount_cents"] for item in records),"count":len(records)}

def format_amount(amount_cents: int) -> str:
    if type(amount_cents) is not int:
        raise TypeError("amount_cents must be an integer")
    sign="-" if amount_cents < 0 else ""
    whole,minor=divmod(abs(amount_cents),100)
    return f"{sign}{whole}.{minor:02d}"
