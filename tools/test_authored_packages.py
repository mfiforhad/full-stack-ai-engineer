#!/usr/bin/env python3
"""Run tests for every lesson package declared in DAY-MAP.csv and its lab.

Uses only the Python standard library. Each package is run in a separate
unittest process so identically named test modules cannot collide.
"""
from __future__ import annotations

import csv
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAB_RE = re.compile(r"LAB-\d+")


def run_suite(label: str, start_dir: Path, pattern: str = "test*.py") -> bool:
    command = [
        sys.executable, "-m", "unittest", "discover",
        "-s", str(start_dir.relative_to(ROOT)), "-p", pattern, "-v",
    ]
    print(f"\n=== {label} ===", flush=True)
    env = os.environ.copy()
    solution_dir = start_dir.parent / "solution"
    if solution_dir.is_dir():
        existing = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = str(solution_dir) + (os.pathsep + existing if existing else "")
    result = subprocess.run(command, cwd=ROOT, env=env)
    return result.returncode == 0


def main() -> int:
    day_map = ROOT / "reference" / "DAY-MAP.csv"
    failures: list[str] = []
    tested_lessons = 0
    tested_labs: set[str] = set()

    with day_map.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    for row in rows:
        lesson_path = (row.get("lesson_path") or "").strip()
        if not lesson_path:
            continue
        lesson_readme = ROOT / lesson_path
        lesson_dir = lesson_readme.parent if lesson_readme.name.lower() == "readme.md" else lesson_readme
        test_dir = lesson_dir / "tests"
        day_id = (row.get("day_id") or "UNKNOWN").strip()
        if not test_dir.is_dir() or not any(test_dir.glob("test*.py")):
            failures.append(f"{day_id}: missing lesson tests at {test_dir.relative_to(ROOT)}")
        elif not run_suite(f"{day_id} lesson tests", test_dir):
            failures.append(f"{day_id}: lesson tests failed")
        else:
            tested_lessons += 1

        practical_text = row.get("practical_activity") or ""
        for lab_id in sorted(set(LAB_RE.findall(practical_text))):
            if lab_id in tested_labs:
                continue
            lab_dir = ROOT / "labs" / lab_id.lower()
            if not (lab_dir / "README.md").is_file() or not (lab_dir / "test_lab.py").is_file():
                failures.append(f"{lab_id}: missing README.md or test_lab.py")
                continue
            if not run_suite(f"{lab_id} lab tests", lab_dir, "test_lab.py"):
                failures.append(f"{lab_id}: lab tests failed")
            else:
                tested_labs.add(lab_id)

    print(f"\nTested lesson packages: {tested_lessons}")
    print(f"Tested lab packages: {len(tested_labs)}")
    if failures:
        print("Package test failures:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("All declared authored lesson and lab test suites passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
