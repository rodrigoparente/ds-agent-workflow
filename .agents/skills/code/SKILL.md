---
name: code
description: "Use when asked to implement, update, or fix code in notebooks/, src/, or tests/ for a spec with explicit user approval (Status: approved, or just approved in chat with no open edits)."
---

# Code

Implements an approved spec (`specs/<NN-name>.md`) as clean, simple, verifiable code (Python by default, or the language set in the spec) following `AGENTS.md`.

## Precondition

- Confirm `specs/<NN-name>.md` has `Status: approved` covering this work — or the user explicitly approved a `Status: draft` spec (including settling any remaining `[OPEN]` item(s)) and asked to implement it (record settled `[OPEN]` answers and set `Status: approved` first). Clear bugs violating an approved spec and tiny user-requested non-contract tweaks are also in scope.
- Stop and ask to draft or update the spec first if no approved spec exists, unresolved `[OPEN]` items remain, or real scope, contract, or parameter changes were requested. Never revise a spec's scope, contracts, or parameters and write code in the same turn.

## Process

1. **Load full context:**
   Read `specs/context.md` (if present), `specs/<NN-name>.md`, existing target files, and prior outputs (e.g., `nb_summary.py` or `data/` logs) when iterating.

2. **Implement clean, readable code:**
   - **Keep it simple and in scope:** Write flat, direct code strictly within spec scope—no speculative abstractions, extra config layers, or unrequested flags. Use classes or targeted error handling at I/O and API boundaries when clearer, and never swallow errors with `except Exception: pass`.
   - **Clear setup & fail-fast checks:** Put config, random seeds (when used), and `ROOT`-anchored paths (`DATA`, `MODELS`, `FIGURES`) at the top—no scattered magic numbers or bare relative paths. Add `assert` or explicit validation checks for the spec's invariants and `## Failure Modes & Edge Cases`. Save figures to `FIGURES / f"{NAME}_<what>.png"` with clear titles and labels (for matplotlib, save before `plt.show()` with `dpi=150, bbox_inches="tight"`).
   - **Repo roles & packages** (Python default; adapt tooling if the spec uses another language):
     - *Notebooks (`notebooks/py/<NN-name>.py`):* Start from `assets/skeleton.py` and keep experiment code self-contained top-to-bottom. Extract to `src/` only when reused across 2+ files or explicitly productionizing.
     - *`src/`:* Put reusable, importable logic in clean modules (e.g., `src/features.py`), and keep runnable scripts, pipelines, or apps (e.g., `src/train.py`, `src/app.py`) thin by importing from them.
     - *Packages:* Install spec-approved Python packages with `uv add <pkg>` (if blocked, hand off the command—never edit `pyproject.toml` by hand). List notebook imports in cell 1 (`# # %pip install -q ...`).
   - **Focused testing (high signal, low volume):**
     - *Notebooks:* Use inline fail-fast `assert`s and `check_notebook.py`. Do **not** add unit tests for notebook experiments.
     - *`src/`:* Write a few focused contract or smoke tests in `tests/test_<name>.py` covering core logic, listed failure modes, or API contracts (plus one regression test for non-trivial bug fixes). Skip trivial or mock-heavy tests. Use tiny hand-checked fixtures with independently worked-out expected values—never compute `expected` using the code under test.
   - **Keep the spec fixed & flag judgment calls:** Edit `specs/<NN-name>.md` **only** to set `Status: approved` (plus recording explicit user-settled `[OPEN]` answers on approval) and check off completed `- [x]` tasks. If you hit a real spec, contract, or parameter mismatch, **stop** and ask the user to revise `specs/<NN-name>.md` first. For non-trivial implementation choices the spec left open, leave the spec untouched and list them (with their cost if wrong) at handoff.

3. **Check & review (never run entrypoints):**
   - **Fresh checks after the final edit:** For Python, run:
     - `uv run --no-sync python .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (notebooks — fix errors and review any `WARNING:` lines),
     - `uv run --no-sync ruff check`, and
     - the **full** `uv run --no-sync pytest` suite (when `tests/` exists).
     Read the full output. For other languages, run the static and test checks listed in the spec.
   - **3-strikes stop:** Trace root causes before editing. If 2–3 targeted fixes fail, stop and share the issue with the user instead of guessing.
   - **Final diff review:** Check off completed `- [x]` items in `specs/<NN-name>.md`. Review your diff against the spec's contracts and failure modes, common DS/DE/MLE traps (e.g., leakage, join fan-out, row-grain drift, silent NaN/row drops, non-idempotent writes, train/serving skew), and simplicity. For multi-file or higher-stakes changes, if a read-only subagent tool is available, you can run one fresh read-only subagent reading *only* `specs/<NN-name>.md` and the diff to flag mismatches or traps.

## Red Flags — STOP

- Skipping fresh checks after a "one-line tweak".
- Editing `specs/<NN-name>.md` (beyond `Status: approved`, explicit `[OPEN]` answers on approval, and `- [x]` checkboxes) instead of stopping on a spec mismatch.
- Writing unit-test suites for notebooks, or trivial/mock-heavy tests for `src/`.
- Making non-trivial judgment calls silently instead of listing them at handoff.

## Exit Gate

Reply in plain text with these three parts in order, then **stop**:
1. **Changes & judgment calls:** Short summary of changed files, plus any non-trivial judgment calls (and their cost if wrong).
2. **Verification:** Exact commands run after the final edit and their observed results.
3. **Run command:** Exact command for the user (e.g., `uv run jupyter lab`, `uv run python ...`, `uv run streamlit run ...`, or `uv run uvicorn ...`; prefix with `uv add <pkg> && ` if approved packages could not be installed here).
