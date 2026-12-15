# Defect Register

Defects found in the pre-refactor generator/validator and their resolution.
Evidence is reproducible from `reference/DAY-MAP.csv` and the traceability CSVs.

| ID | Defect | Resolution | Status | Evidence |
|---|---|---|---|---|
| DEFECT-01 | Every day inherited the whole module discipline list. | Per-day discipline assignments come from MODULE_DISCIPLINE_DAYS. | FIXED | DAY-MAP.csv mandatory_discipline_ids varies within modules. |
| DEFECT-02 | Every day inherited all module projects. | Day projects come from PROJECT_MILESTONES and their local day ranges. | FIXED | DAY-MAP.csv project_ids/project_milestone vary per day. |
| DEFECT-03 | Prerequisites and transfer were just the previous/next day. | Prerequisites use module prerequisites plus revisited-concept introducers; transfer targets use reverse dependencies. | FIXED | DAY-MAP.csv prerequisite_day_ids and transfer_to are non-linear. |
| DEFECT-04 | Practical activities were generic placeholders. | Activities are derived from the authored day title and lab id; milestone deliverables name the build. | FIXED | DAY-MAP.csv practical_activity and project_application. |
| DEFECT-05 | Lesson types alternated by odd/even index. | MODULE_LESSON_TYPES authors one lesson type per day. | FIXED | DAY-MAP.csv lesson_type is explicit per day. |
| DEFECT-06 | Milestone IDs were fabricated as module-number placeholders. | PROJECT_MILESTONES defines stable milestone IDs with phases, day ranges and acceptance criteria. | FIXED | curriculum-registry.json project_milestones. |
| DEFECT-07 | Discipline traceability was offset based. | Traceability resolves first mention/introduction/practice/assessment from actual day fields. | FIXED | topic-traceability.csv first_* columns. |
| DEFECT-08 | New-topic traceability used offsets instead of anchors. | NEW_TOPICS carries explicit (module, local_index) anchors for every stage. | FIXED | new-topics-traceability.csv. |
| DEFECT-09 | Project coverage was inflated by assigning all disciplines to M33. | Project coverage is the union of milestone disciplines only. | FIXED | project-traceability.csv disciplines and milestones. |
| DEFECT-10 | Requirement traceability was incomplete. | REQUIREMENTS extracts substantive requirements from all authoritative sources with module/project mappings. | FIXED | requirement-traceability.csv. |
