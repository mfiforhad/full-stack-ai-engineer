#!/usr/bin/env python3
"""Curriculum integrity validator for the Full-Stack AI Engineer repository.

The validator is intentionally dependency-free (Python standard library only)
and never fabricates content. It inspects the YAML front matter of generated
lessons, project specifications, labs and assessments, then checks the
curriculum invariants defined in ``reference/curriculum-registry.json``.

Modes
-----
Default / --structural:
    Validates registry integrity, the authoritative planning index
    (``CURRICULUM-INDEX.md``, ``reference/DAY-MAP.csv``,
    ``reference/MODULE-ALLOCATION.csv``), the traceability CSVs, well-formed
    metadata, duplicate IDs, template conformance for anything already generated,
    and internal links. References to not-yet-generated lessons/projects/
    assessments are warnings, so CI can run while the curriculum is still being
    authored. ``--structural`` is an explicit alias for this default mode.

--strict:
    Final validation. Requires exactly 330 continuous lesson IDs (300 core +
    30 extension), the 6+10+10+4 extension split, exactly 12 project
    specifications, complete 25-discipline traceability, resolved references,
    complete planning artifacts and all manifest deliverables. Unfinished
    curriculum fails.

--auto:
    Strict only when ``curriculum_status`` in the registry is ``"complete"``.

Exit codes: 0 = no errors (warnings allowed), 1 = one or more errors,
2 = validator could not run (for example, missing/invalid registry).

Run:  python tools/validate_curriculum.py             (structural)
      python tools/validate_curriculum.py --structural (explicit structural)
      python tools/validate_curriculum.py --strict    (final)
      python tools/validate_curriculum.py --auto
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

DAY_RE = re.compile(r"^DAY-(\d{3})$")
PROJECT_RE = re.compile(r"^P-(\d{3})$")
DISCIPLINE_RE = re.compile(r"^D-(\d{3})$")
LAB_RE = re.compile(r"^LAB-(\d{3})$")
ASSESSMENT_RE = re.compile(r"^A-(\d{3})$")
PROJECT_REF_RE = re.compile(r"^(P-\d{3})(?::(M-\d{2,3}))?$")

ALLOWED_PATHWAYS = {"core", "extension"}
ALLOWED_LESSON_TYPES = {
    "introduction",
    "practice",
    "integration",
    "review",
    "assessment",
    # Accepted legacy aliases documented in LESSON-TEMPLATE.md history.
    "revisit",
    "capstone",
}
ALLOWED_STATUSES = {
    "NOT_STARTED",
    "PLANNED",
    "DRAFTED",
    "REVIEWED",
    "VERIFIED",
    "BLOCKED",
}
ALLOWED_CHECKLIST_APPLIES = {"yes", "no"}
ALLOWED_CHECKLIST_STATUSES = {"planned", "implemented", "verified", "not_applicable"}

LESSON_REQUIRED_FIELDS = [
    "day_id",
    "title",
    "pathway",
    "module",
    "extension_group",
    "mandatory_disciplines",
    "prerequisites",
    "lesson_type",
    "related_projects",
    "practical_exercises",
    "assessment_ids",
    "effort_hours",
    "status",
]

PROJECT_REQUIRED_FIELDS = [
    "project_id",
    "title",
    "status",
    "stages",
    "mandatory_disciplines",
    "related_days",
    "extension_group",
]

ASSESSMENT_REQUIRED_FIELDS = ["assessment_id", "title", "disciplines", "status"]
LAB_REQUIRED_FIELDS = ["lab_id", "title", "disciplines"]

LESSON_SECTION_KEYWORDS = [
    "context",
    "outcomes",
    "prerequisites",
    "independent challenge",
    "testing and debugging",
    "completion criteria",
    "assessment evidence",
    "project connection",
    "references",
]

PROJECT_SECTION_KEYWORDS = [
    "problem brief",
    "learning outcomes",
    "requirements",
    "domain model",
    "data design",
    "api/event contracts",
    "security, privacy and responsible ai",
    "cross-cutting engineering checklist",
    "learning version",
    "engineering version",
    "production-minded version",
    "milestone plan",
    "test strategy",
    "assessment",
    "defense questions",
    "references",
]

EXPECTED_CHECKLIST_CONCERNS = [
    "accessibility and inclusive design",
    "internationalization and localization",
    "feature flags and rollback",
    "software supply-chain security and sbom",
    "chaos engineering and recovery",
    "finops and cost optimization",
    "data governance and provenance",
    "privacy engineering",
    "ai risk assessment and red teaming",
    "human-in-the-loop approval",
    "ai observability and tracing",
]

MANIFEST_PATH = "agent-spec/OUTPUT-MANIFEST.md"
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
PATH_TOKEN_RE = re.compile(
    r"^(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.(?:md|csv|json|ya?ml|py)$"
)
INFRASTRUCTURE_PREFIXES = ("tools/", ".github/")

# Fallback used only if OUTPUT-MANIFEST.md cannot be parsed.
MANIFEST_FILES = [
    "reference/curriculum-registry.json",
    "CURRICULUM-INDEX.md",
    "reference/DAY-MAP.csv",
    "reference/MODULE-ALLOCATION.csv",
    "reference/SOURCE-AUDIT.md",
    "reference/topic-traceability.csv",
    "reference/project-traceability.csv",
    "reference/requirement-traceability.csv",
    "projects/PROJECT-INDEX.md",
    "projects/PROJECT-DAY-TRACEABILITY.csv",
    "reference/SOURCE-DECISIONS.md",
    "book/00-start-here/README.md",
    "book/00-start-here/ENVIRONMENT-SETUP.md",
    "book/00-start-here/GIT-AND-CLI-GUIDE.md",
    "book/00-start-here/DEBUGGING-GUIDE.md",
    "book/00-start-here/ASSESSMENT-GUIDE.md",
    "book/00-start-here/SAFETY-AND-PRIVACY.md",
    "reference/COURSE-RELEASE-NOTES.md",
    "reference/VERIFIED-TECHNOLOGY-MATRIX.md",
    "reference/FINAL-TRACEABILITY-REPORT.md",
]

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".pytest_cache"}
LINK_SCHEMES = ("http://", "https://", "mailto:", "tel:")


@dataclass
class Issue:
    level: str
    code: str
    path: str
    message: str


@dataclass
class Report:
    strict: bool
    issues: list[Issue] = field(default_factory=list)

    def error(self, code: str, path: Any, message: str) -> None:
        self.issues.append(Issue("ERROR", code, str(path), message))

    def warning(self, code: str, path: Any, message: str) -> None:
        self.issues.append(Issue("WARNING", code, str(path), message))

    def ref(self, code: str, path: Any, message: str) -> None:
        """Strict mode makes a not-yet-ready reference an error."""
        if self.strict:
            self.error(code, path, message)
        else:
            self.warning(code, path, message)

    @property
    def error_count(self) -> int:
        return sum(1 for i in self.issues if i.level == "ERROR")

    @property
    def warning_count(self) -> int:
        return sum(1 for i in self.issues if i.level == "WARNING")


# ---------------------------------------------------------------------------
# Minimal YAML front-matter parser (subset sufficient for curriculum metadata).
# ---------------------------------------------------------------------------


def _strip_inline_comment(value: str) -> str:
    out: list[str] = []
    quote: str | None = None
    for i, ch in enumerate(value):
        if ch in "\"'":
            if quote is None:
                quote = ch
            elif quote == ch:
                quote = None
        if ch == "#" and quote is None and (i == 0 or value[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).strip()


def _parse_scalar(raw: str) -> Any:
    raw = _strip_inline_comment(raw).strip()
    if raw == "":
        return None
    lowered = raw.lower()
    if lowered in ("null", "none", "~"):
        return None
    if lowered in ("true", "false"):
        return lowered == "true"
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in inner.split(",") if part.strip()]
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    if re.fullmatch(r"-?\d+\.\d+", raw):
        return float(raw)
    return raw


def parse_front_matter(lines: list[str]) -> dict[str, Any]:
    data: dict[str, Any] = {}
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line.startswith((" ", "\t")):
            i += 1
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            i += 1
            continue
        key, rest = match.group(1), match.group(2)
        if _strip_inline_comment(rest).strip() == "":
            items: list[Any] = []
            j = i + 1
            while j < n:
                stripped = lines[j].strip()
                if stripped == "":
                    j += 1
                    continue
                if stripped.startswith("-"):
                    items.append(_parse_scalar(stripped[1:].strip()))
                    j += 1
                    continue
                break
            data[key] = items if items else None
            i = j
            continue
        data[key] = _parse_scalar(rest)
        i += 1
    return data


def split_front_matter(text: str) -> tuple[dict[str, Any], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        return {}, text
    meta = parse_front_matter(lines[1:end])
    body = "\n".join(lines[end + 1 :])
    return meta, body


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def load_document(path: Path) -> tuple[dict[str, Any], str]:
    return split_front_matter(read_text(path))


def as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def as_str_list(value: Any) -> list[str]:
    return [str(item).strip() for item in as_list(value) if str(item).strip() != ""]


def iter_markdown(root: Path, subdir: str) -> list[Path]:
    base = root / subdir
    if not base.is_dir():
        return []
    files: list[Path] = []
    for path in base.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return sorted(files)


def status_upper(value: Any) -> str:
    return str(value).strip().upper() if value is not None else ""


def find_checklist_rows(body: str) -> dict[int, dict[str, str]]:
    rows: dict[int, dict[str, str]] = {}
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 6 or not re.fullmatch(r"\d{1,2}", cells[0]):
            continue
        rows[int(cells[0])] = {
            "concern": cells[1],
            "disciplines": cells[2],
            "applies": cells[3].lower(),
            "status": cells[4].lower(),
            "evidence": cells[5],
        }
    return rows


def strip_code(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def resolve_link_target(target: str) -> str | None:
    target = target.strip()
    if not target:
        return None
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")]
    elif " " in target:
        target = target.split()[0]
    lowered = target.lower()
    if lowered.startswith(LINK_SCHEMES) or target.startswith("#"):
        return None
    if "://" in target:
        return None
    target = target.split("#", 1)[0].split("?", 1)[0]
    return target or None


# ---------------------------------------------------------------------------
# Collected content
# ---------------------------------------------------------------------------


@dataclass
class Content:
    lessons: dict[str, dict[str, Any]] = field(default_factory=dict)
    lesson_paths: dict[str, Path] = field(default_factory=dict)
    lesson_bodies: dict[str, str] = field(default_factory=dict)
    projects: dict[str, dict[str, Any]] = field(default_factory=dict)
    project_paths: dict[str, Path] = field(default_factory=dict)
    project_bodies: dict[str, str] = field(default_factory=dict)
    project_spec_paths: list[Path] = field(default_factory=list)
    assessments: dict[str, dict[str, Any]] = field(default_factory=dict)
    assessment_paths: dict[str, Path] = field(default_factory=dict)
    labs: dict[str, dict[str, Any]] = field(default_factory=dict)
    lab_paths: dict[str, Path] = field(default_factory=dict)

    def collect(self, root: Path, report: Report) -> None:
        for path in iter_markdown(root, "book"):
            meta, body = load_document(path)
            day_id = meta.get("day_id")
            if not day_id:
                continue
            key = str(day_id)
            if key in self.lessons:
                report.error(
                    "DUPLICATE_DAY_ID",
                    path,
                    f"day_id {key} already defined in {self.lesson_paths[key]}",
                )
                continue
            self.lessons[key] = meta
            self.lesson_paths[key] = path
            self.lesson_bodies[key] = body

        for path in iter_markdown(root, "projects"):
            meta, body = load_document(path)
            if path.name != "PROJECT-SPEC.md":
                continue
            self.project_spec_paths.append(path)
            project_id = meta.get("project_id")
            if not project_id:
                continue
            key = str(project_id)
            if key in self.projects:
                report.error(
                    "DUPLICATE_PROJECT_ID",
                    path,
                    f"project_id {key} already defined in {self.project_paths[key]}",
                )
                continue
            self.projects[key] = meta
            self.project_paths[key] = path
            self.project_bodies[key] = body

        for path in iter_markdown(root, "assessments"):
            meta, _ = load_document(path)
            assessment_id = meta.get("assessment_id")
            if not assessment_id:
                continue
            key = str(assessment_id)
            if key in self.assessments:
                report.error(
                    "DUPLICATE_ASSESSMENT_ID",
                    path,
                    f"assessment_id {key} already defined in {self.assessment_paths[key]}",
                )
                continue
            self.assessments[key] = meta
            self.assessment_paths[key] = path

        for path in iter_markdown(root, "labs"):
            meta, _ = load_document(path)
            lab_id = meta.get("lab_id")
            if not lab_id:
                continue
            key = str(lab_id)
            if key in self.labs:
                report.error(
                    "DUPLICATE_LAB_ID",
                    path,
                    f"lab_id {key} already defined in {self.lab_paths[key]}",
                )
                continue
            self.labs[key] = meta
            self.lab_paths[key] = path


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def load_registry(root: Path) -> dict[str, Any] | None:
    path = root / "reference" / "curriculum-registry.json"
    if not path.is_file():
        return None
    try:
        return json.loads(read_text(path))
    except json.JSONDecodeError:
        return None


def validate_registry(registry: dict[str, Any], root: Path, report: Report) -> None:
    path = root / "reference" / "curriculum-registry.json"
    if registry.get("schema_version") != 1:
        report.error("REGISTRY_SCHEMA", path, "schema_version must be 1")

    counts = registry.get("counts", {})
    expected = {
        "core_days": 300,
        "extension_days": 30,
        "total_days": 330,
        "projects": 12,
        "disciplines": 25,
    }
    for key, value in expected.items():
        if counts.get(key) != value:
            report.error(
                "REGISTRY_COUNT",
                path,
                f"counts.{key} must be {value}, found {counts.get(key)!r}",
            )

    allocation = registry.get("extension_allocation", {})
    total = 0
    for group, days in (("A", 6), ("B", 10), ("C", 10), ("D", 4)):
        entry = allocation.get(group)
        if not isinstance(entry, dict) or entry.get("days") != days:
            report.error(
                "REGISTRY_EXTENSION",
                path,
                f"extension group {group} must be {days} days",
            )
        else:
            total += entry["days"]
    if total != counts.get("extension_days", 30):
        report.error(
            "REGISTRY_EXTENSION",
            path,
            f"extension allocation sums to {total}, expected 30",
        )

    disciplines = registry.get("disciplines", [])
    if not isinstance(disciplines, list) or len(disciplines) != 25:
        report.error("REGISTRY_DISCIPLINES", path, "exactly 25 disciplines are required")
        disciplines = []
    seen_disciplines: set[str] = set()
    for entry in disciplines:
        disc_id = str(entry.get("id", ""))
        if not DISCIPLINE_RE.match(disc_id):
            report.error("REGISTRY_DISCIPLINES", path, f"invalid discipline id {disc_id!r}")
        if disc_id in seen_disciplines:
            report.error("DUPLICATE_DISCIPLINE_ID", path, f"duplicate discipline {disc_id}")
        seen_disciplines.add(disc_id)
        if not str(entry.get("name", "")).strip():
            report.error("REGISTRY_DISCIPLINES", path, f"discipline {disc_id} has no name")
    expected_disc = {f"D-{i:03d}" for i in range(1, 26)}
    if seen_disciplines != expected_disc:
        missing = sorted(expected_disc - seen_disciplines)
        extra = sorted(seen_disciplines - expected_disc)
        report.error(
            "REGISTRY_DISCIPLINES",
            path,
            f"discipline IDs must be D-001..D-025; missing={missing} extra={extra}",
        )

    projects = registry.get("projects", [])
    if not isinstance(projects, list) or len(projects) != 12:
        report.error("REGISTRY_PROJECTS", path, "exactly 12 projects are required")
        projects = []
    seen_projects: set[str] = set()
    for entry in projects:
        project_id = str(entry.get("id", ""))
        if not PROJECT_RE.match(project_id):
            report.error("REGISTRY_PROJECTS", path, f"invalid project id {project_id!r}")
        if project_id in seen_projects:
            report.error("DUPLICATE_PROJECT_ID", path, f"duplicate project {project_id}")
        seen_projects.add(project_id)
        if not str(entry.get("name", "")).strip():
            report.error("REGISTRY_PROJECTS", path, f"project {project_id} has no name")
    expected_projects = {f"P-{i:03d}" for i in range(1, 13)}
    if seen_projects != expected_projects:
        missing = sorted(expected_projects - seen_projects)
        extra = sorted(seen_projects - expected_projects)
        report.error(
            "REGISTRY_PROJECTS",
            path,
            f"project IDs must be P-001..P-012; missing={missing} extra={extra}",
        )

    modules = registry.get("core_modules", [])
    if not isinstance(modules, list) or len(modules) != 20:
        report.error("REGISTRY_MODULES", path, "exactly 20 core modules are required")
    elif all(isinstance(m.get("days"), int) for m in modules):
        core_total = sum(int(m["days"]) for m in modules)
        if core_total != counts.get("core_days", 300):
            report.error(
                "REGISTRY_MODULES",
                path,
                f"core module days sum to {core_total}, expected {counts.get('core_days', 300)}",
            )
        declared = registry.get("core_module_days_total")
        if declared is not None and declared != core_total:
            report.error(
                "REGISTRY_MODULES",
                path,
                f"core_module_days_total is {declared}, but module days sum to {core_total}",
            )
        next_day = 1
        for m in modules:
            start = m.get("start_day")
            end = m.get("end_day")
            if start is not None and start != f"DAY-{next_day:03d}":
                report.error(
                    "REGISTRY_MODULES",
                    path,
                    f"module {m.get('id')} start_day {start!r} breaks continuity at DAY-{next_day:03d}",
                )
            if end is not None and end != f"DAY-{next_day + int(m['days']) - 1:03d}":
                report.error(
                    "REGISTRY_MODULES",
                    path,
                    f"module {m.get('id')} end_day {end!r} disagrees with day count",
                )
            next_day += int(m["days"])

    ext_modules = registry.get("extension_modules", [])
    if ext_modules is not None and not isinstance(ext_modules, list):
        report.error("REGISTRY_EXTENSION", path, "extension_modules must be a list")
    elif ext_modules:
        seen_groups = {}
        for entry in ext_modules:
            group = entry.get("group")
            seen_groups[group] = entry.get("days")
            if group in ("A", "B", "C", "D") and entry.get("days") != ({"A": 6, "B": 10, "C": 10, "D": 4}[group]):
                report.error(
                    "REGISTRY_EXTENSION",
                    path,
                    f"extension_modules group {group} has wrong day count {entry.get('days')!r}",
                )
        if set(seen_groups) != {"A", "B", "C", "D"}:
            report.error(
                "REGISTRY_EXTENSION",
                path,
                "extension_modules must define groups A, B, C and D exactly once",
            )


def validate_lessons(
    content: Content, registry: dict[str, Any], report: Report
) -> tuple[int, int, dict[str, int]]:
    known_disciplines = {str(d["id"]) for d in registry.get("disciplines", [])}
    known_projects = {str(p["id"]) for p in registry.get("projects", [])}
    all_day_ids = {f"DAY-{i:03d}" for i in range(1, 331)}
    core = 0
    extension = 0
    group_counts = {"A": 0, "B": 0, "C": 0, "D": 0}

    for day_id, meta in sorted(content.lessons.items()):
        path = content.lesson_paths[day_id]
        for name in LESSON_REQUIRED_FIELDS:
            if name not in meta:
                report.error(
                    "LESSON_METADATA",
                    path,
                    f"{day_id}: missing required field '{name}'",
                )
        if not DAY_RE.match(day_id):
            report.error("LESSON_ID", path, f"invalid day_id {day_id!r}; expected DAY-NNN")
        if not str(meta.get("title", "")).strip():
            report.error("LESSON_METADATA", path, f"{day_id}: title must be non-empty")

        pathway = str(meta.get("pathway", "")).strip().lower()
        if pathway not in ALLOWED_PATHWAYS:
            report.error(
                "LESSON_PATHWAY",
                path,
                f"{day_id}: pathway must be one of {sorted(ALLOWED_PATHWAYS)}",
            )

        module = meta.get("module")
        group = meta.get("extension_group")
        if pathway == "core":
            core += 1
            if not isinstance(module, int) or not 1 <= module <= 20:
                report.error(
                    "LESSON_MODULE",
                    path,
                    f"{day_id}: core module must be an integer 1-20",
                )
            if group is not None:
                report.error(
                    "LESSON_EXTENSION",
                    path,
                    f"{day_id}: core lesson must have extension_group: null",
                )
        elif pathway == "extension":
            extension += 1
            if module != 0:
                report.error(
                    "LESSON_MODULE",
                    path,
                    f"{day_id}: extension lesson must use module: 0",
                )
            if group not in group_counts:
                report.error(
                    "LESSON_EXTENSION",
                    path,
                    f"{day_id}: extension_group must be A, B, C or D",
                )
            else:
                group_counts[group] += 1

        for disc in as_str_list(meta.get("mandatory_disciplines")):
            if not DISCIPLINE_RE.match(disc):
                report.error("LESSON_DISCIPLINE", path, f"{day_id}: invalid discipline id {disc!r}")
            elif disc not in known_disciplines:
                report.error("LESSON_DISCIPLINE", path, f"{day_id}: unknown discipline {disc}")
        if len(set(as_str_list(meta.get("mandatory_disciplines")))) != len(
            as_str_list(meta.get("mandatory_disciplines"))
        ):
            report.warning(
                "LESSON_DISCIPLINE",
                path,
                f"{day_id}: duplicate discipline IDs in metadata",
            )

        for prereq in as_str_list(meta.get("prerequisites")):
            if not DAY_RE.match(prereq):
                report.error("PREREQUISITE_ID", path, f"{day_id}: invalid prerequisite {prereq!r}")
            elif prereq not in content.lessons:
                if prereq in all_day_ids:
                    report.ref(
                        "PREREQUISITE_MISSING",
                        path,
                        f"{day_id}: prerequisite {prereq} is not generated yet",
                    )
                else:
                    report.error(
                        "PREREQUISITE_ID",
                        path,
                        f"{day_id}: prerequisite {prereq} is outside DAY-001..DAY-330",
                    )

        lesson_type = str(meta.get("lesson_type", "")).strip().lower()
        if lesson_type not in ALLOWED_LESSON_TYPES:
            report.error(
                "LESSON_TYPE",
                path,
                f"{day_id}: lesson_type must be one of {sorted(ALLOWED_LESSON_TYPES)}",
            )

        for ref in as_str_list(meta.get("related_projects")):
            match = PROJECT_REF_RE.match(ref)
            if not match:
                report.error("PROJECT_REF", path, f"{day_id}: invalid project reference {ref!r}")
            elif match.group(1) not in known_projects:
                report.error("PROJECT_REF", path, f"{day_id}: unknown project {match.group(1)}")

        for lab in as_str_list(meta.get("practical_exercises")):
            if not LAB_RE.match(lab):
                report.error("LAB_REF", path, f"{day_id}: invalid lab id {lab!r}")
            elif lab not in content.labs:
                report.ref("LAB_MISSING", path, f"{day_id}: lab {lab} is not generated yet")

        for assessment in as_str_list(meta.get("assessment_ids")):
            if not ASSESSMENT_RE.match(assessment):
                report.error(
                    "ASSESSMENT_REF",
                    path,
                    f"{day_id}: invalid assessment id {assessment!r}",
                )
            elif assessment not in content.assessments:
                report.ref(
                    "ASSESSMENT_MISSING",
                    path,
                    f"{day_id}: assessment {assessment} is not generated yet",
                )

        effort = meta.get("effort_hours")
        if not isinstance(effort, (int, float)) or effort <= 0:
            report.error(
                "LESSON_EFFORT",
                path,
                f"{day_id}: effort_hours must be a positive number",
            )

        status = status_upper(meta.get("status"))
        if status not in ALLOWED_STATUSES:
            report.error(
                "LESSON_STATUS",
                path,
                f"{day_id}: status must be one of {sorted(ALLOWED_STATUSES)}",
            )

        body = content.lesson_bodies[day_id].lower()
        for keyword in LESSON_SECTION_KEYWORDS:
            if keyword not in body:
                report.ref(
                    "LESSON_TEMPLATE",
                    path,
                    f"{day_id}: missing expected section keyword '{keyword}'",
                )

    if core + extension > 0 and (core > 300 or extension > 30):
        report.error(
            "LESSON_COUNTS",
            "book/",
            f"core={core} (max 300), extension={extension} (max 30)",
        )
    return core, extension, group_counts


def validate_projects(
    content: Content, registry: dict[str, Any], report: Report
) -> None:
    known_disciplines = {str(d["id"]) for d in registry.get("disciplines", [])}
    all_day_ids = {f"DAY-{i:03d}" for i in range(1, 331)}

    for project_id, meta in sorted(content.projects.items()):
        path = content.project_paths[project_id]
        for name in PROJECT_REQUIRED_FIELDS:
            if name not in meta:
                report.error(
                    "PROJECT_METADATA",
                    path,
                    f"{project_id}: missing required field '{name}'",
                )
        if not PROJECT_RE.match(project_id):
            report.error("PROJECT_ID", path, f"invalid project_id {project_id!r}")
        if not str(meta.get("title", "")).strip():
            report.error("PROJECT_METADATA", path, f"{project_id}: title must be non-empty")

        status = status_upper(meta.get("status"))
        if status not in ALLOWED_STATUSES:
            report.error(
                "PROJECT_STATUS",
                path,
                f"{project_id}: status must be one of {sorted(ALLOWED_STATUSES)}",
            )

        stages = {str(s).strip().lower() for s in as_list(meta.get("stages"))}
        required_stages = {"learning", "engineering", "production"}
        if not required_stages.issubset(stages):
            missing = sorted(required_stages - stages)
            report.error(
                "PROJECT_STAGES",
                path,
                f"{project_id}: missing stages {missing}",
            )

        for disc in as_str_list(meta.get("mandatory_disciplines")):
            if disc not in known_disciplines:
                report.error("PROJECT_DISCIPLINE", path, f"{project_id}: unknown discipline {disc}")

        for day in as_str_list(meta.get("related_days")):
            if not DAY_RE.match(day):
                report.error("PROJECT_DAY", path, f"{project_id}: invalid day id {day!r}")
            elif day not in content.lessons:
                if day in all_day_ids:
                    report.ref(
                        "PROJECT_DAY_MISSING",
                        path,
                        f"{project_id}: related day {day} is not generated yet",
                    )
                else:
                    report.error(
                        "PROJECT_DAY",
                        path,
                        f"{project_id}: related day {day} is outside DAY-001..DAY-330",
                    )

        group = meta.get("extension_group")
        if group is not None and group not in {"A", "B", "C", "D"}:
            report.error(
                "PROJECT_EXTENSION",
                path,
                f"{project_id}: extension_group must be null, A, B, C or D",
            )

        body = content.project_bodies[project_id].lower()
        for keyword in PROJECT_SECTION_KEYWORDS:
            if keyword not in body:
                report.ref(
                    "PROJECT_TEMPLATE",
                    path,
                    f"{project_id}: missing expected section keyword '{keyword}'",
                )

        rows = find_checklist_rows(content.project_bodies[project_id])
        if not rows:
            report.ref(
                "PROJECT_CHECKLIST",
                path,
                f"{project_id}: cross-cutting engineering checklist not found",
            )
        else:
            validate_checklist(project_id, status, rows, path, report)


def validate_checklist(
    project_id: str,
    project_status: str,
    rows: dict[int, dict[str, str]],
    path: Path,
    report: Report,
) -> None:
    missing = [n for n in range(1, len(EXPECTED_CHECKLIST_CONCERNS) + 1) if n not in rows]
    if missing:
        report.ref(
            "PROJECT_CHECKLIST",
            path,
            f"{project_id}: checklist rows missing for items {missing}",
        )
    elif len(rows) > len(EXPECTED_CHECKLIST_CONCERNS):
        report.warning(
            "PROJECT_CHECKLIST",
            path,
            f"{project_id}: unexpected extra checklist rows",
        )

    for number, concern in enumerate(EXPECTED_CHECKLIST_CONCERNS, start=1):
        row = rows.get(number)
        if row is None:
            continue
        if concern not in row["concern"].lower():
            report.warning(
                "PROJECT_CHECKLIST",
                path,
                f"{project_id}: row {number} should describe '{concern}'",
            )
        applies = row["applies"].strip()
        status = row["status"].strip()
        evidence = row["evidence"].strip()
        if applies not in ALLOWED_CHECKLIST_APPLIES:
            report.error(
                "PROJECT_CHECKLIST",
                path,
                f"{project_id}: row {number} 'applies' must be yes/no",
            )
        if status not in ALLOWED_CHECKLIST_STATUSES:
            report.error(
                "PROJECT_CHECKLIST",
                path,
                f"{project_id}: row {number} status must be one of "
                f"{sorted(ALLOWED_CHECKLIST_STATUSES)}",
            )
            continue
        if applies == "no" and status != "not_applicable":
            report.warning(
                "PROJECT_CHECKLIST",
                path,
                f"{project_id}: row {number} is not applicable but status is '{status}'",
            )
        if status == "not_applicable" and not evidence:
            report.ref(
                "PROJECT_CHECKLIST_EVIDENCE",
                path,
                f"{project_id}: row {number} needs a justification for not_applicable",
            )
        if status in {"implemented", "verified"} and not evidence:
            report.ref(
                "PROJECT_CHECKLIST_EVIDENCE",
                path,
                f"{project_id}: row {number} is '{status}' but has no concrete evidence",
            )
        if (
            project_status == "VERIFIED"
            and applies == "yes"
            and status in {"planned", "implemented"}
        ):
            report.ref(
                "PROJECT_NOT_COMPLETE",
                path,
                f"{project_id}: project is VERIFIED but checklist row {number} is '{status}'",
            )


def validate_assessments_and_labs(
    content: Content, registry: dict[str, Any], report: Report
) -> None:
    known_disciplines = {str(d["id"]) for d in registry.get("disciplines", [])}
    for assessment_id, meta in sorted(content.assessments.items()):
        path = content.assessment_paths[assessment_id]
        for name in ASSESSMENT_REQUIRED_FIELDS:
            if name not in meta:
                report.error(
                    "ASSESSMENT_METADATA",
                    path,
                    f"{assessment_id}: missing required field '{name}'",
                )
        if not ASSESSMENT_RE.match(assessment_id):
            report.error("ASSESSMENT_ID", path, f"invalid assessment_id {assessment_id!r}")
        status = status_upper(meta.get("status"))
        if status not in ALLOWED_STATUSES:
            report.error(
                "ASSESSMENT_STATUS",
                path,
                f"{assessment_id}: status must be one of {sorted(ALLOWED_STATUSES)}",
            )
        for disc in as_str_list(meta.get("disciplines")):
            if disc not in known_disciplines:
                report.error(
                    "ASSESSMENT_DISCIPLINE",
                    path,
                    f"{assessment_id}: unknown discipline {disc}",
                )

    for lab_id, meta in sorted(content.labs.items()):
        path = content.lab_paths[lab_id]
        for name in LAB_REQUIRED_FIELDS:
            if name not in meta:
                report.error("LAB_METADATA", path, f"{lab_id}: missing required field '{name}'")
        if not LAB_RE.match(lab_id):
            report.error("LAB_ID", path, f"invalid lab_id {lab_id!r}")
        for disc in as_str_list(meta.get("disciplines")):
            if disc not in known_disciplines:
                report.error("LAB_DISCIPLINE", path, f"{lab_id}: unknown discipline {disc}")


def validate_strict_counts(
    content: Content, registry: dict[str, Any], report: Report, core: int, extension: int,
    group_counts: dict[str, int],
) -> None:
    if not report.strict:
        return
    expected = {f"DAY-{i:03d}" for i in range(1, 331)}
    actual = set(content.lessons)
    if actual != expected:
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        report.error(
            "DAY_COUNT",
            "book/",
            f"expected exactly DAY-001..DAY-330; missing={len(missing)} "
            f"{missing[:5]}{'...' if len(missing) > 5 else ''} extra={extra}",
        )
    if core != 300:
        report.error("CORE_COUNT", "book/", f"expected 300 core days, found {core}")
    if extension != 30:
        report.error("EXTENSION_COUNT", "book/", f"expected 30 extension days, found {extension}")
    expected_groups = {"A": 6, "B": 10, "C": 10, "D": 4}
    for group, count in expected_groups.items():
        if group_counts.get(group) != count:
            report.error(
                "EXTENSION_ALLOCATION",
                "book/",
                f"extension group {group} expected {count} days, found {group_counts.get(group)}",
            )

    expected_projects = {str(p["id"]) for p in registry.get("projects", [])}
    spec_ids: set[str] = set()
    for path in content.project_spec_paths:
        meta, _ = load_document(path)
        if meta.get("project_id"):
            spec_ids.add(str(meta["project_id"]))
    if len(content.project_spec_paths) != 12:
        report.error(
            "PROJECT_SPEC_COUNT",
            "projects/",
            f"expected 12 PROJECT-SPEC.md files, found {len(content.project_spec_paths)}",
        )
    if spec_ids != expected_projects:
        report.error(
            "PROJECT_SPEC_IDS",
            "projects/",
            f"project specs must cover P-001..P-012; missing={sorted(expected_projects - spec_ids)}",
        )


def validate_traceability(
    root: Path, content: Content, registry: dict[str, Any], report: Report
) -> None:
    path = root / "reference" / "topic-traceability.csv"
    if not path.is_file():
        report.ref(
            "TRACEABILITY_MISSING",
            path,
            "discipline traceability CSV is required for final validation",
        )
        return

    known_disciplines = {str(d["id"]) for d in registry.get("disciplines", [])}
    known_projects = {str(p["id"]) for p in registry.get("projects", [])}
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            rows = list(reader)
            fieldnames = reader.fieldnames or []
    except OSError as exc:
        report.error("TRACEABILITY_READ", path, f"cannot read CSV: {exc}")
        return

    required_columns = {"discipline_id", "lesson_ids", "practical_ids", "assessment_ids"}
    missing_columns = required_columns - set(fieldnames)
    if missing_columns:
        report.error(
            "TRACEABILITY_COLUMNS",
            path,
            f"missing required columns {sorted(missing_columns)}",
        )
        return

    seen: dict[str, dict[str, str]] = {}
    for index, row in enumerate(rows, start=2):
        disc_id = (row.get("discipline_id") or "").strip()
        if disc_id in seen:
            report.error(
                "DUPLICATE_TRACEABILITY",
                path,
                f"line {index}: discipline {disc_id} appears more than once",
            )
        seen[disc_id] = row

    def split_ids(value: str | None) -> list[str]:
        if not value:
            return []
        parts = re.split(r"[;,]", value)
        return [part.strip() for part in parts if part.strip()]

    for disc_id in sorted(known_disciplines):
        row = seen.get(disc_id)
        if row is None:
            report.ref(
                "TRACEABILITY_ROW",
                path,
                f"missing traceability row for discipline {disc_id}",
            )
            continue
        for column, collection in (
            ("lesson_ids", content.lessons),
            ("practical_ids", content.labs),
            ("assessment_ids", content.assessments),
        ):
            ids = split_ids(row.get(column))
            if not ids:
                report.ref(
                    "TRACEABILITY_EMPTY",
                    path,
                    f"{disc_id}: {column} must not be empty",
                )
                continue
            for item in ids:
                if item not in collection:
                    report.ref(
                        "TRACEABILITY_REF",
                        path,
                        f"{disc_id}: {column} references unknown ID {item}",
                    )
        for item in split_ids(row.get("project_ids")):
            if item not in known_projects:
                report.error(
                    "TRACEABILITY_REF",
                    path,
                    f"{disc_id}: project_ids references unknown project {item}",
                )


def validate_planning_artifacts(
    root: Path, registry: dict[str, Any], report: Report
) -> None:
    """Validate the authoritative planning index and traceability files.

    Missing planning artifacts are warnings in structural mode (so authoring can
    proceed) and errors in strict mode. Content defects in an artifact that does
    exist are always errors, because these files are the machine-readable source
    of truth for the 330-day index.
    """
    validate_day_map(root, registry, report)
    validate_module_allocation(root, registry, report)
    validate_index_document(root, report)
    validate_project_traceability(root, registry, report)
    validate_requirement_traceability(root, report)


def _read_csv(path: Path, report: Report, code: str) -> tuple[list[str], list[dict[str, str]]] | None:
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            rows = list(reader)
            return reader.fieldnames or [], rows
    except OSError as exc:
        report.error(code, path, f"cannot read CSV: {exc}")
        return None


def validate_day_map(root: Path, registry: dict[str, Any], report: Report) -> None:
    path = root / "reference" / "DAY-MAP.csv"
    if not path.is_file():
        report.ref("PLANNING_MISSING", "reference/DAY-MAP.csv", "day map CSV is required")
        return
    parsed = _read_csv(path, report, "DAY_MAP_READ")
    if parsed is None:
        return
    fieldnames, rows = parsed
    required = {
        "day_id",
        "pathway",
        "module_id",
        "lesson_type",
        "study_hours",
        "assessment_id",
        "project_ids",
        "mandatory_discipline_ids",
    }
    missing = required - set(fieldnames)
    if missing:
        report.error("DAY_MAP_COLUMNS", path, f"missing required columns {sorted(missing)}")
        return
    if not rows:
        report.ref("DAY_MAP_EMPTY", path, "day map has no rows yet")
        return

    known_disciplines = {str(d["id"]) for d in registry.get("disciplines", [])}
    known_projects = {str(p["id"]) for p in registry.get("projects", [])}
    expected_days = [f"DAY-{i:03d}" for i in range(1, 331)]
    seen_days: list[str] = []
    core = extension = 0
    groups = {"A": 0, "B": 0, "C": 0, "D": 0}
    for index, row in enumerate(rows, start=2):
        day_id = (row.get("day_id") or "").strip()
        if not DAY_RE.match(day_id):
            report.error("DAY_MAP_ID", path, f"line {index}: invalid day_id {day_id!r}")
            continue
        if day_id in seen_days:
            report.error("DAY_MAP_DUPLICATE", path, f"line {index}: duplicate day_id {day_id}")
        seen_days.append(day_id)
        pathway = (row.get("pathway") or "").strip().lower()
        if pathway == "core":
            core += 1
        elif pathway == "extension":
            extension += 1
            module_id = (row.get("module_id") or "").strip()
            group = module_id[-1] if module_id.startswith("EXT-") else ""
            if group in groups:
                groups[group] += 1
            else:
                report.error(
                    "DAY_MAP_MODULE", path, f"line {index}: extension module {module_id!r} unknown"
                )
        else:
            report.error("DAY_MAP_PATHWAY", path, f"line {index}: invalid pathway {pathway!r}")
        lesson_type = (row.get("lesson_type") or "").strip().lower()
        if lesson_type not in ALLOWED_LESSON_TYPES:
            report.error(
                "DAY_MAP_LESSON_TYPE", path, f"line {index}: invalid lesson_type {lesson_type!r}"
            )
        assessment = (row.get("assessment_id") or "").strip()
        if not ASSESSMENT_RE.match(assessment):
            report.error(
                "DAY_MAP_ASSESSMENT", path, f"line {index}: invalid assessment_id {assessment!r}"
            )
        hours = (row.get("study_hours") or "").strip()
        try:
            if float(hours) <= 0:
                raise ValueError
        except ValueError:
            report.error("DAY_MAP_HOURS", path, f"line {index}: study_hours must be positive")
        for disc in _split_ids(row.get("mandatory_discipline_ids")):
            if disc not in known_disciplines:
                report.error("DAY_MAP_DISCIPLINE", path, f"line {index}: unknown discipline {disc}")
        for project in _split_ids(row.get("project_ids")):
            base = project.split(":", 1)[0]
            if base not in known_projects:
                report.error("DAY_MAP_PROJECT", path, f"line {index}: unknown project {base}")

    if seen_days != expected_days:
        report.error(
            "DAY_MAP_SEQUENCE", path, "day_id column must be exactly DAY-001..DAY-330 in order"
        )
    if core != 300:
        report.error("DAY_MAP_CORE", path, f"expected 300 core rows, found {core}")
    if extension != 30:
        report.error("DAY_MAP_EXTENSION", path, f"expected 30 extension rows, found {extension}")
    for group, count in (("A", 6), ("B", 10), ("C", 10), ("D", 4)):
        if groups[group] != count:
            report.error(
                "DAY_MAP_ALLOCATION", path, f"extension group {group} expected {count}, found {groups[group]}"
            )


def _split_ids(value: str | None) -> list[str]:
    if not value:
        return []
    return [part.strip() for part in re.split(r"[;,]", value) if part.strip()]


def validate_module_allocation(
    root: Path, registry: dict[str, Any], report: Report
) -> None:
    path = root / "reference" / "MODULE-ALLOCATION.csv"
    if not path.is_file():
        report.ref(
            "PLANNING_MISSING", "reference/MODULE-ALLOCATION.csv", "module allocation is required"
        )
        return
    parsed = _read_csv(path, report, "MODULE_ALLOCATION_READ")
    if parsed is None:
        return
    fieldnames, rows = parsed
    required = {"module_id", "pathway", "day_count"}
    missing = required - set(fieldnames)
    if missing:
        report.error("MODULE_ALLOCATION_COLUMNS", path, f"missing columns {sorted(missing)}")
        return
    if not rows:
        report.ref("MODULE_ALLOCATION_EMPTY", path, "module allocation has no rows yet")
        return
    core = extension = 0
    core_modules = extension_modules = 0
    for index, row in enumerate(rows, start=2):
        module_id = (row.get("module_id") or "").strip()
        if module_id.upper() == "TOTAL":
            continue
        try:
            count = int(str(row.get("day_count") or "").strip())
        except ValueError:
            report.error(
                "MODULE_ALLOCATION_COUNT", path, f"line {index}: day_count must be an integer"
            )
            continue
        pathway = (row.get("pathway") or "").strip().lower()
        if pathway == "core":
            core += count
            core_modules += 1
        elif pathway == "extension":
            extension += count
            extension_modules += 1
        else:
            report.error(
                "MODULE_ALLOCATION_PATHWAY", path, f"line {index}: invalid pathway {pathway!r}"
            )
    if core != 300:
        report.error("MODULE_ALLOCATION_CORE", path, f"core modules must sum to 300, found {core}")
    if extension != 30:
        report.error(
            "MODULE_ALLOCATION_EXTENSION", path, f"extension must sum to 30, found {extension}"
        )
    if core_modules != 20:
        report.error(
            "MODULE_ALLOCATION_MODULES", path, f"expected 20 core modules, found {core_modules}"
        )
    if extension_modules != 4:
        report.error(
            "MODULE_ALLOCATION_MODULES",
            path,
            f"expected 4 extension modules, found {extension_modules}",
        )


def validate_index_document(root: Path, report: Report) -> None:
    path = root / "CURRICULUM-INDEX.md"
    if not path.is_file():
        report.ref("PLANNING_MISSING", "CURRICULUM-INDEX.md", "curriculum index is required")
        return
    text = read_text(path)
    if not text.strip():
        report.ref("PLANNING_EMPTY", "CURRICULUM-INDEX.md", "curriculum index is empty")
        return
    for token in ("330", "300", "30", "1,650"):
        if token not in text:
            report.warning(
                "INDEX_CONTENT",
                "CURRICULUM-INDEX.md",
                f"index should state the non-negotiable count '{token}'",
            )


def validate_project_traceability(
    root: Path, registry: dict[str, Any], report: Report
) -> None:
    path = root / "reference" / "project-traceability.csv"
    if not path.is_file():
        report.ref(
            "PLANNING_MISSING",
            "reference/project-traceability.csv",
            "project traceability is required",
        )
        return
    parsed = _read_csv(path, report, "PROJECT_TRACEABILITY_READ")
    if parsed is None:
        return
    fieldnames, rows = parsed
    required = {"project_id", "project_name", "status"}
    missing = required - set(fieldnames)
    if missing:
        report.error("PROJECT_TRACEABILITY_COLUMNS", path, f"missing columns {sorted(missing)}")
        return
    if not rows:
        report.ref("PROJECT_TRACEABILITY_EMPTY", path, "project traceability has no rows yet")
        return
    known_projects = {str(p["id"]) for p in registry.get("projects", [])}
    seen = set()
    for index, row in enumerate(rows, start=2):
        project_id = (row.get("project_id") or "").strip()
        if project_id not in known_projects:
            report.error(
                "PROJECT_TRACEABILITY_ID", path, f"line {index}: unknown project {project_id!r}"
            )
        if project_id in seen:
            report.error(
                "PROJECT_TRACEABILITY_DUPLICATE", path, f"line {index}: duplicate {project_id}"
            )
        seen.add(project_id)
    missing_projects = known_projects - seen
    if missing_projects:
        report.error(
            "PROJECT_TRACEABILITY_MISSING",
            path,
            f"missing project rows {sorted(missing_projects)}",
        )


def validate_requirement_traceability(root: Path, report: Report) -> None:
    path = root / "reference" / "requirement-traceability.csv"
    if not path.is_file():
        report.ref(
            "PLANNING_MISSING",
            "reference/requirement-traceability.csv",
            "requirement traceability is required",
        )
        return
    parsed = _read_csv(path, report, "REQUIREMENT_TRACEABILITY_READ")
    if parsed is None:
        return
    fieldnames, rows = parsed
    required = {"requirement_id", "source_document", "curriculum_requirement", "status"}
    missing = required - set(fieldnames)
    if missing:
        report.error(
            "REQUIREMENT_TRACEABILITY_COLUMNS", path, f"missing columns {sorted(missing)}"
        )
        return
    if not rows:
        report.ref("REQUIREMENT_TRACEABILITY_EMPTY", path, "no requirement rows yet")
        return
    seen = set()
    for index, row in enumerate(rows, start=2):
        req_id = (row.get("requirement_id") or "").strip()
        if not req_id:
            report.error("REQUIREMENT_TRACEABILITY_ID", path, f"line {index}: empty requirement_id")
        elif req_id in seen:
            report.error(
                "REQUIREMENT_TRACEABILITY_DUPLICATE", path, f"line {index}: duplicate {req_id}"
            )
        seen.add(req_id)


def manifest_files(root: Path) -> list[str]:
    """Extract required file deliverables from OUTPUT-MANIFEST.md.

    Only backticked tokens that look like relative file paths are treated as
    required outputs. Infrastructure under tools/ and .github/ is excluded
    because it validates the curriculum rather than being curriculum output.
    """
    path = root / MANIFEST_PATH
    found: set[str] = set()
    if path.is_file():
        for token in INLINE_CODE_RE.findall(read_text(path)):
            token = token.strip()
            if token.startswith(INFRASTRUCTURE_PREFIXES):
                continue
            if PATH_TOKEN_RE.match(token):
                found.add(token)
    return sorted(found) if found else list(MANIFEST_FILES)


def validate_manifest(root: Path, report: Report) -> list[str]:
    missing = [name for name in manifest_files(root) if not (root / name).is_file()]
    if missing:
        if report.strict:
            for name in missing:
                report.error("MANIFEST_MISSING", name, "required deliverable is missing")
        else:
            preview = ", ".join(missing[:5])
            report.warning(
                "MANIFEST_INCOMPLETE",
                "agent-spec/OUTPUT-MANIFEST.md",
                f"{len(missing)} required deliverables not generated yet ({preview}"
                f"{', ...' if len(missing) > 5 else ''})",
            )
    return missing


def validate_links(root: Path, report: Report) -> None:
    pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        text = strip_code(read_text(path))
        for match in pattern.finditer(text):
            target = resolve_link_target(match.group(1))
            if target is None:
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                continue
            if not resolved.exists():
                report.ref(
                    "BROKEN_LINK",
                    relative,
                    f"link target does not exist: {match.group(1).strip()}",
                )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def determine_strict(args: argparse.Namespace, registry: dict[str, Any]) -> bool:
    if getattr(args, "structural", False):
        return False
    if args.strict:
        return True
    if os.environ.get("CURRICULUM_STRICT", "").strip() == "1":
        return True
    if args.auto:
        return str(registry.get("curriculum_status", "")).strip().lower() == "complete"
    return False


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate curriculum integrity.")
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Repository root (defaults to the parent of tools/).",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--structural",
        action="store_true",
        help="Structural validation (default): tolerate not-yet-generated content.",
    )
    mode.add_argument(
        "--strict",
        action="store_true",
        help="Final validation: require the complete 330-day / 12-project curriculum.",
    )
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Use strict mode only when the registry curriculum_status is 'complete'.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = Path(args.root).resolve()
    registry = load_registry(root)
    if registry is None:
        print(
            "ERROR [REGISTRY] reference/curriculum-registry.json is missing or invalid JSON",
            file=sys.stderr,
        )
        return 2

    strict = determine_strict(args, registry)
    report = Report(strict=strict)

    validate_registry(registry, root, report)

    content = Content()
    content.collect(root, report)

    core, extension, group_counts = validate_lessons(content, registry, report)  # type: ignore[misc]
    validate_projects(content, registry, report)
    validate_assessments_and_labs(content, registry, report)
    validate_strict_counts(content, registry, report, core, extension, group_counts)
    validate_traceability(root, content, registry, report)
    validate_planning_artifacts(root, registry, report)
    validate_manifest(root, report)
    validate_links(root, report)

    mode = "strict" if strict else "structural (non-strict)"
    print("=== Curriculum Integrity Validator ===")
    print(f"Root:     {root}")
    print(f"Mode:     {mode}")
    print(f"Lessons:  {len(content.lessons)} discovered ({core} core, {extension} extension)")
    print(
        "Extension groups: "
        + ", ".join(f"{group}={count}" for group, count in sorted(group_counts.items()))
    )
    print(f"Project specs: {len(content.project_spec_paths)} / 12")
    print(f"Assessments: {len(content.assessments)} | Labs: {len(content.labs)}")
    print("")

    ordered = sorted(report.issues, key=lambda i: (i.level != "ERROR", i.code, i.path))
    for issue in ordered:
        print(f"{issue.level:7} [{issue.code}] {issue.path}: {issue.message}")

    if not ordered:
        print("No issues found.")
    print("")
    print(f"Summary: {report.error_count} error(s), {report.warning_count} warning(s)")
    if not strict:
        print("Note: structural mode tolerates not-yet-generated content. "
              "Re-run with --strict for final validation.")
    return 1 if report.error_count else 0


if __name__ == "__main__":
    sys.exit(main())
