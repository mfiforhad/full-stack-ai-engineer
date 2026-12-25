REQUIRED = {"logic-tests.txt","invariant-checks.txt","money-policy.md","statistics-report.md","debugging-note.md"}
def evidence_complete(names):
    return REQUIRED.issubset(set(names))
