---
name: code
description: "Implements, updates, or fixes code in notebooks/, src/, or tests/ for an approved spec, then verifies it with static checks and tests. Use when asked to build or fix code against specs/<NN-name>.md that has Status: approved, or that the user just approved in chat with no open edits."
---

# Code

Implement an approved spec as clean, simple, verifiable code (Python by default, or the language the spec sets), following `AGENTS.md`.

## Precondition

- `specs/<NN-name>.md` has `Status: approved` for this work, or the user approved a `draft` in chat (settling any `[OPEN]` items) and asked to implement it. In that case, record the settled answers and set `Status: approved` first.
- Clear bugs against an active `approved` spec and tiny non-contract tweaks are also in scope.
- Otherwise stop and ask to draft or update the spec: no approved spec, unresolved `[OPEN]` items, or requested changes to scope, contracts, or parameters. Never revise a spec's contract and write code in the same turn.

## Process

1. **Load context.** Read `specs/context.md` (if present), the spec, the target files, and prior outputs (e.g., `nb_summary.py`, `data/` logs) when iterating.

2. **Implement simply and in scope.** Write flat, direct code that does what the spec says and nothing more: no speculative abstractions, extra config layers, or unrequested flags. Classes and targeted error handling are fine at I/O and API boundaries. Never swallow errors with `except Exception: pass`.
   - **Setup at the top:** config, random seeds (when used), and `ROOT`-anchored paths (`DATA`, `MODELS`, `FIGURES`). No scattered magic numbers or bare relative paths.
   - **Fail fast:** `assert` or explicit validation for the spec's invariants and its `## Failure Modes & Edge Cases`.
   - **Figures:** save to `FIGURES / f"{NAME}_<what>.png"` with clear titles and labels (matplotlib: save before `plt.show()`, `dpi=150, bbox_inches="tight"`).
   - **Notebooks** (`notebooks/py/<NN-name>.py`): start from `assets/skeleton.py` and keep the experiment self-contained top to bottom. Extract to `src/` only when code is reused in 2+ files or being productionized. List third-party pip packages in cell 1 (`# # %pip install -q ...`).
   - **`src/`:** reusable logic in importable modules (e.g., `src/features.py`); runnable scripts and apps (e.g., `src/train.py`, `src/app.py`) stay thin.
   - **Packages:** `uv add <pkg>` for spec-approved packages only. If blocked, hand off the command; never hand-edit `pyproject.toml`.

3. **Test with high signal, low volume.**
   - Notebooks: inline `assert`s plus `check_notebook.py`. No unit tests for notebook experiments.
   - `src/`: a few contract or smoke tests in `tests/test_<name>.py` covering core logic, listed failure modes, or API contracts, plus one regression test for a non-trivial bug fix. Skip trivial or mock-heavy tests. Use tiny hand-checked fixtures with expected values worked out independently, never computed by the code under test.

4. **Keep the spec fixed.** Edit the spec only to set `Status: approved` (with explicit `[OPEN]` answers on approval) and to check off finished `- [x]` tasks. On a real spec, contract, or parameter mismatch, stop and ask the user to revise the spec. For non-trivial choices the spec left open, leave it untouched and list them at handoff with their cost if wrong.

5. **Review the diff.** Compare the diff to the spec's contracts and failure modes, and to common DS/DE/MLE traps (e.g., leakage, join fan-out, row-grain drift, silent NaN or row drops, non-idempotent writes, train/serving skew). For multi-file or higher-stakes changes, optionally run one read-only subagent that sees only the spec and the diff.

6. **Verify after the final code edit. Never run entrypoints.** Python commands:
   - `uv run --no-sync python .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (fix errors, review `WARNING:` lines)
   - `uv run --no-sync ruff check`
   - the full `uv run --no-sync pytest` suite, when `tests/` exists

   Read the full output. For other languages, run the checks the spec lists. Trace root causes before editing; if 2-3 targeted fixes fail, stop and share the issue instead of guessing. Once checks pass, check off completed implementation tasks and `- [x] Static checks & tests (agent)` in `specs/<NN-name>.md`.

## Red Flags

- Skipping fresh checks after a "one-line tweak".
- Editing the spec beyond status, `[OPEN]` answers, and checkboxes instead of stopping on a mismatch.
- Unit-test suites for notebooks, or trivial/mock-heavy tests for `src/`.
- Making non-trivial judgment calls silently.

## Exit Gate

Reply in plain text with three parts, then stop:
1. **Changes and judgment calls:** changed files, plus non-trivial judgment calls and their cost if wrong.
2. **Verification:** exact commands run after the final edit and their observed results.
3. **Run command:** the exact command for the user (e.g., `uv run jupyter lab`, `uv run python ...`, `uv run streamlit run ...`, `uv run uvicorn ...`), prefixed with `uv add <pkg> && ` if approved packages couldn't be installed here.
