---
name: code
description: "Use when asked to implement, update, or fix code in notebooks/, src/, or tests/ for a spec that already has explicit prior approval (Status: approved)."
---

# Code

Implements an approved spec (`specs/<NN-name>.md`) into clean, simple, auditable code (Python by default, or the language specified in the spec) following `AGENTS.md`.

## Precondition

- Confirm **prior explicit user approval** for `specs/<NN-name>.md` covering this request (if the user explicitly approved a `Status: draft` spec, update it to `Status: approved` before editing code).
- If no approved spec exists—or the request changes scope, contracts, or parameters not yet approved (or reopens a `Status: done` spec)—stop and ask the user to draft or extend the spec first. Clear implementation defects violating an already-`approved` spec are in scope. Never draft/revise a spec and implement code in the same turn.

## Process

1. **Load full context:**
   Read `specs/context.md` (if present), `specs/<NN-name>.md`, existing target files, and prior outputs (`nb_summary.py` or `data/` logs) when iterating.

2. **Implement clean, auditable code:**
   - **Simplicity & scope:** Write flat, direct, readable code strictly within spec scope—no speculative abstractions, extra config layers, or unrequested flags. Classes and targeted error handling at I/O or API boundaries are fine when clearer; never use silent `except Exception: pass`.
   - **Auditability & fail-fast checks:** Centralize config, random seeds (when used), and `ROOT`-anchored paths (`DATA`, `MODELS`, `FIGURES`) at the top—never scatter magic numbers or bare relative paths. Add fail-fast checks (`assert` or explicit validation) for the spec's invariants and `## Failure Modes & Edge Cases`. When saving figures, write to `FIGURES / f"{NAME}_<what>.png"` with clear titles/labels (for matplotlib, save before `plt.show()` with `dpi=150, bbox_inches="tight"`).
   - **Repo roles & dependencies (Python default; adapt tooling for other languages per spec):**
     - *Notebooks (`notebooks/py/<NN-name>.py`):* Start from `assets/skeleton.py` and keep experiment code self-contained top-to-bottom (extract to `src/` only when reused across 2+ files or explicitly productionizing).
     - *`src/`:* Put reusable, importable logic in clean modules (e.g., `src/features.py`); keep runnable scripts, pipelines, or apps (e.g., `src/train.py`, `src/app.py`) thin by importing from them.
     - *Dependencies:* Install Python third-party packages already approved in `specs/<NN-name>.md` via `uv add <pkg>` (if network is blocked/sandboxed, hand off `uv add <pkg>` to the user instead of editing `pyproject.toml` manually), and list notebook imports in cell 1 (`# # %pip install -q ...`).
   - **Pragmatic testing (high signal, low volume):**
     - *Notebooks:* Use inline fail-fast `assert`s and `check_notebook.py`—do **not** add unit tests for notebook experiments.
     - *`src/`:* Add only a few focused contract/smoke tests in `tests/test_<name>.py` covering core logic, pinned failure modes, or API contracts (plus one regression test for non-trivial bug fixes)—no TDD ritual or trivial/mock-heavy tests. Use tiny hand-checked fixtures with independently derived expected values (never compute `expected` with the transform under test).
   - **Spec immutability & judgment calls:** Edit `specs/<NN-name>.md` **only** to set `Status: approved` (when explicitly approved by the user) and check off completed `- [x]` items. If implementation hits a real spec, contract, or parameter mismatch, **stop** and ask the user to revise `specs/<NN-name>.md` first. For non-trivial implementation choices not pinned by the spec, leave the spec untouched and list them (with their cost if wrong) at handoff.

3. **Check & audit (never execute entrypoints):**
   - **Fresh verification after final edit:** For Python, run `uv run --no-sync python .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (notebooks), `uv run --no-sync ruff check`, and the **full** `uv run --no-sync pytest` suite (when `tests/` exists), reading complete output (for other languages, run the static/test checks specified in the spec).
   - **3-strikes stop:** Trace root causes before editing; if 2–3 targeted fixes fail, stop and surface the issue to the user rather than guessing.
   - **Final diff audit:** Check off completed `- [x]` items in `specs/<NN-name>.md` and audit the diff against spec contracts/failure modes, DS/DE/MLE traps (leakage, join fan-out/grain drift, silent NaN/row drops, non-idempotent writes, train/serving skew), and YAGNI/simplicity. For multi-file or higher-stakes changes (when a read-only subagent tool is available), you may run one fresh read-only subagent reading *only* `specs/<NN-name>.md` and the diff to flag contract drift or DS/DE/MLE traps.

## Red Flags — STOP

- Skipping fresh checks after a "one-line tweak."
- Editing `specs/<NN-name>.md` (beyond `Status: approved` on explicit approval and `- [x]` checkboxes) instead of stopping on a spec mismatch.
- Writing unit-test suites for notebooks or trivial/mock-heavy tests for `src/`.
- Making non-trivial judgment calls silently without listing them at handoff.

## Exit Gate

Respond in plain text with these three parts in order, then **stop**:
1. **Changes & judgment calls:** Concise summary of files changed, plus any non-trivial judgment calls (and their cost if wrong).
2. **Verification:** Exact commands run after the final edit and their observed results.
3. **Run command:** Exact command for the user (`uv run jupyter lab`, `uv run python ...`, `uv run streamlit run ...`, or `uv run uvicorn ...`, prefixed with `uv add <pkg> && ` if approved packages could not be installed here).
