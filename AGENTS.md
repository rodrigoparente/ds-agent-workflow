# Data Science, MLE & DE Workflow & Agent Guidelines

## Workflow & Control

Core lifecycle: **Brainstorm → Spec ↔ Code → Run** (`.agents/skills/`).
Optional add-on skills: `report` (`docs/reports/<NN-name>.md`), `research` (`docs/research/<name>.md`), `presentation` (`docs/presentations/<name>.pptx`).

- **Skill routing (load before acting):** Quick read-only inspection (`specs/`, relevant code/error, or lightweight `data/` peek) is fine when needed to pick the right skill—for example, checking whether a bug belongs to `code` or `spec`. Load the matched skill before asking discovery questions, editing files, or producing deliverables. Skip skill loading only for simple read-only Q&A, brief chat replies, or explicit spec status updates. If a `Skill` tool is available, call it by name (never `Read` or shell on `SKILL.md`); otherwise read `.agents/skills/<name>/SKILL.md`. Once loaded, start with one short line: `Using <skill> — <purpose>.`
  - Understand the project, explore ideas, plan improvements, or decide what/how to build → `brainstorm`
  - Define, extend, or revise a concrete plan or contract before coding → `spec`
  - Implement or update code for an approved spec (or clear spec bugs / tiny non-contract tweaks) → `code`
  - Summarize observed outputs or write up findings → `report`
  - Learn about or compare external concepts, methods, or tools (outside this repo) → `research`
  - Build slides, a deck, or a talk → `presentation`
- **One stage per turn (hard stop):** Finish only the active skill's deliverable, summarize it in plain text, and stop. Never auto-advance or chain skills until the user asks for the next step.
- **Strict spec gate:** Never start new work or change scope, contracts, or parameters before `specs/<NN-name>.md` has explicit user approval (`Status: approved`).
  - **Approval handling:** (1) Approval only (*"Approved"*) → update `Status: draft` → `Status: approved` and stop; (2) Approval + implement (including settling remaining `[OPEN]` item(s) and asking to build it) → `code` records any settled `[OPEN]` answer, sets `Status: approved`, and implements in one turn; (3) Requested redesign, contract edits, or unresolved `[OPEN]` items → `spec` updates `specs/<NN-name>.md` as `Status: draft` and stops for approval.
  - **Direct fixes in `code`:** Clear bugs violating an approved spec and tiny user-requested tweaks that do not change inputs, outputs, evaluation, or key parameters (e.g., plot labels, formatting, typos) can go straight to `code`. Real contract, scope, or parameter changes (including after `done`) update the spec in place (`Status: draft`, backed by root-cause evidence for bugs) and wait for approval.
- **Clarify before producing:** If the goal, scope, or mode is unstated, ask instead of silently assuming defaults. Use structured questions (recommended option first) for open choices, and plain text for confirmations or approvals.
- **Honesty & evidence:**
  - *Evidence before claims:* Never claim checks pass, a bug is fixed, or a metric holds without fresh output from this turn. Avoid unsupported claims (e.g., *"should pass"*, *"looks good"*) or numbers from memory.
  - *Technical honesty over flattery:* Skip empty praise (e.g., *"You're absolutely right!"*, *"Great point!"*). Check assumptions and suggestions against the code and `data/`, and push back with technical reasons when something conflicts with the spec, the data, or simplicity.
- **Project context & closeout (`specs/context.md`):** Keep `specs/context.md` as a short snapshot of the *current* state, not a history log. Include four short sections: *Project & Current State* (add a 1-line-per-phase roadmap for multi-step work), *Data & Inputs*, *Settled Rules & Decisions*, and *Shared Code & Artifacts*.
  - Create or update it when the user asks after a project-level `brainstorm`.
  - Close out an initiative once the user confirms it is finished (in chat, via `report`, or before starting the next spec): inspect observed outputs if summarizing outcomes, check off `- [x] End-to-end run (user)` (when run), set `Status: done` in `specs/<NN-name>.md`, and refresh `specs/context.md` in place. Delete discarded unbuilt `draft` specs; mark dropped `approved` experiments `Status: done` and note why in `specs/context.md`.
  - For any active initiative, `specs/<NN-name>.md` is always the source of truth.

**Red Flags — STOP:**

- *"Ask discovery questions or edit files first, then check skills"* → Match and load the skill before asking questions or editing.
- *"Scope or parameter change — skip the spec"* → New work and real contract/parameter changes must update the spec and wait for approval.
- *"They answered scoping questions / said 'sounds good'"* → Scoping answers and casual agreement are not `Status: approved`.
- *"Should pass / looks clean — skip re-running checks"* → Confidence is not evidence. Re-run checks and read the full output.

## Standard Layout & Naming

```text
specs/          <NN-name>.md (draft | approved | done) & context.md (living snapshot)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable code & thin runnable scripts/apps (e.g., features, training, ETL, APIs)
tests/          focused contract, smoke & regression tests (test_<name>.py)
models/         saved model weights & artifacts, e.g., .joblib/.pt/.onnx (git-ignored)
data/           local datasets, run logs, & outputs (git-ignored)
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- **Naming:** Use sequential two-digit prefixes (e.g., `01-sales-eda`, `02-baseline`) for `specs/`, `notebooks/`, `docs/reports/`, and `docs/figures/`. Use a descriptive `<name>` for `src/`, `docs/research/`, and `docs/presentations/`.
- **Default layout & exceptions:** Follow this layout by default so work stays predictable and easy to review. If a task genuinely does not fit, propose the exception in `specs/<NN-name>.md` for user approval instead of improvising.

## Execution Boundaries & Safety

- **Agent may run freely (inspect & verify):**
  - Lightweight `data/` inspection (e.g., schemas, sizes, counts, distributions, small samples; never dump large datasets into context).
  - Quick read-only probes: local Python checks or light API/web lookups with no side effects.
  - Static checks and helper tools: `uv run --no-sync ruff`, `.agents/` tools (`check_notebook.py`, `nb_summary.py`), and skill scripts.
  - Focused tests in `tests/`: `uv run --no-sync pytest` on small synthetic fixtures when `src/` needs them.
  - Spec-approved Python packages: `uv add <pkg>` for packages already approved in `specs/<NN-name>.md` (hand off the command if offline or sandboxed).
  - Read-only git/shell commands, plus `soffice`/`pdftoppm` for slide previews.
- **Agent must NOT run without explicit request — hand off the exact command instead:**
  - Project entrypoints end-to-end (e.g., `notebooks/`, batch/ETL/training scripts, APIs, dashboards), regardless of runtime or data size.
  - Model training or parameter sweeps.
  - Bulk or mutating external, database, or cloud calls.
  - Unapproved dependency changes (e.g., `uv add`, `uv remove`, `uv lock --upgrade`).
  - Destructive git or filesystem commands (e.g., `rm -rf`, `git push --force`, `git reset --hard`).
- **Secrets & notebooks:** Never read, print, or commit `.env*` (except `.env.example`/`.env.template`) or `~/.ssh`. Never read or edit `notebooks/*.ipynb` directly. Edit `notebooks/py/<NN-name>.py` (synced via `check_notebook.py`) and inspect outputs with `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
