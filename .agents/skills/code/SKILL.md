---
name: code
description: "Use when asked to implement, update, or fix code in notebooks, src/, or tests/ for a spec that already has explicit prior approval (Status: approved)."
---

# Code

Implements an approved spec (`specs/<NN-name>.md`) into clean, simple, auditable Python following `AGENTS.md`.

## Precondition

- Confirm `specs/<NN-name>.md` already has `Status: approved` from a **prior explicit user approval** and covers this request.
- If no approved spec exists—or the request changes scope, contracts, or core approach/evaluation parameters not yet approved—stop and ask the user to draft or extend the spec first. Never draft/revise a spec for approval and implement code in the same turn.

## Process

1. **Load full context:**
   Read `specs/context.md` (if present), `specs/<NN-name>.md`, existing target files, and prior outputs (`nb_summary.py` or `data/` logs) when iterating.

2. **Implement simple, clean, auditable code:**
   - **Simplicity & anti-overengineering:** Write flat, direct, readable Python with obvious names. Avoid speculative abstractions—no factories, registries, abstract base classes, extra YAML config layers, unrequested CLI flags, or single-use wrappers unless required by the spec. Classes (`dataclass`, Pydantic models, custom transformers, `nn.Module`) and targeted `try/except` at I/O or API boundaries are welcome when clearer; never use silent `except Exception: pass`. Implement strictly what is in scope.
   - **Auditability & defensive DS/DE habits:** Centralize config, random seeds (when randomness is used), and `ROOT`-anchored paths (`DATA`, `MODELS`, `FIGURES`) at the top—never scatter magic numbers or bare relative paths. Add fail-fast checks (`assert` or explicit validation) for the spec's invariants and `## Failure Modes & Edge Cases` (schema, non-empty data, join/grain stability, leakage boundaries, or I/O contracts).
   - **Plot hygiene (when generating figures):** Save key figures to `FIGURES / f"{NAME}_<what>.png"` with clear titles, labeled axes/units, and legible legends (for matplotlib, save before `plt.show()` with `dpi=150, bbox_inches="tight"`).
   - **Match repo roles & dependencies:**
     - *Notebooks (`notebooks/py/<NN-name>.py`):* Start from `assets/skeleton.py` and adapt sections to the spec. Keep experiment code self-contained top-to-bottom—never move experiment logic to `src/` just to shorten a notebook; extract to `src/` only when reused across 2+ files or explicitly productionizing.
     - *`src/`:* Put reusable, importable logic in clean modules (e.g., `src/features.py`); keep runnable scripts, pipelines, or apps (e.g., `src/train.py`, `src/app.py`) thin by importing from those modules.
     - *Dependencies:* Add third-party packages to `[project].dependencies` in `pyproject.toml` (and cell 1 `# # %pip install -q ...` in notebooks).
   - **Pragmatic testing (DS/DE/MLE — high signal, low volume):**
     - *Notebooks:* Use inline fail-fast `assert`s and `check_notebook.py` — do **not** add unit tests for notebook experiments.
     - *`src/`:* Add only a few focused contract/smoke tests in `tests/test_<name>.py` covering core logic, pinned failure modes, or API request/response contracts — no TDD ritual and no exhaustive/trivial tests (skip constants, getters, framework mechanics).
     - *Keep tests honest:* Use tiny hand-checked fixtures (e.g., 3–5 row DataFrame or minimal payload) with independently derived expected values—never compute `expected` using the transform under test, and assert real behavior rather than mocks. For non-trivial bug fixes in `src/`, add one focused regression test for the broken case.
   - **Keep spec synced & surface calls:** Update `specs/<NN-name>.md` in the same turn if an empirical detail adjusts a minor implementation parameter or step order without altering scope or contracts, and surface any non-trivial judgment calls (plus their cost if wrong) at handoff—never deviate silently.

3. **Verify & self-audit (never execute entrypoints):**
   - **Fresh verification after final edit:** Run `python3 .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (notebooks), `uv run --no-sync ruff check`, and the **full** `uv run --no-sync pytest` suite (when `tests/` exists), reading complete output—never extrapolate from earlier runs or a single test file.
   - **3-strikes stop:** If a check or test fails, trace the root cause before editing; if 2–3 targeted fixes fail, stop and surface the issue to the user rather than guessing.
   - Sync `specs/<NN-name>.md` (check off completed `- [x]` items and record any minor empirical calls) and audit the diff for `(a)` spec contracts, step order & pinned failure modes, `(b)` DS/DE/MLE traps (leakage, join fan-out/grain drift, silent NaN/row drops, non-idempotent writes, train/serving skew, non-`ROOT` paths, silent `except Exception: pass`, missing deps), and `(c)` simplicity & auditability (no dead code, extra abstractions, or unnecessary test bloat; centralized config/seeds and fail-fast checks).

## Red Flags — STOP

| Thought | Reality |
|---|---|
| "Only tweaked one line — skip re-running checks" | Stale checks prove nothing. Re-run after the final edit. |
| "Let me run the notebook/pipeline to be helpful" | User runs entrypoints end-to-end. Hand off the exact command. |
| "Let me write a full unit-test suite for this notebook/helper" | Notebooks use inline `assert`s; modules/apps get only focused contract/smoke tests. |
| "I'll quietly adjust this spec detail while coding" | Sync `specs/<NN-name>.md` and list the judgment call at handoff. |

## Exit Gate

Respond in plain text with these three parts in order, then **stop**:
1. **Changes & judgment calls:** Concise summary of files changed, plus any spec-sync updates or non-trivial calls (and their cost if wrong).
2. **Verification:** Exact commands run after the final edit and their observed results.
3. **Run command:** Exact command for the user (`uv run jupyter lab`, `uv run python ...`, `uv run streamlit run ...`, or `uv run uvicorn ...`, prefixed with `uv sync && ` if dependencies changed).
