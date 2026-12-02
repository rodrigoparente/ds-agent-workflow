---
name: code
description: Implement, update, or refine code from an approved spec—self-contained notebooks (jupytext .py paired with .ipynb), reusable src/ modules, pipelines/, apps/, or tests/. Use only after the user has explicitly approved specs/<NN-name>.md (Status: approved); otherwise use spec first.
---

# Code

Implements an approved spec (`specs/<NN-name>.md`) into `notebooks/py/<NN-name>.py`, `src/`, `pipelines/`, `apps/`, and/or `tests/`, following `AGENTS.md`.

## Process

1. **Verify approved spec (HARD GATE):**
   - Read `specs/context.md` (if present), `specs/<NN-name>.md`, and relevant outputs (`python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb` or logs in `data/`) when iterating.
   - Confirm `specs/<NN-name>.md` is already `Status: approved` from a **prior explicit user approval** and matches this request. Never run `code` in the same turn a spec was drafted or revised; if no approved spec exists, run `spec` first and stop for approval.
   - If an implementation tweak or empirical discovery changes a parameter, step order, or contract, **update `specs/<NN-name>.md` in the same turn** so spec and code never drift.
2. **Implement right-sized code:**
   - **Dependencies & paths:** Add third-party packages to `[project].dependencies` in `pyproject.toml` (and cell 1 `# # %pip install -q ...` in notebooks). Anchor `DATA`, `MODELS`, and `FIGURES` to repo `ROOT` (walking up to `pyproject.toml`), never bare relative paths.
   - **Notebooks (`notebooks/py/<NN-name>.py`) — self-contained & readable:** Start from `assets/skeleton.py`. Keep experiment code self-contained top-to-bottom—**never** move experiment logic to `src/` just to shorten a notebook. Prefer direct, idiomatic expressions over single-use wrappers; save key figures to `FIGURES / f"{NAME}_<what>.png"` before `plt.show()`; assert data/leakage invariants inline. Extract to `src/` only when reused across 2+ files or explicitly productionizing.
   - **Core (`src/`), `pipelines/`, & `apps/`:** Put reusable, importable logic (transforms, features, models, schemas) in `src/` with tests in `tests/test_<name>.py`. Keep `pipelines/` and `apps/` thin by importing from `src/`. Classes (`dataclass`, Pydantic models, custom transformers, `nn.Module`) and targeted `try/except` at I/O/API boundaries are welcome when clearer; avoid speculative abstractions, single-use wrappers, unrequested extras, and silent `except Exception: pass`.
3. **Verify & audit (never execute entrypoints):**
   - Run `python3 .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (formats, lints, validates, and syncs `.ipynb` **without executing it**), `uv run --no-sync ruff check`, and `uv run --no-sync pytest` (if tests exist).
   - You may write and run targeted unit/contract tests in `tests/` (via `pytest`, using synthetic or small fixtures) to validate schemas, transforms, or APIs.
   - **Never execute project entrypoints end-to-end** (`notebooks/py/*.py`, `notebooks/*.ipynb`, `pipelines/`, `apps/`), regardless of runtime or data size, unless explicitly asked.
   - **Spec-compliance & simplicity audit:** Check off completed `- [x]` items in `specs/<NN-name>.md` and verify: (a) pipeline steps execute in exact specified order (split before stateful transforms), (b) all parameters and data contracts are implemented, and (c) nothing out-of-scope or over-engineered was added.
4. **Handoff & stop (HARD GATE):**
   - Hand off with the exact execution command (`uv run jupyter lab` for notebooks, or `uv run python ...` for pipelines/apps, prefixed with `uv sync && ` if unsynced packages were added) in plain text and **stop**. Never auto-start `report`, `presentation`, or another skill.
   - Once user-confirmed runs finish an initiative, set `Status: done` in `specs/<NN-name>.md` and update `specs/context.md` if permanent project truths changed.
