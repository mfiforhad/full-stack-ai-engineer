#!/usr/bin/env python3
"""Small teaching scanner for staged text files; not a replacement for Gitleaks."""
from __future__ import annotations
import sys
from pathlib import Path
from debug_config import scan_text_for_secrets

def main() -> int:
    failed = False
    for name in sys.argv[1:]:
        path = Path(name)
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for finding in scan_text_for_secrets(text):
            print(f"{path}:{finding['line']}: possible {finding['kind']}")
            failed = True
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
