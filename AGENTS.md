# Data Science, MLE & DE Workflow & Agent Guidelines

## Workflow

Core lifecycle: **Brainstorm (optional) → Spec ↔ Code (+ Verify) → Run** (`.agents/skills/`).
Optional add-on skills: `research` (`docs/research/<name>.md`), `report` (`docs/reports/<NN-name>.md`), `presentation` (`docs/presentations/<name>/`).

- **Brainstorm & spec first:** Use `brainstorm` for new/open problems to inspect data and weigh 2–3 approaches before writing a spec. Keep `specs/<NN-name>.md` (`draft | approved | done`) and living `specs/context.md` synced; always document grain, pipeline/transformation ordering, split/leakage boundaries, and out-of-scope items.
- **Direct, self-contained code:** Keep notebooks self-contained and idiomatic—never move experiment logic to `src/` just to shorten a notebook. Use `src/` for genuinely reusable/tested logic, `pipelines/` for runnable batch/ETL/training jobs & DAGs, and `apps/` for APIs/UIs. Classes and targeted `try/except` are welcome when they make code clearer; avoid single-use wrappers, speculative abstractions, and unrequested extras.
- **Natural interaction:** Use structured questions (recommended option first) only to clarify genuine open choices—never for yes/no confirmations or approvals (handle those in plain text).

## Repository Layout

```text
specs/          <NN-name>.md (draft | approved | done) & optional context.md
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

- **Allowed freely (fast, local, non-destructive):** Inspect data schemas, grain, row counts, null/distribution profiles, and small samples in `data/` (never dump huge raw tables into context); run `uv run --no-sync pytest`/`ruff`, `.agents/` helper tools (`check_notebook.py`, `nb_summary.py`, `export_docx.py`, skill scripts), and fast local smoke tests/dry-runs on synthetic or tiny samples (`< 30s`, no external writes); read-only git/shell commands; `soffice`/`pdftoppm` for slide previews.
- **Pause & ask / hand off to user:** Full-dataset runs, model training/sweeps, or long notebook executions (hand off with the exact `uv run ...` command); external/paid calls or DB/cloud writes; environment/lockfile changes (`uv add`, `uv remove`, `uv sync`); destructive git/filesystem commands (`rm -rf`, `git push --force`, `git reset --hard`).
- **Secrets & notebooks:** Never read, print, or commit `.env*` or `~/.ssh`. Never open/edit `notebooks/*.ipynb` directly—edit `notebooks/py/<NN-name>.py` (synced via `check_notebook.py`) and inspect outputs via `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
