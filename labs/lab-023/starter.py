def recent(ledger, count):
    raise NotImplementedError("Return a new list of the last count records.")


def positive_total(ledger):
    raise NotImplementedError("Return the sum of positive amounts.")


def summary(ledger):
    raise NotImplementedError("Return count, net total and positive count.")


def without_first(ledger):
    raise NotImplementedError("Return a new list without the first record.")
