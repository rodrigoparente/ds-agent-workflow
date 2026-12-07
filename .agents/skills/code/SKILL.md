---
name: code
description: "Implements, updates, or fixes code in notebooks/, src/, or tests/ against a spec, then verifies it with static checks and tests. Use when building an approved spec, approving and implementing in one turn, or applying bug fixes and tweaks that don't change the spec's contract."
---

# Code

Implement or fix code for `specs/<NN-name>.md` as clean, simple, verifiable code (Python by default, or the language set in the spec), following `AGENTS.md`.

## Process

1. **Check the gate and load context.** Follow the spec/approval rules in `AGENTS.md` (if the user just approved a `draft` and asked to implement it, record settled `[OPEN]` answers and set `Status: approved` first; stop if new work or a contract change lacks an approved spec). Read `specs/context.md` (if present), the spec, target files, and prior outputs (e.g., `nb_summary.py`, `data/` logs).

2. **Implement simply and in scope.** Write flat, direct code that does what the spec says and nothing more—no speculative abstractions, extra config layers, or unrequested flags. Use classes and targeted error handling at I/O or API boundaries when clearer; never swallow errors with `except Exception: pass`.
   - **Setup at the top:** config, seeds (when used), and `ROOT`-anchored paths (`DATA`, `MODELS`, `FIGURES`)—no scattered magic numbers or bare relative paths.
   - **Fail fast:** `assert` or explicit validation for the spec's invariants and `## Failure Modes & Edge Cases`.
   - **Figures:** save to `FIGURES / f"{NAME}_<what>.png"` with clear titles and labels (matplotlib: save before `plt.show()`, `dpi=150, bbox_inches="tight"`).
   - **Notebooks** (`notebooks/py/<NN-name>.py`): start from `assets/skeleton.py` and keep the experiment self-contained top to bottom. Extract to `src/` only when reused across 2+ files or productionizing. List third-party pip packages in cell 1 (`# # %pip install -q ...`).
   - **`src/`:** reusable logic in importable modules (e.g., `src/features.py`); runnable scripts and apps (e.g., `src/train.py`, `src/app.py`) stay thin.
   - **Packages:** `uv add <pkg>` for spec-approved packages only (if blocked, hand off the command; never hand-edit `pyproject.toml`).

3. **Test with high signal, low volume.**
   - **Notebooks:** inline `assert`s plus `check_notebook.py` (no unit tests for notebook experiments).
   - **`src/`:** focused contract or smoke tests in `tests/test_<name>.py` covering core logic, listed failure modes, or API contracts, plus a regression test for non-trivial bug fixes. Use tiny hand-checked fixtures with independently worked-out expected values.

4. **Keep the spec fixed.** Edit `specs/<NN-name>.md` only for approval status/settled `[OPEN]` answers and `- [x]` task checkboxes. If you hit a real contract mismatch, stop and ask to revise the spec. List any non-trivial open judgment calls (and their cost if wrong) at handoff.

5. **Review the diff.** Compare your diff against the spec's contracts, failure modes, and common DS/DE/MLE traps (e.g., leakage, join fan-out, row-grain drift, silent NaN/row drops, non-idempotent writes, train/serving skew). For multi-file or high-stakes changes, optionally run one read-only subagent reading only the spec and the diff.

6. **Verify after the final code edit (never run entrypoints).** For Python:
   - `uv run --no-sync python .agents/tools/check_notebook.py notebooks/py/<NN-name>.py` (when notebooks exist — fix errors, review `WARNING:` lines)
   - `uv run --no-sync ruff check`
   - `uv run --no-sync pytest` (full suite, when `tests/` exists)

   Read the full output. For other languages, run the checks in the spec. Trace root causes before editing; if 2–3 targeted fixes fail, stop and share the issue. Once checks pass, check off completed `- [x]` tasks in `specs/<NN-name>.md`.

## Handoff

Reply with three parts, then stop:
1. **Changes & judgment calls:** changed files, plus any non-trivial judgment calls and their cost if wrong.
2. **Verification:** exact commands run after the final edit and their observed results.
3. **Run command:** exact command for the user (e.g., `uv run jupyter lab`, `uv run python ...`, `uv run streamlit run ...`, `uv run uvicorn ...`), prefixed with `uv add <pkg> && ` if approved packages couldn't be installed here.
