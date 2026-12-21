from dataclasses import dataclass

@dataclass(frozen=True)
class Criterion:
    given: str
    when: str
    then: str

def validate_criterion(criterion: Criterion) -> None:
    """Require concrete Given/When/Then statements; reject vague wording."""
    # TODO: reject blank fields and vague words such as 'works well'.
    raise NotImplementedError
