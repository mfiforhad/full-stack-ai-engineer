import re

SECRET_ASSIGNMENT = re.compile(r"""(?i)\b(password|api[_-]?key|secret|token)\s*[:=]\s*(['"]?)([^\s'"]+)\2""")

def find_suspected_secrets(text: str) -> list[str]:
    """Return matching assignment lines, not extracted secret values."""
    # TODO: return each line matching SECRET_ASSIGNMENT.
    raise NotImplementedError
