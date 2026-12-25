def transfer(sender_cents, receiver_cents, amount_cents):
    values=(sender_cents,receiver_cents,amount_cents)
    if any(isinstance(v,bool) or not isinstance(v,int) for v in values): raise TypeError("balances and amount must be integer cents")
    if sender_cents < 0 or receiver_cents < 0: raise ValueError("balances cannot be negative")
    if amount_cents <= 0: raise ValueError("transfer amount must be positive")
    if sender_cents < amount_cents: raise ValueError("insufficient funds")
    new_sender=sender_cents-amount_cents
    new_receiver=receiver_cents+amount_cents
    assert new_sender >= 0 and new_receiver >= 0
    assert new_sender+new_receiver == sender_cents+receiver_cents
    return new_sender,new_receiver
