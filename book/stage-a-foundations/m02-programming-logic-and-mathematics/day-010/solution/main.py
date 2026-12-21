def filter_transactions(records: list[dict], minimum_cents: int) -> list[dict]:
    return [record for record in records if record["amount_cents"] >= minimum_cents]

def running_balance(records: list[dict]) -> int:
    total=0
    for record in records:
        total += record["amount_cents"]
    return total
