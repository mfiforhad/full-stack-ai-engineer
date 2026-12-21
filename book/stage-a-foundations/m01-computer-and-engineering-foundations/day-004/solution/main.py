def unpinned_requirements(lines: list[str]) -> list[str]:
    active=[]
    for raw in lines:
        line=raw.strip()
        if line and not line.startswith("#") and "==" not in line:
            active.append(line)
    return active

def validate_pins(lines: list[str]) -> None:
    bad=unpinned_requirements(lines)
    if bad:
        raise ValueError("requirements need exact == pins: " + "; ".join(bad))
