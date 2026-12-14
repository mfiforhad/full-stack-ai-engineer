"""Unit tests for tools/validate_curriculum.py (standard library only).

Run: python -m unittest tools/test_validate_curriculum.py -v
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent
sys.path.insert(0, str(TOOLS_DIR))

import validate_curriculum as vc  # noqa: E402


VALID_LESSON = """---
day_id: DAY-001
title: "Fixture lesson"
pathway: core
module: 1
extension_group: null
mandatory_disciplines:
  - D-001
prerequisites: []
lesson_type: introduction
related_projects: [P-001]
practical_exercises: [LAB-001]
assessment_ids: [A-001]
effort_hours: 5
status: PLANNED
---

# DAY-001

## 1. Context
Problem context.

## 2. Measurable learning outcomes
Outcomes.

## 3. Prerequisites
None.

## 9. Independent challenge
Do the task.

## 10. Testing and debugging
Run tests.

## 13. Completion criteria
- done

## 14. Assessment evidence
Evidence.

## 15. Project connection
P-001.

## 16. References and verification
Reference.
"""

VALID_PROJECT = """---
project_id: P-001
title: "Fixture project"
status: PLANNED
stages:
  - learning
  - engineering
  - production
mandatory_disciplines: []
related_days: [DAY-001]
extension_group: null
---

# Project 1

## 2. Problem brief
Text.

## 3. Learning outcomes
Text.

## 5. Requirements
Text.

## 6. Domain model
Text.

## 7. Data design
Text.

## 9. API/event contracts
Text.

## 10. Security, privacy and responsible AI
Text.

## 11. Cross-cutting engineering checklist

| # | Concern | Discipline ID(s) | Applies | Status | Evidence / justification |
|---|---|---|---|---|---|
| 1 | Accessibility and inclusive design | D-004 | no | not_applicable | Not a UI fixture. |
| 2 | Internationalization and localization | D-005 | no | not_applicable | Not a UI fixture. |
| 3 | Feature flags and rollback | D-011 | no | not_applicable | Not a deployment fixture. |
| 4 | Software supply-chain security and SBOM | D-012 | no | not_applicable | Not a build fixture. |
| 5 | Chaos engineering and recovery | D-013 | no | not_applicable | Not a runtime fixture. |
| 6 | FinOps and cost optimization | D-014 | no | not_applicable | Not a cloud fixture. |
| 7 | Data governance and provenance | D-007, D-018 | no | not_applicable | No dataset fixture. |
| 8 | Privacy engineering | D-008 | no | not_applicable | No personal data fixture. |
| 9 | AI risk assessment and red teaming | D-017, D-024 | no | not_applicable | No AI fixture. |
| 10 | Human-in-the-loop approval | D-020 | no | not_applicable | No consequential action. |
| 11 | AI observability and tracing | D-023 | no | not_applicable | No AI fixture. |

## 12. Three stages

### A --- Learning version
Text.

### B --- Engineering version
Text.

### C --- Production-minded version
Text.

## 13. Milestone plan
Text.

## 14. Test strategy
Text.

## 16. Assessment
Text.

## 17. Defense questions
Text.

## 18. References
Text.
"""

VALID_LAB = """---
lab_id: LAB-001
title: "Fixture lab"
disciplines: [D-001]
---

# Lab
"""

VALID_ASSESSMENT = """---
assessment_id: A-001
title: "Fixture assessment"
disciplines: [D-001]
status: PLANNED
---

