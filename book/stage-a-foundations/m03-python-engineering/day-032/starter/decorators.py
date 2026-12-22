from functools import wraps


def make_threshold_checker(limit):
    """Return a function that checks amounts against a remembered limit."""
    raise NotImplementedError


def audit(label, events):
    """Return a decorator that records successful calls."""
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            raise NotImplementedError
        return wrapper
    return decorate
