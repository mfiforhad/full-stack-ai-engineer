def validate_record(record):
    raise NotImplementedError("Return a normalized record or raise a clear error.")


def add_record(ledger, record):
    raise NotImplementedError("Return a new ledger with one validated record.")


def format_record(record):
    raise NotImplementedError("Return a readable receipt line.")


def summarize(ledger):
    raise NotImplementedError("Return total, category totals and account ids.")


def render_report(ledger):
    raise NotImplementedError("Return a deterministic finance report.")


def copy_ledger(ledger):
    raise NotImplementedError("Return an independent outer list.")


def report_for_account(ledger, account_id):
    raise NotImplementedError("Return a deterministic account report.")
