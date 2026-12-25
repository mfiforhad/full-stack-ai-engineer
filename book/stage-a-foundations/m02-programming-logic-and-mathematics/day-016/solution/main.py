from decimal import Decimal, ROUND_HALF_EVEN

def _decimal(value):
    if isinstance(value,float):
        raise TypeError("use a string or Decimal, not float")
    try:
        return value if isinstance(value,Decimal) else Decimal(str(value))
    except Exception as exc:
        raise ValueError("value must be a valid decimal number") from exc

def _quantizer(places):
    if type(places) is not int or places < 0:
        raise ValueError("places must be a non-negative integer")
    return Decimal("1").scaleb(-places)

def apply_rate(amount, rate, rounding=ROUND_HALF_EVEN, places=2) -> Decimal:
    value,ratio=_decimal(amount),_decimal(rate)
    if value < 0 or ratio < 0:
        raise ValueError("amount and rate must be non-negative")
    return (value*(Decimal("1")+ratio)).quantize(_quantizer(places),rounding=rounding)

def percent_of(amount, percentage, rounding=ROUND_HALF_EVEN, places=2) -> Decimal:
    value,pct=_decimal(amount),_decimal(percentage)
    if value < 0 or pct < 0:
        raise ValueError("amount and percentage must be non-negative")
    return (value*pct/Decimal("100")).quantize(_quantizer(places),rounding=rounding)
