import sys
from pathlib import Path

def write_error_report(source: str, destination: str) -> int:
    try:
        lines=Path(source).read_text(encoding="utf-8").splitlines()
        errors=[line for line in lines if "ERROR" in line]
        Path(destination).write_text("".join(line+"\n" for line in errors), encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"cannot create report: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python main.py INPUT_LOG OUTPUT_REPORT", file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(write_error_report(sys.argv[1], sys.argv[2]))
