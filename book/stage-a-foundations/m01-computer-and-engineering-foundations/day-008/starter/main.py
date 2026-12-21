REQUIRED_EVIDENCE = ("process_model","safe_paths","reproducible_setup","git_workflow","debugging","secret_hygiene")

def evaluate_gate(evidence: dict[str, bool]) -> tuple[bool, list[str]]:
    """Return (passed, missing_or_failed_evidence_names)."""
    # TODO: require every key and a True value.
    raise NotImplementedError
