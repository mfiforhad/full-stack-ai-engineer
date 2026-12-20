import os

def required_setting(name, environ=None):
    source = os.environ if environ is None else environ
    value = source.get(name)
    if not value:
        return None, f"required setting {name} is missing"
    return value, None

def add_amounts(values):
    total = 0
    for value in values:
        total += value
    return total
