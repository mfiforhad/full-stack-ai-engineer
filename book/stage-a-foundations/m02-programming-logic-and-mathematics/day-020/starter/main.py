REQUIRED_CHECKS = ("validation","logic_edges","invariants","money_precision","statistics","independent_explanation")

def evaluate_m02_gate(evidence: dict[str,bool]) -> tuple[bool,list[str]]:
    """Return whether every required competency has evidence."""
    # TODO: missing or False evidence must fail the gate.
    raise NotImplementedError
