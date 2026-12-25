REQUIRED_EVIDENCE = ("process_model","safe_paths","reproducible_setup","git_workflow","debugging","secret_hygiene")

def evaluate_gate(evidence: dict[str, bool]) -> tuple[bool, list[str]]:
    missing=[name for name in REQUIRED_EVIDENCE if evidence.get(name) is not True]
    return (not missing, missing)