# Assessment
"""


class FrontMatterTests(unittest.TestCase):
    def test_block_and_inline_lists(self) -> None:
        text = "---\na:\n  - one\n  - two\nb: [x, y]\nc: null\n---\nbody"
        meta, body = vc.split_front_matter(text)
        self.assertEqual(meta["a"], ["one", "two"])
        self.assertEqual(meta["b"], ["x", "y"])
        self.assertIsNone(meta["c"])
        self.assertEqual(body, "body")

    def test_comments_quotes_and_numbers(self) -> None:
        text = '---\ntitle: "A # hash"\nmodule: 3\nextension_group: null  # core\n---\n'
        meta, _ = vc.split_front_matter(text)
        self.assertEqual(meta["title"], "A # hash")
        self.assertEqual(meta["module"], 3)
        self.assertIsNone(meta["extension_group"])

    def test_block_list_after_inline_comment(self) -> None:
        text = "---\nstages:  # required\n  - learning\n  - production\nnext: x\n---\n"
        meta, _ = vc.split_front_matter(text)
        self.assertEqual(meta["stages"], ["learning", "production"])
        self.assertEqual(meta["next"], "x")

    def test_no_front_matter(self) -> None:
        meta, body = vc.split_front_matter("# Heading\n")
        self.assertEqual(meta, {})
        self.assertEqual(body, "# Heading\n")


class LinkAndChecklistTests(unittest.TestCase):
    def test_resolve_link_target(self) -> None:
        self.assertIsNone(vc.resolve_link_target("https://example.com"))
        self.assertIsNone(vc.resolve_link_target("#anchor"))
        self.assertEqual(vc.resolve_link_target("docs/a.md#x"), "docs/a.md")
        self.assertEqual(vc.resolve_link_target("<docs a.md>"), "docs a.md")

    def test_find_checklist_rows(self) -> None:
        body = (
            "| 1 | Accessibility and inclusive design | D-004 | yes | planned | |\n"
            "| 2 | Privacy engineering | D-008 | no | not_applicable | not used |\n"
        )
        rows = vc.find_checklist_rows(body)
        self.assertEqual(rows[1]["applies"], "yes")
        self.assertEqual(rows[2]["status"], "not_applicable")

    def test_broken_link_is_warning_in_structural_and_error_in_strict(self) -> None:
        root = Path(tempfile.mkdtemp(prefix="curriculum-links-"))
        try:
            (root / "a.md").write_text("[bad](missing.md)\n", encoding="utf-8")
            structural = vc.Report(strict=False)
            vc.validate_links(root, structural)
            self.assertEqual(structural.error_count, 0)
            self.assertTrue(any(i.code == "BROKEN_LINK" for i in structural.issues))

            strict = vc.Report(strict=True)
            vc.validate_links(root, strict)
            self.assertGreater(strict.error_count, 0)
        finally:
            shutil.rmtree(root, ignore_errors=True)


class EndToEndTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="curriculum-validate-"))
        (self.root / "reference").mkdir()
        shutil.copy(
            REPO_ROOT / "reference" / "curriculum-registry.json",
            self.root / "reference" / "curriculum-registry.json",
        )
        self._write("book/m1/day-001/README.md", VALID_LESSON)
        self._write("projects/01-fixture/PROJECT-SPEC.md", VALID_PROJECT)
        self._write("labs/LAB-001.md", VALID_LAB)
        self._write("assessments/A-001.md", VALID_ASSESSMENT)
        rows = ["discipline_id,lesson_ids,practical_ids,assessment_ids,project_ids"]
        for i in range(1, 26):
            rows.append(f"D-{i:03d},DAY-001,LAB-001,A-001,P-001")
        self._write("reference/topic-traceability.csv", "\n".join(rows) + "\n")

    def tearDown(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)

    def _write(self, relative: str, content: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_structural_valid_fixture_has_no_errors(self) -> None:
        exit_code = vc.main(["--root", str(self.root)])
        self.assertEqual(exit_code, 0)

    def test_duplicate_day_id_is_an_error(self) -> None:
        self._write("book/m1/day-001-copy/README.md", VALID_LESSON)
        report = vc.Report(strict=False)
        content = vc.Content()
        content.collect(self.root, report)
        self.assertGreater(report.error_count, 0)
        self.assertTrue(any(i.code == "DUPLICATE_DAY_ID" for i in report.issues))

    def test_strict_empty_curriculum_fails(self) -> None:
        empty = Path(tempfile.mkdtemp(prefix="curriculum-empty-"))
        try:
            (empty / "reference").mkdir()
            shutil.copy(
                REPO_ROOT / "reference" / "curriculum-registry.json",
                empty / "reference" / "curriculum-registry.json",
            )
            exit_code = vc.main(["--root", str(empty), "--strict"])
            self.assertEqual(exit_code, 1)
        finally:
            shutil.rmtree(empty, ignore_errors=True)

    def test_structural_alias_flag_is_accepted(self) -> None:
        self.assertEqual(vc.main(["--root", str(self.root), "--structural"]), 0)

    def test_invalid_day_map_lesson_type_is_an_error(self) -> None:
        self._write(
            "reference/DAY-MAP.csv",
            "day_id,pathway,module_id,lesson_type,study_hours,assessment_id,"
            "project_ids,mandatory_discipline_ids\n"
            "DAY-001,core,M01,bogus,5,A-001,P-001,D-001\n",
        )
        registry = vc.load_registry(self.root)
        self.assertIsNotNone(registry)
        report = vc.Report(strict=False)
        vc.validate_planning_artifacts(self.root, registry, report)  # type: ignore[arg-type]
        self.assertTrue(any(i.code == "DAY_MAP_LESSON_TYPE" for i in report.issues))

    def test_module_allocation_wrong_sum_is_an_error(self) -> None:
        self._write(
            "reference/MODULE-ALLOCATION.csv",
            "module_id,pathway,day_count\nM01,core,8\nEXT-A,extension,6\n",
        )
        registry = vc.load_registry(self.root)
        self.assertIsNotNone(registry)
        report = vc.Report(strict=False)
        vc.validate_planning_artifacts(self.root, registry, report)  # type: ignore[arg-type]
        self.assertTrue(any(i.code == "MODULE_ALLOCATION_CORE" for i in report.issues))


class StrictCompleteFixtureTests(unittest.TestCase):
    """Prove strict mode can pass when the fixture is genuinely complete.

    The fixture is generated in a temporary directory only; it is not curriculum
    content and is never written into the repository.
    """

    LESSON = """---
