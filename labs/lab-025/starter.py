def validate(row):
    raise NotImplementedError("Return a normalized row or raise a clear error.")


def add(rows, row):
    raise NotImplementedError("Return a new list with one validated row.")


def receipt(row):
    raise NotImplementedError("Return a readable receipt line.")


def report(rows):
    raise NotImplementedError("Return a deterministic report.")


def copy_rows(rows):
    raise NotImplementedError("Return an independent outer list.")


def account_report(rows, account_id):
    raise NotImplementedError("Return a deterministic account summary.")
