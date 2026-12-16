def normalize(row):
    raise NotImplementedError("Return a normalized row or raise the required error.")


def add_row(rows, row):
    raise NotImplementedError("Return a new list with one normalized row.")


def receipt(row):
    raise NotImplementedError("Return a formatted receipt line.")


def statement(rows):
    raise NotImplementedError("Return a deterministic P-001 statement.")


def copy_rows(rows):
    raise NotImplementedError("Return an independent outer list.")


def explain_copy():
    raise NotImplementedError("Explain aliasing and the shallow outer copy.")
