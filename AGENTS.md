# Data Science, MLE & DE Workflow & Agent Guidelines

## Workflow & Control

Core lifecycle: **Brainstorm → Spec ↔ Code → Run** (`.agents/skills/`).
Optional add-on skills: `report` (`docs/reports/<NN-name>.md`), `research` (`docs/research/<name>.md`), `presentation` (`docs/presentations/<name>.pptx`).

- **Skill routing (invoke before acting):** Before replying, asking clarifying questions, or exploring files, match user intent to a skill—even when the user does not name it (skip forcing a skill for direct read-only Q&A or lightweight chat closeout). If a `Skill` tool is available, call it by name (never `Read`/shell on `SKILL.md`); otherwise read `.agents/skills/<name>/SKILL.md`. Once loaded, open with one short line: `Using <skill> — <purpose>.`
  - Understand the project, explore ideas, plan improvements, or decide what/how to build → `brainstorm`
  - Define, extend, or revise a concrete plan/contract (including evidence-based bug fixes) before coding → `spec`
  - Implement or update code for an already-approved spec (`Status: approved`) → `code`
  - Summarize observed outputs, findings, or close out a run → `report`
  - Learn or compare external concepts, methods, or tools (not this repo) → `research`
  - Build slides, a deck, or a talk → `presentation`
- **One stage per turn (hard stop):** Complete only the active skill's deliverable, summarize it in plain text, and stop until the user explicitly directs the next step. Never auto-advance or chain skills.
- **Strict spec gate:** Never write or modify project code before `specs/<NN-name>.md` has `Status: approved` from a prior explicit user approval (when the user explicitly approves a `Status: draft` spec in chat, the agent updates it to `Status: approved`). Clear implementation defects violating an already-`approved` spec may be fixed directly in `code`; follow-ups, contract/parameter changes, and post-`done` fixes update the spec in place (grounded in root-cause evidence) and re-enter approval.
- **Clarify before producing:** When goal, scope, or mode is unstated, ask rather than silently assuming defaults. Use structured questions (recommended option first) for genuine open choices, and plain text for confirmations or approvals.
- **Epistemic honesty:**
  - *Evidence before claims:* Never claim checks pass, a bug is fixed, or a metric holds without fresh observed output from this turn (no *"should pass"*, *"looks good"*, or memory-reconstructed numbers).
  - *Technical honesty over sycophancy:* Skip performative agreement (*"You're absolutely right!"*, *"Great point!"*). Verify assumptions and external suggestions against code and `data/`; push back with technical reasoning when something conflicts with contracts, data reality, or YAGNI.
- **Project context & closeout (`specs/context.md`):** Keep `specs/context.md` as a short living snapshot of the *current* state—not a history log—covering: *Project & Current State* (including a brief 1-line-per-phase roadmap when planning multi-step work), *Data & Inputs*, *Settled Rules & Decisions*, and *Shared Code & Artifacts*. Seed or update it in place on user request after a project-level `brainstorm`, and refresh it (marking `specs/<NN-name>.md` as `Status: done`) when the user confirms an initiative is done (via `report`, in chat, or before starting the next spec). For any active initiative, `specs/<NN-name>.md` is always the source of truth.

**Red Flags — STOP:**

- *"Inspect files or ask questions first, then check skills"* → Check and invoke the skill before exploring or replying.
- *"Quick scope tweak / unapproved change — skip the spec"* → Contract, parameter, or post-`done` changes update the spec and wait for approval.
- *"They answered scoping questions / said 'sounds good'"* → Answers and casual agreement are not `Status: approved`.
- *"Should pass / looks clean — skip re-running checks"* → Confidence is not evidence. Run fresh checks and read full output.

## Standard Layout & Naming

```text
specs/          <NN-name>.md (draft | approved | done) & context.md (living snapshot)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable code & thin runnable scripts/apps (features, training, ETL, APIs)
tests/          focused contract, smoke & regression tests (test_<name>.py)
models/         saved model weights & artifacts, e.g. .joblib/.pt/.onnx (git-ignored)
data/           local datasets, run logs, & outputs (git-ignored)
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- **Naming:** Sequential two-digit prefixes (`01-sales-eda`, `02-baseline`) across `specs/`, `notebooks/`, `docs/reports/`, and `docs/figures/`; descriptive `<name>` for `src/`, `docs/research/`, and `docs/presentations/`.
- **Patterns first, explicit exceptions:** Follow this layout by default so work stays predictable and auditable. If a task genuinely does not fit these roles, propose the exception in `specs/<NN-name>.md` for user approval rather than improvising or forcing an awkward fit.

## Execution Boundaries & Safety

- **Agent may run freely (inspect & verify):** Lightweight data inspection in `data/` (schemas, sizes/counts, distributions, small samples—never dump large datasets into context); quick read-only probes (local Python checks or lightweight API/web lookups, with no side effects); static checks and helper tools (`uv run --no-sync ruff`, `.agents/` tools: `check_notebook.py`, `nb_summary.py`, skill scripts); focused contract/smoke tests in `tests/` (`uv run --no-sync pytest`) on small synthetic fixtures when `src/` warrants them; installing Python packages already approved in `specs/<NN-name>.md` via `uv add <pkg>` (hand off if offline/sandboxed); read-only git/shell commands; `soffice`/`pdftoppm` for slide previews.
- **Agent must NOT run without explicit request — hand off to user (execute & mutate):** Running project entrypoints end-to-end (notebooks in `notebooks/`, batch/ETL/training scripts, APIs, or dashboards) regardless of runtime or data size; model training/sweeps; bulk or mutating external/DB/cloud calls; unapproved dependency changes (unapproved `uv add`, `uv remove`, `uv lock --upgrade`); destructive git/filesystem commands (`rm -rf`, `git push --force`, `git reset --hard`). Hand off the exact run command instead.
- **Secrets & notebooks:** Never read, print, or commit `.env*` (except `.env.example`/`.env.template`) or `~/.ssh`. Never read or edit `notebooks/*.ipynb` directly—edit `notebooks/py/<NN-name>.py` (synced via `check_notebook.py`) and inspect outputs via `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
