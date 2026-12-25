import os

def required_setting(name, environ=None):
    """Return a setting and a safe error message; never print the value."""
    raise NotImplementedError("Read from the supplied mapping or os.environ.")

def add_amounts(values):
    raise NotImplementedError("Return the sum; inspect intermediate values with a debugger.")

def naive_round(amount):
    raise NotImplementedError("Reproduce Python's round(amount, 2) behaviour.")

def scan_text_for_secrets(text):
    raise NotImplementedError("Detect the documented fake token patterns without returning token values.")
