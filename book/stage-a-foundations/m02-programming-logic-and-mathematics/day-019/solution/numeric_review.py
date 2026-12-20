from decimal import Decimal

def review_amounts(amounts):
    values=list(amounts)
    if not values: raise ValueError("cannot review an empty ledger")
    if any(not isinstance(value,Decimal) for value in values): raise TypeError("all amounts must be Decimal")
    total=sum(values,Decimal("0"))
    return {"count":len(values),"total":total,"mean":total/Decimal(len(values))}
