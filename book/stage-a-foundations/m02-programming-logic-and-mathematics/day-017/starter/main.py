from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str

def make_money(amount_text: str, currency: str) -> Money:
    # TODO: parse string into Decimal and quantize to two decimal places.
    raise NotImplementedError

def add_money(left: Money, right: Money) -> Money:
    # TODO: reject different currencies and add exact Decimal amounts.
    raise NotImplementedError
