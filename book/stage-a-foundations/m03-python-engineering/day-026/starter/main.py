def format_amount(amount_cents):
    raise NotImplementedError


def make_transaction(category, amount_cents, account_id, note=""):
    raise NotImplementedError


def category_total(rows, category):
    raise NotImplementedError


def only_account(rows, account_id):
    raise NotImplementedError


def make_category_reporter(category):
    raise NotImplementedError
