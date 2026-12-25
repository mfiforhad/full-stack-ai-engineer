from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_EVEN

@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str

def make_money(amount_text: str, currency: str) -> Money:
    if not isinstance(amount_text,str):
        raise TypeError("amount must be supplied as decimal text")
    if not isinstance(currency,str) or not currency.strip():
        raise ValueError("currency code is required")
    value=Decimal(amount_text).quantize(Decimal("0.01"),rounding=ROUND_HALF_EVEN)
    return Money(value,currency.upper())

def add_money(left: Money, right: Money) -> Money:
    if left.currency != right.currency:
        raise ValueError("cannot add different currencies")
    return Money((left.amount+right.amount).quantize(Decimal("0.01"),rounding=ROUND_HALF_EVEN),left.currency)
