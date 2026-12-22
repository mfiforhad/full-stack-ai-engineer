from functools import wraps


def make_threshold_checker(limit):
    def is_over_limit(amount):
        return amount > limit
    return is_over_limit


def audit(label, events):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            result = function(*args, **kwargs)
            events.append({"label": label, "function": function.__name__})
            return result
        return wrapper
    return decorate
