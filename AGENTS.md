# Data Science, MLE & DE Workflow & Agent Guidelines

## Workflow

Core lifecycle: **Brainstorm → Spec ↔ Code (+ Verify) → Run** (`.agents/skills/`).
Add-on skills: `research` (`docs/research/<name>.md`), `report` (`docs/reports/<NN-name>.md`), `presentation` (`docs/presentations/<name>/`).

- **One stage per turn (hard stop):** Never chain skills or auto-advance between stages (`research`, `brainstorm`, `spec`, `code`, `report`, `presentation`). Finish the current skill's single deliverable, summarize it in plain text, and stop until the user explicitly directs the next step.
- **Align before producing:** Whenever goal, scope, or mode is unstated, clarify first rather than silently assuming defaults or rushing into artifacts. Use structured questions (recommended option first) for genuine open choices, and plain text for confirmations or approvals.
- **Explore vs. specify:** Default to `brainstorm` whenever *what* to build or *how* to approach it is still open; use `spec` only once a concrete direction is chosen (or when updating an existing spec). Never write code before the user has reviewed and approved `specs/<NN-name>.md` (`draft | approved | done`). Always document grain, pipeline/transformation ordering, split/leakage boundaries, and out-of-scope items, and create/update `specs/context.md` whenever an initiative is marked `done`.
- **Direct, self-contained code:** Keep notebooks self-contained and idiomatic—never move experiment logic to `src/` just to shorten a notebook. Use `src/` for genuinely reusable/tested logic, `pipelines/` for runnable batch/ETL/training jobs & DAGs, and `apps/` for APIs/UIs. Classes and targeted `try/except` are welcome when they make code clearer; avoid single-use wrappers, speculative abstractions, and unrequested extras.

## Repository Layout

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

- **Naming:** Sequential two-digit prefixes (`01-sales-eda`, `02-baseline`) across `specs/`, `notebooks/`, `docs/reports/`, and `docs/figures/`; user-chosen `<name>` for `src/`, `pipelines/`, `apps/`, `docs/research/`, and `docs/presentations/`.

## Agent Boundaries & Control

- **Agent (allowed freely — inspect & verify):** Lightweight data profiling in `data/` (schemas, grain, row counts, null/distribution profiles, small samples—never dump large tables into context); static checks and helper tools (`uv run --no-sync ruff`, `.agents/` tools: `check_notebook.py`, `nb_summary.py`, `export_docx.py`, skill scripts); writing and running targeted unit/contract tests in `tests/` (`uv run --no-sync pytest`) on synthetic or small fixtures (e.g., schemas, transforms, APIs); read-only git/shell commands; `soffice`/`pdftoppm` for slide previews.
- **User (never run without explicit request — execute & mutate):** Running project entrypoints end-to-end (`notebooks/py/*.py`, `notebooks/*.ipynb`, `pipelines/`, `apps/`) regardless of runtime or data size; model training/sweeps; external/paid calls or DB/cloud writes; environment/lockfile changes (`uv add`, `uv remove`, `uv sync`); destructive git/filesystem commands (`rm -rf`, `git push --force`, `git reset --hard`). Hand off the exact run command instead.
- **Secrets & notebooks:** Never read, print, or commit `.env*` or `~/.ssh`. Never open/edit `notebooks/*.ipynb` directly—edit `notebooks/py/<NN-name>.py` (synced via `check_notebook.py`) and inspect outputs via `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
