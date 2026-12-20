# LAB-003 — Build a shell report

**Day:** DAY-003 · **Assessment:** A-001

Filter a log file, sort matching error lines, write a report and count the rows. The task teaches command arguments, pipes, redirection and exit status.

## Steps
1. Read `starter.py` and the supplied Bash starter in the lesson package.
2. Complete the pipeline so it rejects a missing input file, writes sorted matches to `errors.txt` and reports the number of lines.
3. Run the tests in a Bash environment. Add a no-match case and record how your shell reports it.
4. Explain what travels through the pipe and what the exit code tells the caller.

## Acceptance
- Valid input produces sorted output.
- Missing input returns non-zero and writes a useful message to stderr.
- The report is created only in the chosen working directory.
- You can explain stdout, stderr, redirection and the pipeline's exit status.

Run: `python -m unittest discover -s labs/lab-003 -v`. The integration tests require Bash (Git Bash or WSL on Windows).
