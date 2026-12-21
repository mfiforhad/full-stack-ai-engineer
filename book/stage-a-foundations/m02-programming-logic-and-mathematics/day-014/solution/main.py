def build_report(records: list[dict], minimum_cents: int) -> dict:
    selected=[record for record in records if record["amount_cents"] >= minimum_cents]
    totals={}
    for record in selected:
        category=record["category"]
        totals[category]=totals.get(category,0)+record["amount_cents"]
    return {"count":len(selected),"total_cents":sum(totals.values()),"totals_by_category":totals}
