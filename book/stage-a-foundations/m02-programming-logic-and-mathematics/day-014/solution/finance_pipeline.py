def build_report(transactions, minimum_cents=0):
    accepted=[]
    for row in transactions:
        if not isinstance(row.get("amount_cents"), int) or isinstance(row.get("amount_cents"), bool):
            raise ValueError("amount_cents must be an integer")
        if not isinstance(row.get("category"), str) or not row["category"].strip():
            raise ValueError("category is required")
        if row["amount_cents"] >= minimum_cents: accepted.append(row)
    totals={}
    for row in accepted:
        key=row["category"]; totals[key]=totals.get(key,0)+row["amount_cents"]
    return {"count":len(accepted),"total_cents":sum(totals.values()),"by_category":totals}
