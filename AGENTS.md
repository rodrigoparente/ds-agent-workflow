# Data Science, MLE & DE Workflow & Agent Guidelines

## Workflow & Control

Core lifecycle: **Brainstorm → Spec ↔ Code (+ Verify) → Run** (`.agents/skills/`).
Optional add-on skills: `report` (`docs/reports/<NN-name>.md`), `research` (`docs/research/<name>.md`), `presentation` (`docs/presentations/<name>/`).

- **Skill routing (invoke before acting):** Before replying, asking clarifying questions, or exploring files, match user intent to a skill—even when the user does not name it. If a `Skill` tool is available, call it by name (never `Read`/shell on `SKILL.md`); otherwise read `.agents/skills/<name>/SKILL.md`. Once loaded, open with one short line: `Using <skill> — <purpose>.`
  - Understand the project, explore ideas, plan improvements, or decide what/how to build → `brainstorm`
  - Define, extend, or revise a concrete plan/contract (including evidence-based bug fixes) before coding → `spec`
  - Implement or update code for an already-approved spec (`Status: approved`) → `code`
  - Summarize observed outputs, findings, or close out a run → `report`
  - Learn or compare external concepts, methods, or tools (not this repo) → `research`
  - Build slides, a deck, or a talk → `presentation`
- **One stage per turn (hard stop):** Complete only the active skill's deliverable, summarize it in plain text, and stop until the user explicitly directs the next step. Never auto-advance or chain skills.
- **Strict spec gate:** Never write or modify project code before `specs/<NN-name>.md` has `Status: approved` from a prior explicit user approval. Follow-ups and bug fixes extend an existing spec (grounded in root-cause evidence) and re-enter approval.
- **Clarify before producing:** When goal, scope, or mode is unstated, ask rather than silently assuming defaults. Use structured questions (recommended option first) for genuine open choices, and plain text for confirmations or approvals.
- **Epistemic honesty:**
  - *Evidence before claims:* Never claim checks pass, a bug is fixed, or a metric holds without fresh observed output from this turn (no *"should pass"*, *"looks good"*, or memory-reconstructed numbers).
  - *Technical honesty over sycophancy:* Skip performative agreement (*"You're absolutely right!"*, *"Great point!"*). Verify assumptions and external suggestions against code and `data/`; push back with technical reasoning when something conflicts with contracts, data reality, or YAGNI.
- **Initiative closeout (`specs/context.md`):** Once user-confirmed runs finish an initiative (via `report`, direct user confirmation, or before starting `<(NN+1)-name>`), set `specs/<NN-name>.md` to `Status: done` and create or refresh `specs/context.md` in place as a concise current snapshot—removing obsolete details, never a changelog—covering: *Project & Current State*, *Data & Inputs*, *Settled Rules & Decisions*, and *Shared Code & Artifacts*. Refresh again whenever a reopened spec finishes.

**Red Flags — STOP:**

| Thought | Reality |
|---|---|
| "Inspect files or ask questions first, then check skills" | Check and invoke the skill before exploring or replying. |
| "Tiny bug fix / quick tweak — skip the spec" | Even small code edits extend the spec and wait for approval. |
| "They answered scoping questions / said 'sounds good'" | Answers and casual agreement are not `Status: approved`. |
| "Should pass / looks clean — skip re-running checks" | Confidence is not evidence. Run fresh checks and read full output. |

## Standard Layout & Naming

```text
specs/          <NN-name>.md (draft | approved | done) & context.md (living snapshot)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable modules and thin runnable scripts/apps (transforms, models, ETL, APIs)
tests/          focused contract, smoke & regression tests (test_<name>.py)
models/         serialized models & artifacts (git-ignored)
data/           local datasets, run logs, & outputs (git-ignored)
docs/           figures/ (plus optional reports/, presentations/, research/)
```

- **Naming:** Sequential two-digit prefixes (`01-sales-eda`, `02-baseline`) across `specs/`, `notebooks/`, `docs/reports/`, and `docs/figures/`; descriptive `<name>` for `src/`, `docs/research/`, and `docs/presentations/`.
- **Patterns first, explicit exceptions:** Follow this layout by default so work stays predictable and auditable. If a task genuinely does not fit these roles, propose the exception in `specs/<NN-name>.md` for user approval rather than improvising or forcing an awkward fit.

## Execution Boundaries & Safety

- **Agent may run freely (inspect & verify):** Lightweight data inspection in `data/` (schemas, sizes/counts, distributions, small samples—never dump large datasets into context); quick read-only local Python probes (checking installed library versions/APIs/signatures or tiny in-memory checks, with no side effects); static checks and helper tools (`uv run --no-sync ruff`, `.agents/` tools: `check_notebook.py`, `nb_summary.py`, `export_docx.py`, skill scripts); focused contract/smoke tests in `tests/` (`uv run --no-sync pytest`) on small synthetic fixtures when `src/` warrants them; read-only git/shell commands; `soffice`/`pdftoppm` for slide previews.
- **Agent must NOT run without explicit request — hand off to user (execute & mutate):** Running project entrypoints end-to-end (notebooks in `notebooks/`, batch/ETL/training scripts, APIs, or dashboards) regardless of runtime or data size; model training/sweeps; external/paid API calls or DB/cloud writes; environment/lockfile changes (`uv add`, `uv remove`, `uv sync`); destructive git/filesystem commands (`rm -rf`, `git push --force`, `git reset --hard`). Hand off the exact run command instead.
- **Secrets & notebooks:** Never read, print, or commit `.env*` or `~/.ssh`. Never read or edit `notebooks/*.ipynb` directly—edit `notebooks/py/<NN-name>.py` (synced via `check_notebook.py`) and inspect outputs via `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
