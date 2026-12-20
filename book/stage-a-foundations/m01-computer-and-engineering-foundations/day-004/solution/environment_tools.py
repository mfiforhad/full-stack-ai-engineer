from pathlib import Path

def read_lock_snapshot(path="requirements.lock.txt"):
    return [line.strip() for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip() and not line.lstrip().startswith("#")]

def has_unpinned_requirement(requirement):
    text = requirement.strip()
    if not text or text.startswith("#") or text.count("==") != 1:
        return True
    name, version = (part.strip() for part in text.split("==", 1))
    return not name or not version
