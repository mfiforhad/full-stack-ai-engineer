VAGUE = {"better", "fast", "easy", "good", "works well"}
def criteria_are_specific(criteria):
    return bool(criteria) and all(c.strip() and not any(w in c.lower() for w in VAGUE) for c in criteria)
