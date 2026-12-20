from decimal import Decimal, ROUND_HALF_UP

def percent_of(amount, percent):
    result = Decimal(str(amount)) * Decimal(str(percent)) / Decimal("100")
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def apply_rate(amount, rate):
    result = Decimal(str(amount)) * Decimal(str(rate))
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
