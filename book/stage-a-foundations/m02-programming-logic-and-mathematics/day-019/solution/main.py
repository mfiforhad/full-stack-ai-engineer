from decimal import Decimal, ROUND_HALF_EVEN
from statistics import mean, median

def build_numeric_review(amounts: list[str], fee_rate: str) -> dict:
    if not amounts:
        raise ValueError("at least one amount is required")
    values=[Decimal(value) for value in amounts]
    if any(value < 0 for value in values):
        raise ValueError("amounts must be non-negative")
    rate=Decimal(fee_rate)
    if rate < 0:
        raise ValueError("fee rate must be non-negative")
    total=sum(values,Decimal("0.00")).quantize(Decimal("0.01"))
    fee=(total*rate).quantize(Decimal("0.01"),rounding=ROUND_HALF_EVEN)
    numeric=[float(value) for value in values]
    return {"total":total,"fee":fee,"mean":mean(numeric),"median":median(numeric)}
