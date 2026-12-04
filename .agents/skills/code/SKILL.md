---
name: code
description: "Implement an approved specs/<NN-name>.md cleanly, simply, and auditably across notebooks, src/, pipelines/, apps/, and tests/. Use only after explicit prior user approval (Status: approved)."
---

# Code

Implements an approved spec (`specs/<NN-name>.md`) into clean, simple, auditable Python following `AGENTS.md`.

## Precondition

- Confirm `specs/<NN-name>.md` already has `Status: approved` from a **prior explicit user approval** and covers this request.
- If no approved spec exists—or the request changes scope, contracts, or parameters not yet approved—stop and ask the user to draft or update the spec first. Never draft/revise a spec for approval and implement code in the same turn.

## Process

1. **Load full context:**
   Read `specs/context.md` (if present), `specs/<NN-name>.md`, existing target files, and prior outputs (`nb_summary.py` or `data/` logs) when iterating.

2. **Implement simple, clean, auditable code:**
   - **Simplicity & anti-overengineering:** Write flat, direct, readable Python with obvious names. Avoid speculative abstractions—no factories, registries, abstract base classes, extra YAML config layers, unrequested CLI flags, or single-use wrappers unless required by the spec. Classes (`dataclass`, Pydantic models, custom transformers, `nn.Module`) and targeted `try/except` at I/O or API boundaries are welcome when clearer; never use silent `except Exception: pass`. Implement strictly what is in scope.
   - **Auditability & defensive DS/DE habits:** Centralize config, random seeds, and `ROOT`-anchored paths (`DATA`, `MODELS`, `FIGURES`) at the top—never scatter magic numbers or use bare relative paths. Add fail-fast `assert` checks for critical contracts: required columns, grain uniqueness, row-count stability across joins, non-empty outputs, and zero train/test overlap or temporal leakage. Prefer pure deterministic transform functions and vectorized ops over row loops.
   - **Plot hygiene:** Save key figures to `FIGURES / f"{NAME}_<what>.png"` before `plt.show()` with `dpi=150, bbox_inches="tight"`, a clear descriptive title, labeled axes (with units), and legible legends/ticks.
   - **Match repo roles & dependencies:**
     - *Notebooks (`notebooks/py/<NN-name>.py`):* Start from `assets/skeleton.py` (adapt or drop the parquet cache block if unneeded). Keep experiment code self-contained top-to-bottom—never move experiment logic to `src/` just to shorten a notebook; extract to `src/` only when reused across 2+ files or explicitly productionizing.
     - *`src/`, `pipelines/`, `apps/`:* Put reusable, importable logic in `src/` with focused tests in `tests/test_<name>.py`; keep `pipelines/` and `apps/` thin by importing from `src/`.
     - *Dependencies:* Add third-party packages to `[project].dependencies` in `pyproject.toml` (and cell 1 `# # %pip install -q ...` in notebooks).
   - **Keep spec synced:** If an implementation detail or empirical discovery changes a parameter, step order, or contract, update `specs/<NN-name>.md` in the same turn so spec and code never drift.

3. **Verify & self-audit (never execute entrypoints):**
   - Run `python3 .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (notebooks), `uv run --no-sync ruff check`, and `uv run --no-sync pytest` (when tests exist). Write and run targeted `pytest` tests on synthetic or small fixtures for schemas, transforms, or APIs.
   - Check off completed `- [x]` items in `specs/<NN-name>.md` and audit the diff:
     - *(a) Contract & ordering:* Split happens before stateful transforms; all spec parameters and data contracts are met.
     - *(b) Simplicity:* Dead code, unused imports, and unnecessary wrappers are removed.
     - *(c) Auditability:* Seeds, `ROOT`-anchored paths, and invariant assertions are explicit.

## Exit Gate

- Hand off in plain text with a concise summary of changes, verification results, and the exact run command (`uv run jupyter lab` for notebooks or `uv run python ...` for pipelines/apps, prefixed with `uv sync && ` if new dependencies were added), then **stop**.
