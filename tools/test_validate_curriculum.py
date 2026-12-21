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

COPY_DIRS = [
    "book/stage-a-foundations/m01-computer-and-engineering-foundations",
    "book/stage-a-foundations/m02-programming-logic-and-mathematics",
    "book/stage-a-foundations/m03-python-engineering",
    "labs",
    "assessments",
]

COPY_FILES = [
    "reference/curriculum-registry.json",
    "reference/DAY-MAP.csv",
    "reference/MODULE-ALLOCATION.csv",
    "reference/topic-traceability.csv",
    "reference/new-topics-traceability.csv",
    "reference/project-traceability.csv",
    "reference/requirement-traceability.csv",
    "reference/requirement-evidence.csv",
    "reference/content-conservation.csv",
    "reference/duration-justification.csv",
    "reference/source-audit.csv",
    "reference/SOURCE-AUDIT.md",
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
        for rel in COPY_DIRS:
            source = REPO_ROOT / rel
            target = self.root / rel
            if source.is_dir():
                shutil.copytree(source, target)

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

    def mutate_csv_row(self, rel: str, predicate, **changes: str) -> None:
        fields, rows = self.read_csv(rel)
        target = next(row for row in rows if predicate(row))
        target.update(changes)
        self.write_csv(rel, fields, rows)

    def first_row(self, rel: str, predicate):
        _, rows = self.read_csv(rel)
        return next(row for row in rows if predicate(row))

    # -- happy path ------------------------------------------------------
    def test_real_planning_artifacts_pass_planned_mode(self) -> None:
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 0, output)
        self.assertIn("0 error(s)", output)

    def test_delivery_audit_separates_authored_plans_from_complete_packages(self) -> None:
        code, output = self.run_validator("--delivery-audit")
        self.assertEqual(code, 0, output)
        self.assertIn("Delivery:   authored day plans=25 | complete lesson packages=25", output)
        self.assertNotIn("[AUTHORED_DAY_WITHOUT_PACKAGE]", output)

    def test_delivery_audit_rejects_incomplete_declared_package(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        row = next(item for item in rows if item.get("day_id") == "DAY-021")
        row["lesson_path"] = "book/stage-a-foundations/m03-python-engineering/day-021-missing"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--delivery-audit")
        self.assertEqual(code, 1, output)
        self.assertIn("[LESSON_PACKAGE_INCOMPLETE]", output)

    def test_manifest_audit_reports_missing_explicit_deliverable(self) -> None:
        (self.root / "reference" / "SOURCE-AUDIT.md").unlink()
        code, output = self.run_validator("--manifest-audit")
        self.assertEqual(code, 1, output)
        self.assertIn("[MANIFEST_FILE_MISSING]", output)
        self.assertIn("reference/SOURCE-AUDIT.md", output)
        self.assertIn("[MANIFEST_INVENTORY]", output)
        self.assertIn("[MANIFEST_LESSON_COUNT]", output)
        self.assertIn("[MANIFEST_PROJECT_COUNT]", output)
        self.assertIn("[MANIFEST_ASSESSMENT_COUNT]", output)

    def test_manifest_audit_accepts_flat_lab_package_layout(self) -> None:
        code, output = self.run_validator("--manifest-audit")
        self.assertIn("[MANIFEST_INVENTORY]", output)
        self.assertRegex(output, r"lab packages=[1-9][0-9]*/")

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
        rows[0]["transfer_to"] = ""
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

    def test_rejects_missing_old_outcome(self) -> None:
        fields, rows = self.read_csv("reference/content-conservation.csv")
        rows = [row for row in rows if row.get("old_outcome_id") != "OLD-001"]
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

    # -- authored content and dependency integrity -----------------------
    def test_authored_mode_passes_real_artifacts(self) -> None:
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 0, output)
        self.assertIn("0 error(s)", output)

    def lesson_file(self, day_id: str = "DAY-021") -> Path:
        row = self.first_row("reference/DAY-MAP.csv", lambda r: r["day_id"] == day_id)
        return self.root / row["lesson_path"]

    def test_rejects_repetitive_first_principles_explanation(self) -> None:
        lesson = self.lesson_file()
        text = lesson.read_text(encoding="utf-8")
        marker = "First-principles explanation"
        marker_position = text.index(marker)
        start = text.rfind("## ", 0, marker_position)
        end = text.index("\n## ", marker_position)
        heading = text[start:text.index("\n", start)]
        repetitive = "A program uses a value and a function to make a result. " * 45
        replacement = heading + "\n\n" + repetitive
        lesson.write_text(text[:start] + replacement + text[end:], encoding="utf-8")
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_EXPLANATION_WEAK")

    def test_rejects_lesson_missing_review_status(self) -> None:
        lesson = self.lesson_file()
        text = lesson.read_text(encoding="utf-8")
        lesson.write_text(text.replace("review_status: NOT_REVIEWED\n", ""), encoding="utf-8")
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_METADATA")

    def test_rejects_lesson_missing_resource_file(self) -> None:
        lesson = self.lesson_file()
        (lesson.parent / "resources.md").unlink()
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_RESOURCES")

    def test_rejects_incomplete_vocabulary_row(self) -> None:
        lesson = self.lesson_file()
        text = lesson.read_text(encoding="utf-8")
        text = text.replace(
            "| Type | The kind of value, such as a whole number or text. |",
            "| Type | Data. |",
            1,
        )
        lesson.write_text(text, encoding="utf-8")
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_VOCABULARY")

    def test_rejects_transfer_body_mismatch(self) -> None:
        lesson = self.lesson_file()
        text = lesson.read_text(encoding="utf-8")
        text = text.replace(
            "- **Transfer to:** P-001:M-02 - Validated, tested, packaged Python module.",
            "- **Transfer to:** a different destination.",
            1,
        )
        lesson.write_text(text, encoding="utf-8")
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_TRANSFER")

    def test_rejects_missing_declared_lesson_path(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv",
            lambda r: r["day_id"] == "DAY-021",
            lesson_path="book/stage-a-foundations/m03-python-engineering/day-021/missing.md",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_MISSING")

    def test_rejects_lesson_approved_without_human_reviewer(self) -> None:
        lesson = self.lesson_file()
        text = lesson.read_text(encoding="utf-8")
        text = text.replace("review_status: NOT_REVIEWED", "review_status: APPROVED", 1)
        lesson.write_text(text, encoding="utf-8")
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "LESSON_REVIEW_REVIEWER")

    def test_planned_day_may_omit_transfer_until_authored(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        target = next(row for row in rows if row["authoring_status"] == "PLANNED")
        target["transfer_to"] = ""
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 0, output)

    def test_rejects_filler_in_planned_day(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        target = next(row for row in rows if row["authoring_status"] == "PLANNED")
        target["practical_activity"] = "Write a generic exercise."
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_FILLER")

    def test_rejects_assessment_without_authored_evidence(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[0]["assessment_evidence"] = ""
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_AUTHORED_EMPTY")

    def test_rejects_prev_day_fallback(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        target = next(row for row in rows if row["day_id"] == "DAY-026")
        target["prerequisite_day_ids"] = "DAY-025"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "PREV_DAY_FALLBACK")

    def test_rejects_next_day_transfer(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[5]["transfer_to"] = "DAY-007 - Debugging routines and safe secret handling"
        rows[5]["transfer_concept"] = "definition of done"
        rows[5]["transfer_reason"] = "Unjustified next-day hop."
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "NEXT_DAY_TRANSFER")

    def test_rejects_transfer_concept_mismatch(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[0]["transfer_concept"] = "not-a-real-concept"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "TRANSFER_CONCEPT_MISMATCH")

    def test_rejects_day_prerequisite_cycle(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[0]["prerequisite_day_ids"] = "DAY-003"
        rows[2]["prerequisite_day_ids"] = "DAY-001"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_PREREQ_CYCLE")

    def test_rejects_malformed_milestone_id_in_day_map(self) -> None:
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        rows[0]["project_milestone"] = "P-004:P-004:M-03"
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MALFORMED_MILESTONE_ID")

    def test_rejects_milestone_cycle(self) -> None:
        registry = self.read_registry()
        milestones = {m["id"]: m for m in registry["project_milestones"]}
        milestones["P-009:M-05"]["prerequisites"] = ["P-009:M-07"]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_CYCLE")

    def test_rejects_same_module_forward_prerequisite(self) -> None:
        registry = self.read_registry()
        milestones = {m["id"]: m for m in registry["project_milestones"]}
        milestones["P-007:M-01"]["prerequisites"] = ["P-007:M-02"]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_PREREQ")

    def test_rejects_project_prereq_unsupported(self) -> None:
        registry = self.read_registry()
        milestones = {m["id"]: m for m in registry["project_milestones"]}
        milestones["P-007:M-01"]["prerequisites"] = []
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "PROJECT_PREREQ_UNSUPPORTED")

    def test_rejects_prep_misclassified(self) -> None:
        registry = self.read_registry()
        milestones = {m["id"]: m for m in registry["project_milestones"]}
        milestones["P-009:M-01"]["kind"] = "completion"
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_COMPLETION")

    def test_rejects_reinforcement_before_intro(self) -> None:
        fields, rows = self.read_csv("reference/new-topics-traceability.csv")
        target = next(row for row in rows if row["topic_id"] == "AT-01")
        target["reinforcement_days"] = "DAY-001"
        self.write_csv("reference/new-topics-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "NEW_TOPICS_REINFORCE_ORDER")

    def test_rejects_project_discipline_without_milestone_evidence(self) -> None:
        fields, rows = self.read_csv("reference/project-traceability.csv")
        target = next(row for row in rows if row["project_id"] == "P-001")
        target["disciplines"] = target["disciplines"] + ";D-025"
        self.write_csv("reference/project-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "PROJECT_DISCIPLINE_EVIDENCE")

    def test_rejects_duration_missing_per_day(self) -> None:
        fields, rows = self.read_csv("reference/duration-justification.csv")
        rows = [row for row in rows if row.get("block") != "DAY-331"]
        self.write_csv("reference/duration-justification.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_PER_DAY")

    def test_rejects_duration_duplicate(self) -> None:
        fields, rows = self.read_csv("reference/duration-justification.csv")
        target = next(row for row in rows if row.get("block") == "DAY-331")
        rows.append(dict(target))
        self.write_csv("reference/duration-justification.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_DUPLICATE")

    def test_rejects_assessed_requirement_without_evidence(self) -> None:
        fields, rows = self.read_csv("reference/requirement-traceability.csv")
        target = next(row for row in rows if row["requirement_id"] == "MC-02")
        target["resolution"] = "ASSESSED"
        target["assessment_ids"] = ""
        self.write_csv("reference/requirement-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE")

    def test_rejects_verified_requirement_without_review(self) -> None:
        fields, rows = self.read_csv("reference/requirement-traceability.csv")
        target = next(row for row in rows if row["requirement_id"] == "MC-02")
        target["resolution"] = "VERIFIED"
        target["review_status"] = "NOT_REVIEWED"
        target["verified_by"] = ""
        self.write_csv("reference/requirement-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_REVIEW")

    def test_rejects_module_level_discipline_inheritance(self) -> None:
        fields, rows = self.read_csv("reference/requirement-traceability.csv")
        target = next(row for row in rows if row["requirement_id"] == "MC-02")
        target["lesson_ids"] = "DAY-001"
        target["assessment_ids"] = ""
        self.write_csv("reference/requirement-traceability.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_DISCIPLINE_EVIDENCE")

    def test_rejects_false_complete_source_audit(self) -> None:
        path = self.root / "reference" / "SOURCE-AUDIT.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace("status: PARTIAL", "status: COMPLETE", 1),
            encoding="utf-8",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "SOURCE_AUDIT_FALSE_COMPLETE")

    # -- content review and authored quality -----------------------------
    def test_rejects_authored_day_without_review_status(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001", review_status=""
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_REVIEW_STATUS")

    def test_rejects_invalid_day_review_status(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            review_status="SELF_APPROVED_BY_AI",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_REVIEW_STATUS")

    def test_rejects_approved_day_without_reviewer(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            review_status="APPROVED", reviewer="", review_date="2026-12-16",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_REVIEW_REVIEWER")

    def test_rejects_approved_day_with_bad_review_date(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            review_status="APPROVED", reviewer="Human Reviewer", review_date="16/12/2026",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_REVIEW_DATE")

    def test_rejects_unreviewed_day_with_reviewer_metadata(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            review_status="NOT_REVIEWED", reviewer="Human Reviewer", review_date="2026-12-16",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_REVIEW_PREMATURE")

    def test_rejects_planned_day_marked_approved(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-030",
            review_status="APPROVED", reviewer="Human Reviewer", review_date="2026-12-16",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DAY_MAP_REVIEW_STATUS")

    def test_rejects_duplicate_learning_outcomes(self) -> None:
        row = self.first_row("reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001")
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            learning_outcomes=f"{row['learning_outcomes']} | Trace one Python script from source file to running process, naming CPU, memory, storage and the operating-system boundary",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_OUTCOMES")

    def test_rejects_vague_learning_outcome(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            learning_outcomes="Understand CPU memory storage and process concepts deeply | Explain why two processes cannot read each other's memory without the operating system",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_OUTCOME_VAGUE")

    def test_rejects_outcome_without_observable_verb(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            learning_outcomes="CPU memory storage and process knowledge | Explain why two processes cannot read each other's memory without the operating system",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_OUTCOME_VERB")

    def test_rejects_irrelevant_learning_outcomes(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            learning_outcomes="Write xanthocarpous quixotism manuals | Explain zyzzyva flummox procedures",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_OUTCOME_ALIGNMENT")

    def test_rejects_generic_practical_activity(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            practical_activity="TBD practical activity placeholder",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_PRACTICAL_WEAK")

    def test_rejects_duplicate_practical_activities(self) -> None:
        shared = self.first_row("reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001")[
            "practical_activity"
        ]
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-002",
            practical_activity=shared,
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_DUPLICATE")

    def test_rejects_testing_without_observable_evidence(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            testing_activity="Do the thing with the stuff carefully several times",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_TESTING")

    def test_rejects_thin_failure_experiment(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            failure_experiment="Break it",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_FAILURE")

    def test_rejects_thin_assessment_evidence(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            assessment_evidence="Good work",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_EVIDENCE")

    def test_rejects_single_recall_prompt(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            recall_prompts="Name the four resources a running process owns.",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_RECALL")

    def test_rejects_thin_integration_checkpoint(self) -> None:
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001",
            integration_checkpoint="Good luck",
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_INTEGRATION")

    def test_rejects_copied_testing_activity(self) -> None:
        copied = self.first_row("reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-001")[
            "testing_activity"
        ]
        self.mutate_csv_row(
            "reference/DAY-MAP.csv", lambda r: r["day_id"] == "DAY-002",
            testing_activity=copied,
        )
        code, output = self.run_validator("--authored")
        self.assertEqual(code, 1)
        self.assert_error(output, "AUTHORED_TEMPLATE_COPY")

    # -- requirement evidence -------------------------------------------
    def test_rejects_unknown_requirement_in_evidence(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            requirement_id="REQ-DOES-NOT-EXIST",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_ID")

    def test_rejects_unknown_day_in_evidence(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            day_id="DAY-999",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_DAY")

    def test_rejects_evidence_source_mismatch(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            source_document="README.md",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_SOURCE")

    def test_rejects_authored_evidence_citing_planned_day(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            day_id="DAY-054",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_AUTHORING")

    def test_rejects_planned_evidence_with_fabricated_outcome(self) -> None:
        fields, rows = self.read_csv("reference/requirement-evidence.csv")
        target = next(
            row for row in rows
            if row["authoring_status"] == "PLANNED" and row["requirement_id"] == "MC-01"
        )
        target["learning_outcome"] = "Explain a fabricated planned outcome"
        self.write_csv("reference/requirement-evidence.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_FILLER")

    def test_rejects_authored_evidence_without_practical(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            practical_activity="",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_CONTENT")

    def test_rejects_assessed_evidence_without_assessment(self) -> None:
        fields, rows = self.read_csv("reference/requirement-evidence.csv")
        target = next(row for row in rows if row["evidence_status"] == "ASSESSED")
        target["assessment_id"] = ""
        self.write_csv("reference/requirement-evidence.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_ASSESS")

    def test_rejects_verified_evidence_without_reviewer(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            verification_status="VERIFIED", reviewer="", verification_evidence="",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_VERIFY")

    def test_rejects_unknown_evidence_status(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-evidence.csv",
            lambda r: r["requirement_id"] == "MC-01" and r["day_id"] == "DAY-001",
            evidence_status="PROBABLY_DONE",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_STATUS")

    def test_rejects_lesson_ids_disagreeing_with_evidence(self) -> None:
        self.mutate_csv_row(
            "reference/requirement-traceability.csv",
            lambda r: r["requirement_id"] == "MC-01",
            lesson_ids="DAY-001",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_LESSONS")

    def test_rejects_discipline_without_evidence_day(self) -> None:
        fields, rows = self.read_csv("reference/requirement-evidence.csv")
        target = next(
            row for row in rows
            if row["requirement_id"] == "MC-02" and "D-001" in self.day_disciplines(row["day_id"])
        )
        target["day_id"] = "DAY-004"
        self.write_csv("reference/requirement-evidence.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_DISCIPLINE")

    def test_rejects_project_without_evidence_row(self) -> None:
        fields, rows = self.read_csv("reference/requirement-evidence.csv")
        rows = [row for row in rows if row["requirement_id"] != "PM-06"]
        self.write_csv("reference/requirement-evidence.csv", fields, rows)
        trace_fields, trace_rows = self.read_csv("reference/requirement-traceability.csv")
        target = next(row for row in trace_rows if row["requirement_id"] == "PM-06")
        target["lesson_ids"] = ""
        self.write_csv("reference/requirement-traceability.csv", trace_fields, trace_rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "REQUIREMENT_EVIDENCE_PROJECT")

    def day_disciplines(self, day_id: str) -> str:
        _, rows = self.read_csv("reference/DAY-MAP.csv")
        row = next(r for r in rows if r["day_id"] == day_id)
        return f"{row.get('mandatory_discipline_ids', '')};{row.get('disciplines_assessed', '')}"

    # -- conservation ----------------------------------------------------
    def test_rejects_unknown_conservation_status(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-001",
            mapping_status="KEPT",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_STATUS")

    def test_rejects_mismatched_preservation_decision(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-001",
            preservation_decision="MERGED",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_DECISION")

    def test_rejects_preserved_outcome_with_planned_filler_on_authored_target(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-001",
            new_learning_outcomes="PLANNED - outcome not yet authored (DAY-001)",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_FILLER")

    def test_rejects_preserved_outcome_without_practical_evidence(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-001",
            new_practical_activities="",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_NEW_CONTENT")

    def test_rejects_preserved_outcome_sharing_no_concepts(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-015",
            new_learning_outcomes="Write bicycle maintenance schedules | Explain tyre pressure ratios",
            new_practical_activities="LAB-015: repair a bicycle wheel bearing.",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_CONCEPT")

    def test_rejects_old_221_reclassified(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-221",
            mapping_status="PRESERVED",
            preservation_decision="PRESERVED",
            mapping_relationship="same-objective",
            new_day_ids="DAY-001",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_OLD221")

    def test_rejects_split_with_single_target(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-251",
            new_day_ids="DAY-323",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_SPLIT")

    def test_rejects_merged_outcome_with_multiple_targets(self) -> None:
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == "OLD-018",
            new_day_ids="DAY-013;DAY-014",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_MERGE")

    def test_rejects_reordered_outcome_pointing_at_original_day(self) -> None:
        row = self.first_row(
            "reference/content-conservation.csv", lambda r: r["mapping_status"] == "REORDERED"
        )
        self.mutate_csv_row(
            "reference/content-conservation.csv",
            lambda r: r["old_outcome_id"] == row["old_outcome_id"],
            new_day_ids=row["old_day"],
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "CONSERVATION_REORDER")

    # -- duration --------------------------------------------------------
    def test_rejects_duration_missing_explanation(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            why_not_existing="",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_FIELD")

    def test_rejects_duration_generic_category(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            category="additional practice",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_CATEGORY")

    def test_rejects_duration_unknown_requirement(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            requirement_id="REQ-UNKNOWN",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_REQUIREMENT")

    def test_rejects_duration_evidence_without_artifact(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            evidence="because it is useful",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_EVIDENCE")

    def test_rejects_duration_thin_justification(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            why_dedicated="Need more",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_FIELD")

    def test_rejects_duplicate_duration_day(self) -> None:
        fields, rows = self.read_csv("reference/duration-justification.csv")
        first = self.first_row("reference/duration-justification.csv", lambda r: r["block"] == "DAY-331")
        rows.append(dict(first))
        self.write_csv("reference/duration-justification.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_DUPLICATE")

    def test_rejects_duration_day_id_mismatch(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            day_id="DAY-332",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_DAY")

    def test_rejects_duration_invalid_review_status(self) -> None:
        self.mutate_csv_row(
            "reference/duration-justification.csv",
            lambda r: r["block"] == "DAY-331",
            review_status="AUTO_APPROVED",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "DURATION_REVIEW")

    # -- source audit ----------------------------------------------------
    def test_rejects_source_audit_unknown_status(self) -> None:
        self.mutate_csv_row(
            "reference/source-audit.csv",
            lambda r: r["source_id"] == "SRC-MASTER",
            review_status="DONE",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "SOURCE_AUDIT_CSV_STATUS")

    def test_rejects_approved_source_without_reviewer(self) -> None:
        self.mutate_csv_row(
            "reference/source-audit.csv",
            lambda r: r["source_id"] == "SRC-MASTER",
            review_status="REVIEWED_APPROVED", reviewer="", review_date="",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "SOURCE_AUDIT_CSV_REVIEW")

    def test_rejects_source_audit_unbacked_day(self) -> None:
        _, evidence_rows = self.read_csv("reference/requirement-evidence.csv")
        backed = {
            row["day_id"] for row in evidence_rows
            if row["source_document"] == "MASTER-CURRICULUM.md"
        }
        _, day_rows = self.read_csv("reference/DAY-MAP.csv")
        unbacked = next(row["day_id"] for row in day_rows if row["day_id"] not in backed)
        self.mutate_csv_row(
            "reference/source-audit.csv",
            lambda r: r["source_id"] == "SRC-MASTER",
            mapped_days=unbacked,
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "SOURCE_AUDIT_CSV_DAY")

    def test_rejects_source_audit_missing_source(self) -> None:
        fields, rows = self.read_csv("reference/source-audit.csv")
        rows = [row for row in rows if row["source_id"] != "AGENT-01"]
        self.write_csv("reference/source-audit.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "SOURCE_AUDIT_CSV_COVERAGE")

    def test_rejects_source_audit_unknown_requirement(self) -> None:
        self.mutate_csv_row(
            "reference/source-audit.csv",
            lambda r: r["source_id"] == "SRC-MASTER",
            requirement_ids="MC-99",
        )
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "SOURCE_AUDIT_CSV_REQUIREMENT")

    # -- milestones ------------------------------------------------------
    def test_rejects_milestone_start_day_mismatch(self) -> None:
        registry = self.read_registry()
        milestone = registry["project_milestones"][0]
        milestone["start_day"] = "DAY-999"
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_DAY_RANGE")

    def test_rejects_milestone_end_day_mismatch(self) -> None:
        registry = self.read_registry()
        milestone = registry["project_milestones"][0]
        milestone["end_day"] = milestone["start_day"]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_DAY_RANGE")

    def test_rejects_milestone_prerequisite_chronology_violation(self) -> None:
        registry = self.read_registry()
        milestone = next(
            m for m in registry["project_milestones"]
            if m["end_day"] > m["start_day"]
        )
        milestone["prerequisites"] = [milestone["id"]]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_CHRONOLOGY")

    def test_rejects_overlapping_milestone_ranges(self) -> None:
        registry = self.read_registry()
        first = next(
            m for m in registry["project_milestones"]
            if m["project"] == "P-001" and m["phase"] == "learning"
        )
        second = next(
            m for m in registry["project_milestones"]
            if m["project"] == "P-001" and m["phase"] == "engineering"
        )
        # Keep the non-decreasing phase sequence but make the declared global
        # ranges intersect. The overlap gate must reject this independently.
        second["start_day"] = first["end_day"]
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_OVERLAP")

    def test_rejects_milestone_phase_regression(self) -> None:
        registry = self.read_registry()
        milestone = next(
            m for m in registry["project_milestones"]
            if m["project"] == "P-001" and m["phase"] == "learning"
        )
        milestone["phase"] = "production"
        self.write_registry(registry)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_PHASE_ORDER")

    def test_rejects_milestone_without_day_transfer_reference(self) -> None:
        registry = self.read_registry()
        milestone = registry["project_milestones"][0]
        fields, rows = self.read_csv("reference/DAY-MAP.csv")
        start = int(milestone["start_day"][4:])
        end = int(milestone["end_day"][4:])
        for row in rows:
            day = int(row["day_id"][4:])
            if start <= day <= end:
                existing = [
                    m for m in row["project_milestone"].split(";")
                    if m and m != milestone["id"]
                ]
                row["project_milestone"] = ";".join(existing)
        self.write_csv("reference/DAY-MAP.csv", fields, rows)
        code, output = self.run_validator("--planned")
        self.assertEqual(code, 1)
        self.assert_error(output, "MILESTONE_TRANSFER")


if __name__ == "__main__":
    unittest.main(verbosity=2)
