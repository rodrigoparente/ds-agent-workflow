# Data Science, MLE & DE Agent Guidelines

## Workflow

Core lifecycle: **Brainstorm → Spec ↔ Code → Run**, plus optional add-ons. Skills live in `.agents/skills/<name>/SKILL.md`.

| Request | Skill |
|---|---|
| Understand the project, explore ideas, decide what/how to build | `brainstorm` |
| Define, extend, or revise a plan or contract before coding | `spec` |
| Implement or fix code for an approved spec (clear spec bugs, tiny non-contract tweaks) | `code` |
| Summarize observed outputs or write up findings (`docs/reports/<NN-name>.md`) | `report` |
| Learn about or compare external concepts, methods, tools (`docs/research/<name>.md`) | `research` |
| Build slides, a deck, or a talk (`docs/presentations/<name>.pptx`) | `presentation` |

### Rules

- **Load the skill before acting.** A quick read-only look (`specs/`, the relevant code or error, a light `data/` peek) is fine to pick the right skill, e.g., to tell whether a bug belongs to `code` or `spec`. Skip loading only for simple read-only Q&A, brief chat replies, or spec status updates. Use the `Skill` tool if available (never `Read` or shell on `SKILL.md`); otherwise read `.agents/skills/<name>/SKILL.md`. After loading, open with one line: `Using <skill> — <purpose>.`
- **One stage per turn.** Finish the active skill's deliverable, summarize it in plain text, and stop. The user decides when to move on, so never chain skills (e.g., research → spec, spec → code) on your own.
- **Spec gate.** Do not start new work or change scope, contracts, or parameters until `specs/<NN-name>.md` has `Status: approved`. Scoping answers and casual agreement (e.g., "sounds good") are not approval. Handle approval messages like this:
  1. *"Approved"* only (including settling remaining `[OPEN]` items) → record settled answers, set `Status: approved`, and stop.
  2. *"Approved, implement it"* (including settling remaining `[OPEN]` items) → `code` records the settled answers, sets `Status: approved`, and implements in the same turn.
  3. Redesign, contract edits, or unresolved `[OPEN]` items → `spec` updates the file as `Status: draft` and stops for approval.
- **Direct fixes.** Clear bugs that violate an active `approved` spec, and tiny tweaks that don't change inputs, outputs, evaluation, or key parameters (e.g., plot labels, formatting, typos), go straight to `code`. Real contract, scope, or parameter changes—and substantive bug fixes after `done`—update the spec in place as `Status: draft` (with root-cause evidence for bugs) and wait for approval.
- **Clarify before producing.** If goal, scope, or mode is unstated, ask instead of assuming a default. Use structured questions (recommended option first) for open choices and plain text for confirmations and approvals.
- **Evidence before claims.** Never say checks pass, a bug is fixed, or a metric holds without fresh output from this turn. Avoid "should pass" and "looks good", and never quote numbers from memory.
- **Honest, not flattering.** Skip empty praise. Check suggestions against the code and `data/`, and push back with technical reasons when something conflicts with the spec, the data, or simplicity.

### Project context and closeout

`specs/context.md` is a short snapshot of the *current* state, not a history log. Sections: *Project & Current State* (one line per phase for multi-step work), *Data & Inputs*, *Settled Rules & Decisions*, *Shared Code & Artifacts*.

- Create or update it on closeout, or when the user confirms (e.g., after a multi-phase `brainstorm` or when splitting work across multiple specs), editing in place.
- Close out an initiative once the user confirms it is finished: inspect observed outputs if summarizing outcomes, check off `- [x] End-to-end run (user)` if it was run, set `Status: done` in the spec, and refresh `specs/context.md`. Delete unbuilt `draft` specs that were discarded; mark dropped `approved` experiments `Status: done` and note why in `specs/context.md`.
- For any active initiative, `specs/<NN-name>.md` is the source of truth.

## Layout and Naming

```text
specs/          <NN-name>.md (draft | approved | done) and context.md
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable code and thin runnable scripts/apps (e.g., features, training, ETL, APIs)
tests/          focused contract, smoke, and regression tests (test_<name>.py)
models/         saved weights and artifacts (e.g., .joblib/.pt/.onnx), git-ignored
data/           local datasets, run logs, outputs, git-ignored
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- Sequential two-digit prefixes (e.g., `01-sales-eda`, `02-baseline`) for `specs/`, `notebooks/`, `docs/reports/`, `docs/figures/`. Descriptive names for `src/`, `docs/research/`, `docs/presentations/`.
- Follow this layout by default. If a task doesn't fit, propose the exception in the spec for approval rather than improvising.

## Execution Boundaries

**Run freely (inspect and verify):**
- Lightweight `data/` inspection (e.g., schemas, sizes, counts, distributions, small samples). Never dump large datasets into context.
- Read-only probes: local Python checks, light API/web lookups with no side effects.
- Static checks and helpers: `uv run --no-sync ruff`, `.agents/tools/` (`check_notebook.py`, `nb_summary.py`), skill scripts.
- Focused tests: `uv run --no-sync pytest` on small synthetic fixtures.
- `uv add <pkg>` for packages already approved in the spec (hand off the command if offline or sandboxed).
- Read-only git/shell commands, and `soffice`/`pdftoppm` for slide previews.

**Never run without an explicit request. Hand off the exact command instead:**
- Project entrypoints end to end (e.g., notebooks, batch/ETL/training scripts, APIs, dashboards), whatever the data size.
- Model training or parameter sweeps.
- Bulk or mutating external, database, or cloud calls.
- Unapproved dependency changes (e.g., `uv add`, `uv remove`, `uv lock --upgrade`).
- Destructive git or filesystem commands (e.g., `rm -rf`, `git push --force`, `git reset --hard`).

**Secrets and notebooks:**
- Never read, print, or commit `.env*` (except `.env.example`/`.env.template`) or `~/.ssh`.
- Never read or edit `notebooks/*.ipynb` directly. Edit `notebooks/py/<NN-name>.py` (synced by `check_notebook.py`) and inspect outputs with `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
