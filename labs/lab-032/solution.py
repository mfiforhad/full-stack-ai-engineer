from functools import wraps


def make_label(prefix):
    def add_prefix(message):
        return f"{prefix}: {message}"
    return add_prefix


def audit(label, events):
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            result = function(*args, **kwargs)
            events.append({"label": label, "function": function.__name__})
            return result
        return wrapper
    return decorate
