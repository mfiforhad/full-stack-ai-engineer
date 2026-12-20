from pathlib import Path
import stat


def resolve_data_path(project_root, relative_name):
    return (Path(project_root).expanduser().resolve() / relative_name).resolve()


def is_hidden(path):
    return Path(path).name.startswith(".")


def permission_bits(path):
    return stat.S_IMODE(Path(path).stat().st_mode)
