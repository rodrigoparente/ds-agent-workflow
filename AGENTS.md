# Data Science, MLE & DE Agent Guidelines

## Workflow

Lifecycle: **Brainstorm → Spec ↔ Code → Run**, plus optional add-ons. Skills live in `.agents/skills/<name>/SKILL.md`.

| Request | Skill |
|---|---|
| Explore a problem, understand the project, compare approaches | `brainstorm` |
| Write or revise a contract before coding (`specs/<NN-name>.md`) | `spec` |
| Implement or fix code against a spec (`notebooks/`, `src/`, `tests/`) | `code` |
| Summarize observed run outputs (`docs/reports/<NN-name>.md`) | `report` |
| Research an external concept, paper, or tool (`docs/research/<name>.md`) | `research` |
| Build a slide deck (`docs/presentations/<name>.pptx`) | `presentation` |

### Core Rules

- **Load the matched skill before acting.** Quick read-only peeks (e.g., `specs/`, code, `data/`) are fine to pick the right skill; skip loading only for simple read-only Q&A or status updates. Use the `Skill` tool if available (never `Read` or shell on `SKILL.md`); otherwise read `.agents/skills/<name>/SKILL.md`. Open with: `Using <skill> — <purpose>.`
- **One stage per turn.** Finish the active skill's deliverable and stop. Never chain skills (e.g., `research` → `spec`, `spec` → `code`) without the user asking.
- **Spec vs. code (one rule):**
  - **New work or contract change** (scope, inputs, outputs, evaluation, or key parameters) → draft or update `specs/<NN-name>.md` as `Status: draft` and wait for explicit approval.
  - **Contract unchanged** (bug fix against the spec, or tiny tweaks e.g., formatting, plot labels, typos — whether `approved` or `done`) → go straight to `code`. If debugging reveals the contract itself is wrong, stop and update the spec first.
- **Approvals:** Scoping answers and casual agreement (e.g., *"sounds good"*) are not approval.
  - *"Approved"* (with any settled `[OPEN]` answers) → record answers, set `Status: approved`, and stop.
  - *"Approved, implement it"* (no unresolved `[OPEN]` items left) → `code` records answers, sets `Status: approved`, and implements.
  - Edits to the contract or unresolved `[OPEN]` items → `spec` updates as `Status: draft` and stops.
- **Context & closeout:** `specs/context.md` is a short current-state snapshot (goal and phase roadmap, key data, settled decisions, shared artifacts) — not a history log. Update it in place on closeout, or when the user confirms (e.g., after a multi-phase `brainstorm` or when splitting work across specs). Close out an initiative once the user confirms it is finished: set `Status: done` in `specs/<NN-name>.md` and refresh `specs/context.md`.
- **Clarify before producing.** Ask when goal, scope, or mode is unstated: open questions during early discovery, concise options (recommended first) for concrete choices, and plain text for approvals.
- **Evidence & honesty.** Never claim checks pass, a bug is fixed, or a metric holds without fresh output from this turn. Skip flattery; push back with technical reasons when a suggestion conflicts with the spec, the data, or simplicity.

## Layout & Naming

```text
specs/          <NN-name>.md (draft | approved | done) and context.md
notebooks/      experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable modules and thin runnable scripts/apps (e.g., features, training, ETL, APIs)
tests/          focused contract, smoke, and regression tests (test_<name>.py)
models/         saved weights and artifacts (e.g., .joblib/.pt/.onnx), git-ignored
data/           local datasets, run logs, outputs, git-ignored
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- Use sequential two-digit prefixes (e.g., `01-sales-eda`, `02-baseline`) for `specs/`, `notebooks/`, `docs/reports/`, and `docs/figures/`; descriptive names for `src/`, `docs/research/`, and `docs/presentations/`.
- Propose any layout exception in `specs/<NN-name>.md` for approval rather than improvising.

## Execution Boundaries

**Run freely:**
- Lightweight `data/` inspection (e.g., schemas, sizes, counts, distributions, small samples — never dump large datasets).
- Read-only probes (local Python checks, light web/API lookups, read-only git/shell commands).
- Static checks and helpers: `uv run --no-sync ruff`, `.agents/tools/` (`check_notebook.py`, `nb_summary.py`), skill scripts, and `soffice`/`pdftoppm` for slide previews.
- Focused tests: `uv run --no-sync pytest` on small synthetic fixtures.
- `uv add <pkg>` for packages already approved in the spec (hand off the command if blocked).

**Never run without an explicit request — hand off the exact command instead:**
- Project entrypoints end to end (e.g., notebooks, batch/ETL/training scripts, APIs, dashboards), whatever the data size.
- Model training or parameter sweeps.
- Bulk or mutating external, database, or cloud calls.
- Unapproved dependency changes (e.g., `uv add`, `uv remove`, `uv lock --upgrade`).
- Destructive git or filesystem commands (e.g., `rm -rf`, `git push --force`, `git reset --hard`).

**Secrets & notebooks:**
- Never read, print, or commit `.env*` (except `.env.example`/`.env.template`) or `~/.ssh`.
- Never read or edit `notebooks/*.ipynb` directly. Edit `notebooks/py/<NN-name>.py` (synced by `check_notebook.py`) and inspect outputs via `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
