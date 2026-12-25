from pathlib import Path


def resolve_data_path(project_root, relative_name):
    """Resolve a data file from a known project root."""
    raise NotImplementedError("Use Path and resolve().")


def is_hidden(path):
    """Use the portable leading-dot convention for this exercise."""
    raise NotImplementedError("Inspect the final path component's name.")


def permission_bits(path):
    """Return the numeric POSIX mode bits; these are not a full Windows ACL."""
    raise NotImplementedError("Use Path.stat().st_mode and stat.S_IMODE.")
