#!/usr/bin/env python3
"""Tests for tools/validate_curriculum.py.

Runs with the standard library only:

    python -m unittest tools/test_validate_curriculum.py -v

Each test builds a small temporary repository from the real planning artifacts,
then mutates exactly one thing to prove the validator detects it.
"""

from __future__ import annotations

import contextlib
import csv
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import tools.validate_curriculum as validator  # noqa: E402

COPY_FILES = [
    "reference/curriculum-registry.json",
    "reference/DAY-MAP.csv",
    "reference/MODULE-ALLOCATION.csv",
    "reference/topic-traceability.csv",
    "reference/new-topics-traceability.csv",
    "reference/project-traceability.csv",
    "reference/requirement-traceability.csv",
    "reference/content-conservation.csv",
    "reference/duration-justification.csv",
    "CURRICULUM-INDEX.md",
    "agent-spec/OUTPUT-MANIFEST.md",
]


class CurriculumValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        for rel in COPY_FILES:
            source = REPO_ROOT / rel
            target = self.root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    # -- helpers ---------------------------------------------------------
    def run_validator(self, *flags: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            code = validator.main(["--root", str(self.root), *flags])
        return code, buffer.getvalue()

    def read_registry(self) -> dict:
        return json.loads((self.root / "reference" / "curriculum-registry.json").read_text(encoding="utf-8"))

    def write_registry(self, data: dict) -> None:
        (self.root / "reference" / "curriculum-registry.json").write_text(
            json.dumps(data, indent=2), encoding="utf-8")

    def read_csv(self, rel: str) -> tuple[list[str], list[dict[str, str]]]:
        with (self.root / rel).open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            return list(reader.fieldnames or []), list(reader)

    def write_csv(self, rel: str, fields: list[str], rows: list[dict[str, str]]) -> None:
        with (self.root / rel).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def assert_error(self, output: str, code: str) -> None:
        self.assertIn(f"[{code}]", output)

    # -- happy path ------------------------------------------------------
    def test_real_planning_artifacts_pass_planned_mode(self) -> None:
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 0, output)
        self.assertIn("0 error(s)", output)

    def test_auto_mode_uses_planned_for_planning_status(self) -> None:
        registry = self.read_registry()
        registry["curriculum_status"] = "planning"
        self.write_registry(registry)
        code, output = self.run_validator("--auto")
        self.assertEqual(code, 0, output)
        self.assertIn("Mode:      planned", output)

    # -- registry --------------------------------------------------------
    def test_rejects_legacy_extension_key(self) -> None:
        registry = self.read_registry()
        registry["counts"]["extension_days"] = 30
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REGISTRY_LEGACY")

    def test_rejects_total_day_mismatch(self) -> None:
        registry = self.read_registry()
        registry["counts"]["total_days"] += 1
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REGISTRY_COUNTS")

    def test_rejects_project_dependency_cycle(self) -> None:
        registry = self.read_registry()
        projects = {p["id"]: p for p in registry["projects"]}
        projects["P-001"]["prerequisites"] = ["P-002"]
        projects["P-002"]["prerequisites"] = ["P-001"]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "PROJECT_CYCLE")

    # -- day map ---------------------------------------------------------
    def test_rejects_duplicate_day_id(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[1]["day_id"] = rows[0]["day_id"]
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_DUPLICATE")

    def test_rejects_empty_transfer_field(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[10]["transfer_to"] = ""
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_TRANSFER")

    def test_rejects_unknown_discipline_reference(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[3]["mandatory_discipline_ids"] = "D-999"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_DISCIPLINE")

    def test_rejects_missing_day_row(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        del rows[100]
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_SEQUENCE")

    def test_rejects_forward_prerequisite(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[10]["prerequisite_day_ids"] = "DAY-011"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_PREREQ")

    # -- modules ---------------------------------------------------------
    def test_rejects_module_count_mismatch(self) -> None:
        fields, rows = self.read_csv("reference/MODULE-ALLOCATION.csv")
        for row in rows:
            if row.get("module_id") == "M01":
                row["day_count"] = str(int(row["day_count"]) + 1)
                break
        self.write_csv("reference/MODULE-ALLOCATION.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MODULE_ALLOCATION_COUNT")

    # -- traceability ----------------------------------------------------
    def test_rejects_missing_new_topic(self) -> None:
        fields, rows = self.read_csv("reference/new-topics-traceability.csv")
        rows = [row for row in rows if row.get("topic_id") != "AT-11"]
        self.write_csv("reference/new-topics-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "NEW_TOPICS_MISSING")

    def test_rejects_new_topic_in_wrong_module(self) -> None:
        fields, rows = self.read_csv("reference/new-topics-traceability.csv")
        rows[0]["module_id"] = "M33"
        self.write_csv("reference/new-topics-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "NEW_TOPICS_MODULE")

    def test_rejects_missing_discipline_row(self) -> None:
        fields, rows = self.read_csv("reference/topic-traceability.csv")
        rows = [row for row in rows if row.get("discipline_id") != "D-025"]
        self.write_csv("reference/topic-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "TRACEABILITY_ROW")

    def test_rejects_project_order_violation(self) -> None:
        fields, rows = self.read_csv("reference/project-traceability.csv")
        by_id = {row["project_id"]: row for row in rows}
        by_id["P-011"]["sequence"], by_id["P-007"]["sequence"] = (
            by_id["P-007"]["sequence"], by_id["P-011"]["sequence"])
        self.write_csv("reference/project-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "PROJECT_ORDER")

    # -- milestones, conservation, duration ------------------------------
    def test_rejects_milestone_range_beyond_module(self) -> None:
        registry = self.read_registry()
        registry["project_milestones"][0]["end"] = 999
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_RANGE")

    def test_rejects_project_without_milestone(self) -> None:
        registry = self.read_registry()
        registry["project_milestones"] = [
            m for m in registry["project_milestones"] if m["project"] != "P-006"
        ]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_COVERAGE")

    def test_rejects_conservation_total_mismatch(self) -> None:
        fields, rows = self.read_csv("reference/content-conservation.csv")
        for row in rows:
            if row.get("old_module_id") == "TOTAL":
                row["new_days"] = "999"
        self.write_csv("reference/content-conservation.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_TOTAL")

    def test_rejects_duration_total_mismatch(self) -> None:
        fields, rows = self.read_csv("reference/duration-justification.csv")
        rows[0]["days"] = str(int(rows[0]["days"]) + 1)
        self.write_csv("reference/duration-justification.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_TOTAL")

    def test_rejects_missing_requirement_source(self) -> None:
        fields, rows = self.read_csv("reference/requirement-traceability.csv")
        rows = [row for row in rows if row.get("source_document") != "CONTRIBUTING.md"]
        self.write_csv("reference/requirement-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_SOURCE")

    # -- index / lessons -------------------------------------------------
    def test_rejects_index_missing_transfer_section(self) -> None:
        path = self.root / "CURRICULUM-INDEX.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "Transfer to the Next Build", "Next steps"), encoding="utf-8")
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "INDEX_TRANSFER")

    def test_rejects_lesson_missing_transfer_metadata(self) -> None:
        lesson = self.root / "book" / "stage-a" / "module-01" / "day-001.md"
        lesson.parent.mkdir(parents=True)
        lesson.write_text(
            "---\n"
            "day_id: DAY-001\n"
            "title: Sample lesson\n"
            "stage: A\n"
            "module: 1\n"
            "mandatory_disciplines: [D-001]\n"
            "prerequisites: []\n"
            "lesson_type: introduction\n"
            "related_projects: [P-001:M-01]\n"
            "practical_exercises: [LAB-001]\n"
            "assessment_ids: [A-001]\n"
            "effort_hours: 5\n"
            "status: DRAFTED\n"
            "build_context: sample\n"
            "project_application: sample\n"
            "transfer_from: entry\n"
            "transfer_to: day-002\n"
            "recall_prompts: [what]\n"
            "integration_checkpoint: checkpoint\n"
            "---\n"
            "## Transfer to the Next Build\n",
            encoding="utf-8",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_TRANSFER")

    def test_strict_mode_requires_all_lessons(self) -> None:
        code, output = self.run_validator("--strict")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_COUNT")


if __name__ == "__main__":
    unittest.main(verbosity=2)
