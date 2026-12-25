from pathlib import Path

def resolve_project_path(project_root: str, requested_path: str) -> Path:
    root = Path(project_root).expanduser().resolve()
    requested = Path(requested_path).expanduser()
    candidate = (requested if requested.is_absolute() else root / requested).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError("requested path must stay inside the project") from exc
    return candidate
