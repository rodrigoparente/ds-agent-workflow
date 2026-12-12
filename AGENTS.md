# Data Science & MLE Agent Guidelines

## Workflow

Lifecycle: **Brainstorm → Spec ↔ Code → Run**, plus optional add-ons. Skills live in `.agents/skills/<name>/SKILL.md`.

| Request | Skill |
|---|---|
| Explore a problem, compare approaches, or map multi-spec work | `brainstorm` |
| Draft a new spec, or a rewrite the user asks for (`specs/<NN-name>.md`) | `spec` |
| Implement or fix code against an approved spec (`notebooks/`, `src/`, `tests/`) | `code` |
| Summarize observed run outputs (`docs/reports/<NN-name>.md`) | `report` |
| Research an external concept, paper, or tool (`docs/research/<NN-name>.md`) | `research` |
| Build a slide deck (`docs/presentations/<name>.pptx`) | `presentation` |

**ML playbook:** `crisp-ml` (`.agents/skills/crisp-ml/SKILL.md`) — optional CRISP-ML(Q) companion consulted *inside* `brainstorm`, `spec`, `code`, or `report` for ML work (load only the 1–2 relevant phase references).

### Core Rules

- **Load the matched workflow skill before acting.** Quick read-only peeks (e.g., `specs/`, code, `data/`) are fine to pick the right skill. Skip loading only for Q&A, status updates, spec approvals and closeouts (handled below), and one-line fixes (e.g., typos, labels); non-trivial bug fixes use `code`. If your environment has a `Skill` tool, invoke it instead of reading `SKILL.md`; otherwise read `.agents/skills/<name>/SKILL.md`. For ML work, also consult `crisp-ml` (only the 1–2 relevant phase references). Open with: `Using <skill> — <purpose>.` (or `Using <skill> (+ crisp-ml: <phases>) — <purpose>.`).
- **One stage per turn.** Finish the active workflow skill's deliverable and stop. Never chain workflow skills (e.g., `research` → `spec`, `spec` → `code`) without the user asking. `crisp-ml` only informs decisions, traps, and checks within the active stage—it never runs standalone, replaces a workflow skill, adds its own handoff, or overrides an approved spec.
- **The spec is the agreement.** `specs/<NN-name>.md` records what the user agreed to; only the user changes it.
  - **New work** → new spec as `Status: draft`; wait for explicit approval. On *"approved"*, write in any answers given with it, drop the `*(proposed)*` tags, set `Status: approved`, and stop (*"approved, implement it"* → also implement). Scoping answers and casual agreement (e.g., *"sounds good"*) are not approval, and a spec with unanswered `[OPEN]` items can't be approved.
  - **Small changes to an approved or done spec** (full rewrites use `spec`) — requested by the user, or because the code can't follow it (e.g., missing column, parameter doesn't work, better approach found) → propose the exact edit in chat (`Section: old → new`, one line of why) and stop. Apply it only after the user says yes: in place, no status reset, no skill switch. Never implement around the spec, and never edit it to match code already written.
  - **Fixes that keep the spec true** (bugs, typos, plot labels, formatting) → just do them.
- **Project overview.** `specs/context.md` is a one-to-two-page overview of the whole project (goal, data, architecture, key decisions, finished work, and planned roadmap) built from `.agents/skills/spec/assets/context-template.md`. Rewrite it in place, never append history, and create or edit it only when the user confirms.
- **Closeout.** When the user confirms a spec is finished: set `Status: done` in the spec and, if `specs/context.md` exists, update it (add the spec as a one-sentence row in `Work So Far`, remove it from `Roadmap`, and refresh other sections if findings changed them).
- **Clarify before producing.** Ask when goal, scope, or mode is unstated: open questions in plain text during early discovery, concrete choices via your interactive question tool when available (e.g., `ask_question` / `AskUserQuestion`, recommended option first; otherwise concise plain-text options), and plain text for approvals.
- **Evidence & honesty.** Never claim checks pass, a bug is fixed, or a metric holds without fresh output from this turn. Skip flattery; push back with technical reasons when a suggestion conflicts with the spec, the data, or simplicity.

## Layout & Naming

```text
specs/          <NN-name>.md (draft | approved | done) and context.md
notebooks/      experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable modules and thin runnable scripts/apps (e.g., features, training, scoring, APIs)
tests/          focused contract, smoke, and regression tests (test_<name>.py)
models/         saved weights and artifacts (e.g., .joblib/.pt/.onnx), git-ignored
data/           local datasets, run logs, outputs, git-ignored
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- `specs/` and `docs/research/` each use sequential two-digit prefixes (e.g., `01-sales-eda`, `02-baseline`). `notebooks/`, `docs/reports/`, and `docs/figures/<NN-name>_<what>.png` reuse the spec's `<NN-name>`. Use descriptive names for `src/` and `docs/presentations/`.
- Propose any layout exception in `specs/<NN-name>.md` for approval rather than improvising.

## Execution Boundaries

**Run freely:**
- Lightweight `data/` inspection (e.g., schemas, sizes, counts, distributions, small samples — never dump large datasets).
- Read-only probes (local Python checks, light web/API lookups, read-only git/shell commands).
- Static checks and helpers: `uv run --no-sync ruff`, `.agents/tools/` (`check_notebook.py`, `nb_summary.py`), skill scripts, and `soffice`/`pdftoppm` for slide previews.
- Focused tests: `uv run --no-sync pytest` on small synthetic fixtures.
- `uv add <pkg>` for packages already approved in the spec (hand off the command if blocked; never hand-edit `pyproject.toml`).

**Never run without an explicit request — hand off the exact command instead:**
- Project entrypoints end to end (e.g., notebooks, batch/training/scoring scripts, APIs, dashboards), whatever the data size.
- Model training or parameter sweeps.
- Bulk or mutating external, database, or cloud calls.
- Unapproved dependency changes (e.g., `uv add`, `uv remove`, `uv lock --upgrade`).
- Destructive git or filesystem commands (e.g., `rm -rf`, `git push --force`, `git reset --hard`).

**Secrets & notebooks:**
- Never read, print, or commit `.env*` (except `.env.example`/`.env.template`) or `~/.ssh`.
- Never read or edit `notebooks/*.ipynb` directly. Edit `notebooks/py/<NN-name>.py` (synced by `check_notebook.py`) and inspect outputs via `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
