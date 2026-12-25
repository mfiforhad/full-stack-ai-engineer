def is_exact_pin(requirement):
    text = requirement.strip()
    if text.count("==") != 1:
        return False
    name, version = (part.strip() for part in text.split("==", 1))
    return bool(name and version)
