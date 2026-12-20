VAGUE_WORDS = {"better", "fast", "easy", "good", "works well"}
def vague_terms(criterion):
    raise NotImplementedError("Return vague terms found in a criterion, case-insensitively.")

def is_testable(criterion):
    raise NotImplementedError("A non-empty criterion is testable only when it has no vague term.")
