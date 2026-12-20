import os

def required_setting(name, environ=None):
    """Return (value, error); never print or include the secret in the error."""
    raise NotImplementedError("Read from the supplied mapping or os.environ.")

def add_amounts(values):
    raise NotImplementedError("Return the sum; use a debugger to inspect each value.")


def scan_text_for_secrets(text):
    """Return line numbers and pattern names, never matched secret values."""
    raise NotImplementedError("Detect the documented fake token patterns without returning the token.")
