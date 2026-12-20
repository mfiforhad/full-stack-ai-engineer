REQUIRED_EVIDENCE = {"setup.log", "git-log.txt", "debug-note.md", "secret-scan.txt"}
def missing_evidence(folder):
    raise NotImplementedError("Return required evidence filenames that are missing.")
