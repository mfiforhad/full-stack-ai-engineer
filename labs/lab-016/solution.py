from decimal import Decimal,ROUND_HALF_UP
def discount_cents(base_cents,percent):
    value=Decimal(base_cents)*Decimal(str(percent))/Decimal("100")
    return int(value.quantize(Decimal("1"),rounding=ROUND_HALF_UP))