day_id: {day}
title: "Synthetic {day}"
pathway: {pathway}
module: {module}
extension_group: {group}
mandatory_disciplines: [D-001]
prerequisites: []
lesson_type: introduction
related_projects: [P-001]
practical_exercises: [LAB-001]
assessment_ids: [A-001]
effort_hours: 5
status: PLANNED
---

## 1. Context
## 2. Measurable learning outcomes
## 3. Prerequisites
## 9. Independent challenge
## 10. Testing and debugging
## 13. Completion criteria
## 14. Assessment evidence
## 15. Project connection
## 16. References and verification
"""

    CONCERNS = [
        "Accessibility and inclusive design",
        "Internationalization and localization",
        "Feature flags and rollback",
        "Software supply-chain security and SBOM",
        "Chaos engineering and recovery",
        "FinOps and cost optimization",
        "Data governance and provenance",
        "Privacy engineering",
        "AI risk assessment and red teaming",
        "Human-in-the-loop approval",
        "AI observability and tracing",
    ]

    MANIFEST = [
        "reference/SOURCE-AUDIT.md",
        "reference/SOURCE-DECISIONS.md",
        "projects/PROJECT-INDEX.md",
        "projects/PROJECT-DAY-TRACEABILITY.csv",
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

    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="curriculum-strict-"))
        (self.root / "reference").mkdir()
        shutil.copy(
            REPO_ROOT / "reference" / "curriculum-registry.json",
            self.root / "reference" / "curriculum-registry.json",
        )

        for day in range(1, 301):
            module = min((day - 1) // 15 + 1, 20)
            self._write(
                f"book/core/day-{day:03d}/README.md",
                self.LESSON.format(
                    day=f"DAY-{day:03d}", pathway="core", module=module, group="null"
                ),
            )
        groups = ["A"] * 6 + ["B"] * 10 + ["C"] * 10 + ["D"] * 4
        for offset, group in enumerate(groups, start=301):
            self._write(
                f"book/extension/day-{offset:03d}/README.md",
                self.LESSON.format(
                    day=f"DAY-{offset:03d}", pathway="extension", module=0, group=group
                ),
            )

        checklist = "\n".join(
            f"| {n} | {concern} | D-001 | no | not_applicable | Not applicable to fixture. |"
            for n, concern in enumerate(self.CONCERNS, start=1)
        )
        for project in range(1, 13):
            self._write(
                f"projects/{project:02d}-synthetic/PROJECT-SPEC.md",
                f"""---
