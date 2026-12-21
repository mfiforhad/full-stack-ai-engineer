REQUIRED_CHECKS = ("validation","logic_edges","invariants","money_precision","statistics","independent_explanation")

def evaluate_m02_gate(evidence: dict[str,bool]) -> tuple[bool,list[str]]:
    failed=[name for name in REQUIRED_CHECKS if evidence.get(name) is not True]
    return not failed,failed
