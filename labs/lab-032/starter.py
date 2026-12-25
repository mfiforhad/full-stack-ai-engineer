from functools import wraps


def make_threshold_checker(limit):
    raise NotImplementedError


def audit(label, events):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            raise NotImplementedError
        return wrapper
    return decorate
