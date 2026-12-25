from dataclasses import dataclass

@dataclass(frozen=True)
class Criterion:
    given: str
    when: str
    then: str

_VAGUE = ("works well", "user-friendly", "easy to use", "fast")

def validate_criterion(criterion: Criterion) -> None:
    fields=(criterion.given,criterion.when,criterion.then)
    if any(not value.strip() for value in fields):
        raise ValueError("Given, When and Then must all be provided")
    combined=" ".join(fields).lower()
    if any(word in combined for word in _VAGUE):
        raise ValueError("replace vague wording with observable behaviour")