project_id: P-{project:03d}
title: "Synthetic project P-{project:03d}"
status: DRAFTED
stages:
  - learning
  - engineering
  - production
mandatory_disciplines: []
related_days: [DAY-001]
extension_group: null
---

## 2. Problem brief
## 3. Learning outcomes
## 5. Requirements
## 6. Domain model
## 7. Data design
## 9. API/event contracts
## 10. Security, privacy and responsible AI
## 11. Cross-cutting engineering checklist
| # | Concern | Discipline ID(s) | Applies | Status | Evidence / justification |
|---|---|---|---|---|---|
{checklist}
## 12. Three stages
### A --- Learning version
### B --- Engineering version
### C --- Production-minded version
## 13. Milestone plan
## 14. Test strategy
## 16. Assessment
## 17. Defense questions
## 18. References
""",
            )

        self._write(
            "labs/L.md",
            "---\nlab_id: LAB-001\ntitle: Lab\ndisciplines: [D-001]\n---\n",
        )
        self._write(
            "assessments/A.md",
            "---\nassessment_id: A-001\ntitle: A\ndisciplines: [D-001]\nstatus: PLANNED\n---\n",
        )
        rows = [
            "discipline_id,discipline_name,lesson_ids,practical_ids,assessment_ids,project_ids,notes"
        ]
        rows += [f"D-{i:03d},Name,DAY-001,LAB-001,A-001,P-001," for i in range(1, 26)]
        self._write("reference/topic-traceability.csv", "\n".join(rows) + "\n")

        self._write(
            "CURRICULUM-INDEX.md",
            "# Index\n\nCore 300 days, extension 30 days, total 330 days, 1,650 hours.\n",
        )
        day_rows = [
            "day_id,pathway,module_id,lesson_type,study_hours,assessment_id,"
            "project_ids,mandatory_discipline_ids"
        ]
        for day in range(1, 301):
            day_rows.append(
                f"DAY-{day:03d},core,M01,introduction,5,A-001,P-001,D-001"
            )
        for offset, group in enumerate(groups, start=301):
            day_rows.append(
                f"DAY-{offset:03d},extension,EXT-{group},introduction,5,A-001,P-001,D-001"
            )
        self._write("reference/DAY-MAP.csv", "\n".join(day_rows) + "\n")

        module_rows = ["module_id,pathway,day_count"]
        module_rows += [f"M{i:02d},core,15" for i in range(1, 21)]
        module_rows += [
            "EXT-A,extension,6",
            "EXT-B,extension,10",
            "EXT-C,extension,10",
            "EXT-D,extension,4",
            "TOTAL,,330",
        ]
        self._write("reference/MODULE-ALLOCATION.csv", "\n".join(module_rows) + "\n")

        project_rows = ["project_id,project_name,status"]
        project_rows += [f"P-{i:03d},Synthetic {i},PLANNED" for i in range(1, 13)]
        self._write("reference/project-traceability.csv", "\n".join(project_rows) + "\n")

        self._write(
            "reference/requirement-traceability.csv",
            "requirement_id,source_document,curriculum_requirement,status\n"
            "REQ-001,MASTER-CURRICULUM.md,Synthetic requirement,PLANNED\n",
        )

        for relative in self.MANIFEST:
            self._write(relative, "")

    def tearDown(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)

    def _write(self, relative: str, content: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_strict_complete_fixture_passes(self) -> None:
        self.assertEqual(vc.main(["--root", str(self.root), "--strict"]), 0)


if __name__ == "__main__":
    unittest.main()
