def add_transaction(ledger, transaction):
    raise NotImplementedError("Return a new ledger with one validated record added.")


def remove_transaction(ledger, index):
    raise NotImplementedError("Return a new ledger without the record at index.")


def recent_transactions(ledger, count):
    raise NotImplementedError("Return the last count records as a new list.")


def positive_amounts(ledger):
    raise NotImplementedError("Return a filtered list of positive integer amounts.")


def running_total(ledger):
    raise NotImplementedError("Return a list of cumulative integer totals.")


def descriptions_longer_than(ledger, minimum_length):
    raise NotImplementedError("Return descriptions longer than the minimum length.")


def sign_summary(ledger):
    raise NotImplementedError("Return the count of positive and non-positive records.")
