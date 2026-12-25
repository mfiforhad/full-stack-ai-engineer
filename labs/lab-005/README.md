# LAB-005 — Commit, branch, merge and recover

**Day:** DAY-005 · **Assessment:** A-001

Use a disposable repository to make one coherent commit, branch an experiment, merge it and recover a deleted file.

## Tasks
1. Initialize Git and create a README plus a .gitignore.
2. Inspect the working tree and diff; stage only intended files.
3. Commit with a useful message.
4. Create a branch, edit the same line in two branches, then resolve the merge conflict.
5. Delete a tracked file and restore it from the previous commit.
6. Explain why a real secret must be revoked or rotated if it is committed.

## Acceptance
- The commit graph shows the branch and merge.
- The conflict is resolved and the final file is correct.
- The deleted file is restored without resetting the branch.
- No real credentials or virtual environments are committed.

Run: python -m unittest discover -s labs/lab-005 -v.
