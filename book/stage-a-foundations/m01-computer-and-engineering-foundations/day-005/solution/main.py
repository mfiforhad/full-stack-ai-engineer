import re

SECRET_ASSIGNMENT = re.compile(r"""(?i)\b(password|api[_-]?key|secret|token)\s*[:=]\s*(['"]?)([^\s'"]+)\2""")

def find_suspected_secrets(text: str) -> list[str]:
    """Teaching aid only: false positives and missed secrets are possible."""
    return [line for line in text.splitlines() if SECRET_ASSIGNMENT.search(line)]
