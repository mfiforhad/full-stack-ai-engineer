from decimal import Decimal, ROUND_HALF_UP

def percent_of(amount, percent):
    if isinstance(amount, float) or isinstance(percent, float): raise TypeError("use text, int or Decimal values; do not pass float")
    result = Decimal(str(amount)) * Decimal(str(percent)) / Decimal("100")
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def apply_rate(amount, rate):
    if isinstance(amount, float) or isinstance(rate, float): raise TypeError("use text, int or Decimal values; do not pass float")
    result = Decimal(str(amount)) * Decimal(str(rate))
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
