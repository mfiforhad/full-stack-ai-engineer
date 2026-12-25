def transfer(source_cents: int, destination_cents: int, amount_cents: int) -> tuple[int,int]:
    values=(source_cents,destination_cents,amount_cents)
    if any(type(value) is not int for value in values):
        raise TypeError("balances and amount must be integers")
    if source_cents < 0 or destination_cents < 0:
        raise ValueError("balances cannot be negative")
    if amount_cents <= 0:
        raise ValueError("transfer amount must be positive")
    if amount_cents > source_cents:
        raise ValueError("insufficient funds")
    result=(source_cents-amount_cents,destination_cents+amount_cents)
    assert sum(result) == source_cents + destination_cents
    return result
