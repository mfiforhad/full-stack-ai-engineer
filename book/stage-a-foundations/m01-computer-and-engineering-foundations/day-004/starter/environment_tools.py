from pathlib import Path

def read_lock_snapshot(path="requirements.lock.txt"):
    raise NotImplementedError("Read non-empty, non-comment lines in order.")

def has_unpinned_requirement(requirement):
    raise NotImplementedError("Accept only name==version for this exercise.")
