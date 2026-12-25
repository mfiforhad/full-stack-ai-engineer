from decimal import Decimal

def parse_money(amount_text, currency):
    if not isinstance(amount_text, str): raise TypeError("money input must be text")
    if not isinstance(currency, str) or len(currency) != 3 or not currency.isalpha(): raise ValueError("currency must be a three-letter code")
    try: value=Decimal(amount_text)
    except Exception as exc: raise ValueError("invalid decimal amount") from exc
    if not value.is_finite(): raise ValueError("amount must be finite")
    return value, currency.upper()

def round_money(amount, rounding_policy):
    if isinstance(amount, float): raise TypeError("float is not accepted for money")
    if not isinstance(amount, Decimal): raise TypeError("amount must be Decimal")
    return amount.quantize(Decimal("0.01"), rounding=rounding_policy)
