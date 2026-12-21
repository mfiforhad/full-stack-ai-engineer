import os
import re

SECRET_PATTERNS = {
    "github_token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    "api_key": re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
}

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

def naive_round(amount):
    """Intentionally demonstrates Python's binary-float rounding surprise."""
    return round(amount, 2)

def scan_text_for_secrets(text):
    """Return line numbers and pattern names, never the matched secret itself."""
    findings = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for kind, pattern in SECRET_PATTERNS.items():
            if pattern.search(line):
                findings.append({"line": line_number, "kind": kind})
    return findings
