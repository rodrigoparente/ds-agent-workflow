---
name: report
description: "Use when asked to summarize observed run outputs, analyze executed results, or write up findings (and optionally close out the initiative once confirmed)."
---

# Report

Turns observed notebook, pipeline, or module outputs into a short, verified, decision-first report in `docs/reports/<NN-name>.md`, and closes out the initiative once the user confirms it is complete.

## Precondition

- Observed run outputs exist for `<NN-name>`. Never report unrun code, estimated numbers, or metrics from memory.

## Process

1. **Verify observed inputs & outputs:**
   Read `specs/<NN-name>.md`, list saved charts in `docs/figures/<NN-name>_*.png` (and any artifacts in `models/`), and inspect the actual outputs:
   - *Notebooks (`notebooks/<NN-name>.ipynb`):* Run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`:
     - Complete outputs: continue.
     - Missing, partial, or failed outputs **while charts or models for `<NN-name>` already exist**: the `.ipynb` on disk is likely unsaved. Ask the user to save (`Ctrl+S`) in JupyterLab instead of assuming missing packages or an unrun notebook.
     - No outputs and no artifacts: stop and ask the user to run the notebook in JupyterLab first.
   - *Modules, scripts, or apps (`src/`):* Run `uv run --no-sync pytest` (if `tests/` exists) and review user-shared outputs, logs/metrics in `data/`, or saved charts in `docs/figures/`.

2. **Draft or update `docs/reports/<NN-name>.md`:**
   Fill in `assets/report-template.md` concisely (aim for under ~2 pages):
   - **Decision-first TL;DR:** Lead with the main answer or outcome, headline evidence (e.g., key finding, metric vs. baseline, or deliverable status), and concrete next step.
   - **Honest analysis:** Compare against the spec's success criteria or baseline, and state plainly when a target was **not** met (never spin a miss as a win). Give raw counts alongside relative figures. Give failure modes and caveats equal weight to wins, and separate observed patterns from causal claims.
   - **Visuals & tables:** Keep tables compact and embed saved charts as `../figures/<NN-name>_<what>.png` when figures exist.

3. **Check every claim:**
   - Tie every number, percentage lift, and comparison to a specific observed source read in this turn (e.g., a notebook cell from `nb_summary.py`, a log/artifact in `data/`, or a chart in `docs/figures/`). Remove unsupported or speculative claims.
   - Confirm all implementation tasks in `specs/<NN-name>.md` are addressed (leave `- [ ] End-to-end run (user)` unchecked until closeout).

4. **Optional Word (`.docx`) export:**
   If requested (requires `uv sync --extra docs`), run `uv run --no-sync python .agents/skills/report/scripts/to_docx.py docs/reports/<NN-name>.md`. Markdown stays the source of truth.

## Red Flags — STOP

- Citing numbers from memory or reading code instead of fresh observed output.
- Ignoring an unsaved `.ipynb` when figures or models for `<NN-name>` already exist on disk.
- Soft-pedaling missed baselines, failed checks, or data caveats.

## Exit Gate

- Only when the user confirms the initiative is complete, check off `- [x] End-to-end run (user)` (when run), set `specs/<NN-name>.md` to `Status: done`, and create or refresh `specs/context.md` in place (dropping outdated details). For interim reports or missed targets, leave spec status unchanged and ask whether to iterate or close out.
- Share the TL;DR, key observations, and link to `docs/reports/<NN-name>.md` in plain text, mention that `.docx` export is available on request, and **stop**.
