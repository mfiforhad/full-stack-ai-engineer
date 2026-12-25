def unpinned_requirements(lines: list[str]) -> list[str]:
    """Return active requirement lines without an exact == version pin."""
    # TODO: ignore comments and blank lines.
    raise NotImplementedError

def validate_pins(lines: list[str]) -> None:
    """Raise ValueError listing every active requirement without ==."""
    # TODO: use unpinned_requirements.
    raise NotImplementedError
