VAGUE_WORDS = {"better", "fast", "easy", "good", "works well"}
def vague_terms(criterion):
    text = criterion.lower()
    return sorted(word for word in VAGUE_WORDS if word in text)

def is_testable(criterion):
    return bool(criterion.strip()) and not vague_terms(criterion)
