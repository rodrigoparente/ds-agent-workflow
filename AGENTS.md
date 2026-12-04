# Data Science, MLE & DE Workflow & Agent Guidelines

## Workflow & Control

Core lifecycle: **Brainstorm → Spec ↔ Code (+ Verify) → Run** (`.agents/skills/`).
Optional add-on skills: `research` (`docs/research/<name>.md`), `report` (`docs/reports/<NN-name>.md`), `presentation` (`docs/presentations/<name>/`).

- **Skill routing (invoke before acting):** Before responding to any workflow request, invoke the matching skill by name (via the `Skill` tool when available; otherwise load its `SKILL.md`) based on user intent—even when the user does not name it. Do not read `SKILL.md` via shell/`Read` when a `Skill` tool is available:
  - Understand the project, explore ideas, plan improvements, or decide what/how to build → `brainstorm`
  - Define, extend, or revise a concrete plan/contract before coding → `spec`
  - Implement or update code for an already-approved spec (`Status: approved`) → `code`
  - Summarize observed outputs, findings, or close out a run → `report`
  - Learn or compare external concepts, methods, or tools (not this repo) → `research`
  - Build slides, a deck, or a talk → `presentation`
- **One stage per turn (hard stop):** Complete only the active skill's deliverable, summarize it in plain text, and stop until the user explicitly directs the next step. Never auto-advance or chain skills.
- **Strict spec gate:** Never write or modify project code before `specs/<NN-name>.md` has `Status: approved` from a prior explicit user approval. Follow-ups and bug fixes extend an existing spec and re-enter approval.
- **Clarify before producing:** When goal, scope, or mode is unstated, ask rather than silently assuming defaults. Use structured questions (recommended option first) for genuine open choices, and plain text for confirmations or approvals.
- **Initiative closeout (`specs/context.md`):** Once user-confirmed runs finish an initiative, set `specs/<NN-name>.md` to `Status: done` and create or update `specs/context.md` in place as a concise current snapshot—never a changelog—covering: *Project & Current State*, *Data & Inputs*, *Settled Rules & Decisions*, and *Shared Code & Artifacts*.

## Standard Layout & Naming

```text
specs/          <NN-name>.md (draft | approved | done) & context.md (living snapshot)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable, importable core logic (transforms, features, models, schemas)
pipelines/      runnable batch jobs, ETL/training scripts, & orchestrator DAGs
apps/           interactive & serving entrypoints (APIs, dashboards)
tests/          unit & integration tests (test_<name>.py)
models/         serialized models & artifacts (git-ignored)
data/           local datasets, run logs, & outputs (git-ignored)
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- **Naming:** Sequential two-digit prefixes (`01-sales-eda`, `02-baseline`) across `specs/`, `notebooks/`, `docs/reports/`, and `docs/figures/`; descriptive `<name>` for `src/`, `pipelines/`, `apps/`, `docs/research/`, and `docs/presentations/`.
- **Patterns first, explicit exceptions:** Follow this layout by default so work stays predictable and auditable. If a task genuinely does not fit these roles, propose the exception in `specs/<NN-name>.md` for user approval rather than improvising or forcing an awkward fit.

## Execution Boundaries & Safety

- **Agent (allowed freely — inspect & verify):** Lightweight data inspection in `data/` (e.g., schemas, sizes/counts, distributions, small samples—never dump large datasets into context); static checks and helper tools (`uv run --no-sync ruff`, `.agents/` tools: `check_notebook.py`, `nb_summary.py`, `export_docx.py`, skill scripts); writing and running targeted unit/contract tests in `tests/` (`uv run --no-sync pytest`) on synthetic or small fixtures (e.g., core logic, contracts, APIs); read-only git/shell commands; `soffice`/`pdftoppm` for slide previews.
- **User (never run without explicit request — execute & mutate):** Running project entrypoints end-to-end (`notebooks/py/*.py`, `notebooks/*.ipynb`, `pipelines/`, `apps/`) regardless of runtime or data size; model training/sweeps; external/paid calls or DB/cloud writes; environment/lockfile changes (`uv add`, `uv remove`, `uv sync`); destructive git/filesystem commands (`rm -rf`, `git push --force`, `git reset --hard`). Hand off the exact run command instead.
- **Secrets & notebooks:** Never read, print, or commit `.env*` or `~/.ssh`. Never read or edit `notebooks/*.ipynb` directly—edit `notebooks/py/<NN-name>.py` (synced via `check_notebook.py`) and inspect outputs via `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
