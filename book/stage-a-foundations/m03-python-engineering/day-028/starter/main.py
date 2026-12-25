class InvalidTransactionError(ValueError):
    pass


def parse_transaction_line(line):
    raise NotImplementedError


def load_transactions(lines):
    raise NotImplementedError


def safe_load_transactions(lines):
    raise NotImplementedError
