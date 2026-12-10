# <Project name>

<!-- Project overview: someone reading only this file should understand what the project is,
how it is built, and where it stands, without implementation details.
Rules: ~1–2 pages; outcomes and structure, never parameters or code; rewrite in place, never
append history. Summary, Goal, Architecture, and Work So Far are required; adapt or drop the
rest to fit the project. Prefer tables and mermaid diagrams where they read faster than prose.
Delete this comment once filled in. -->

> One-paragraph summary: what this project does, for whom, and where it stands today.

## Goal
The problem, who uses the result, the decision it informs, and what success looks like for the
project as a whole (not per spec).

## Data
| Source | What it is | Grain | Period / size | Notes |
|---|---|---|---|---|
| `data/<file>` | ... | ... | ... | ... |

## Architecture
```mermaid
flowchart LR
    raw[(Raw data)] --> nb[Notebooks: exploration]
    raw --> mod[src modules] --> out[(Models / outputs)]
```

| Component | Role | Path | How to run |
|---|---|---|---|
| ... | ... | ... | ... |

**Stack:** main libraries · **External:** services/databases and required credentials by name (see `.env.example`)

## Key Decisions
Project-wide choices every spec follows (e.g., target definition, holdout period, primary metric, runtime target).

| Decision | Why |
|---|---|
| ... | ... |

## Work So Far
One row per finished spec (added at closeout).

| Spec | Summary | Report |
|---|---|---|
| [NN-name](NN-name.md) | One-sentence outcome. | [NN](../docs/reports/NN-name.md) or — |

## Next
Planned phases and open directions, in 1–3 lines.
