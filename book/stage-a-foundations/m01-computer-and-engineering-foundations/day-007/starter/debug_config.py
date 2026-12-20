import os

def required_setting(name, environ=None):
    """Return (value, error); never print or include the secret in the error."""
    raise NotImplementedError("Read from the supplied mapping or os.environ.")

def add_amounts(values):
    raise NotImplementedError("Return the sum; use a debugger to inspect each value.")
