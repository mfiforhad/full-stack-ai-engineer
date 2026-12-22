from functools import wraps


def make_label(prefix):
    """Return a function that prefixes messages."""
    raise NotImplementedError


def audit(label, events):
    """Return a decorator that records successful calls."""
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            raise NotImplementedError
        return wrapper
    return decorate
