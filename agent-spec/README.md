# Full-Stack AI Course & Project Generator Agent

This package equips an AI coding agent to author the full 330-day
Full-Stack AI Engineer course and all 12 portfolio projects from the
repository's eight authoritative curriculum documents.

## Required source files

Keep these in the repository root: `MASTER-CURRICULUM.md`,
`PROJECT-MAP.md`, `CONCEPT-DEPENDENCY-MAP.md`, `TECH-STACK-STRATEGY.md`,
`ASSESSMENT-STRATEGY.md`, `LEARNING-METHODOLOGY.md`, `CONTRIBUTING.md`,
and `README.md`.

The agent reads these files; it must not replace or silently modify
them. Generated material belongs in `book/`, `projects/`, `labs/`,
`assessments/`, and `reference/`.

## Install

Copy `AGENTS.md` into the repository root (or merge it into the existing
root agent instructions). Keep `agent-spec/` alongside it.

## Recommended repository structure

``` text
repo/
├── AGENTS.md
├── [eight authoritative source documents]
├── agent-spec/
├── book/
├── projects/
├── labs/
├── assessments/
└── reference/
```

## First task

Read all source documents. Produce a source audit, a complete 330-day
index, a 25-discipline traceability matrix, and a project-to-day map. Do
not generate all lesson bodies immediately. Validate the blueprint
first, then generate one module or a small batch at a time and one
project milestone at a time.
