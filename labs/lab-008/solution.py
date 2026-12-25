REQUIRED = {"setup", "git", "debugging", "secret_scan"}
def gate_passes(checks):
    return REQUIRED.issubset({name for name, passed in checks.items() if passed is True})
