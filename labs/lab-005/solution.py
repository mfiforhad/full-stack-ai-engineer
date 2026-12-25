REQUIRED = {".venv/", ".env", "__pycache__/", "*.pyc"}
def missing_patterns(lines):
    return sorted(REQUIRED - {line.strip() for line in lines if line.strip()})
