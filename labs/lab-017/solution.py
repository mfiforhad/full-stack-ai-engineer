from decimal import Decimal
def cents_to_decimal(cents):
    if isinstance(cents,bool) or not isinstance(cents,int): raise TypeError("cents must be integer")
    return Decimal(cents)/Decimal("100")
