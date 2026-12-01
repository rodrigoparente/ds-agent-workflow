---
name: code
description: Implement, update, or refine code from an approved spec—whether a self-contained notebook (jupytext .py paired with .ipynb), reusable src/ module, pipelines/ job or DAG, apps/ service, or unit test suite. Use once a spec is approved (`Status: approved`) and the user wants it implemented, revised, or fixed; if no approved spec exists, use `spec` first.
---

# Code

Implements an approved spec (`specs/<NN-name>.md`) into `notebooks/py/<NN-name>.py`, `src/`, `pipelines/`, `apps/`, and/or `tests/`, following `AGENTS.md`.

## Process

1. **Verify & sync spec:**
   - Read `specs/context.md` (if present) and `specs/<NN-name>.md` (plus `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb` or logs in `data/` when iterating).
   - Confirm `specs/<NN-name>.md` is `Status: approved` and matches this request; otherwise run `spec` first.
   - If a direct tweak during coding/debugging or an empirical discovery changes a parameter, step order, or contract, **update `specs/<NN-name>.md` in the same turn** so spec and code never drift.
2. **Implement with direct, right-sized code:**
   - **Dependencies & paths:** Add third-party packages to `[project].dependencies` in `pyproject.toml` (and cell 1 `# # %pip install -q ...` in notebooks). Anchor `DATA`, `MODELS`, and `FIGURES` to repo `ROOT` (walking up to `pyproject.toml`), never bare relative paths.
   - **Notebooks (`notebooks/py/<NN-name>.py`) — self-contained & readable:** Start from `assets/skeleton.py`. Keep experiment code **self-contained inside the notebook** so it reads top-to-bottom in one file—**never** push experiment logic into `src/` just to shorten a notebook. Prefer direct, idiomatic `pandas`/`polars`/`numpy`/`sklearn` expressions over single-use wrapper functions or custom orchestration classes. Keep plots concise (~5–10 lines), save key figures to `FIGURES / f"{NAME}_<what>.png"` before `plt.show()`, and assert data/leakage invariants inline. Move code to `src/` only when genuinely reused across 2+ notebooks/pipelines or explicitly being productionized.
   - **Core modules (`src/`), pipelines (`pipelines/`), & apps (`apps/`):** Put reusable, pure, importable logic (transforms, features, models, schemas) in `src/` with tests in `tests/test_<name>.py`. Keep `pipelines/` (batch/ETL/training jobs, orchestrator DAGs) and `apps/` (FastAPI/Streamlit) thin by importing logic from `src/`. Classes (`dataclass`, Pydantic models, custom transformers, `nn.Module`) and targeted `try/except` at I/O/API boundaries are welcome whenever they make code clearer; never add speculative abstractions, single-use wrappers, unrequested features, or silent `except Exception: pass`.
3. **Verify static checks, smoke tests & spec compliance:**
   - Run `python3 .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (for notebooks), `uv run --no-sync ruff check`, and `uv run --no-sync pytest` (if tests exist).
   - Run a fast, local, non-destructive **smoke test / dry-run** on synthetic or tiny sampled data (writing only to `/tmp` or test fixtures, `< 30s`) when useful to verify end-to-end wiring.
   - **Spec-Compliance & Simplicity Audit:** Check off completed `- [x]` items in `specs/<NN-name>.md` and verify: (a) pipeline steps execute in the exact order specified (especially split before stateful transforms), (b) all parameters and data-contract checks are implemented, and (c) nothing out-of-scope or over-engineered (single-use wrappers, unnecessary fallbacks, unrequested plots) was added.
4. **Handoff & context sync:**
   - Do **not** execute full-dataset runs, expensive training/queries, or external writes unless explicitly asked. Hand off with the exact `uv run ...` command (prefixed with `uv sync && ` if unsynced packages were added).
   - Once user-confirmed runs finish an initiative, set `Status: done` in `specs/<NN-name>.md` and update `specs/context.md` directly if permanent project truths changed.
