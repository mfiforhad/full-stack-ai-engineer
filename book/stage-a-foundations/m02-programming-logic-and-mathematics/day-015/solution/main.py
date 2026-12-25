def top_n_by_amount(records: list[dict], n: int) -> list[dict]:
    if type(n) is not int or n <= 0:
        return []
    ordered=sorted(records,key=lambda record:record["amount_cents"],reverse=True)
    return ordered[:n]
