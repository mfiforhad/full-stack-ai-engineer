def group_by_category(records: list[dict]) -> dict[str,list[dict]]:
    grouped={}
    for record in records:
        grouped.setdefault(record["category"],[]).append(record)
    return grouped

def totals_by_category(records: list[dict]) -> dict[str,int]:
    totals={}
    for record in records:
        category=record["category"]
        totals[category]=totals.get(category,0)+record["amount_cents"]
    return totals
