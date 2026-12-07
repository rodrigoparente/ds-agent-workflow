---
name: report
description: "Turns observed run outputs into a short, decision-first report in docs/reports/<NN-name>.md and closes out the initiative once the user confirms. Use when asked to summarize results, analyze executed outputs, or write up findings."
---

# Report

Write a short, verified report from observed notebook, pipeline, or module outputs, and close out the initiative when the user confirms it is complete.

## Precondition

Observed run outputs exist for `<NN-name>`. Never report unrun code, estimated numbers, or metrics from memory.

## Process

1. **Verify observed inputs and outputs.** Read `specs/<NN-name>.md`, list `docs/figures/<NN-name>_*.png` and any `models/` artifacts, and inspect the real outputs:
   - **Notebooks:** run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
     - Complete outputs: continue.
     - Missing, partial, or failed outputs *while charts or models for `<NN-name>` already exist*: the `.ipynb` on disk is probably unsaved. Ask the user to save (`Ctrl+S`) in JupyterLab rather than assuming a missing package or an unrun notebook.
     - No outputs and no artifacts: stop and ask the user to run the notebook first.
   - **Modules, scripts, apps (`src/`):** run `uv run --no-sync pytest` (if `tests/` exists) and review user-shared outputs, `data/` logs and metrics, and `docs/figures/`.

2. **Draft or update `docs/reports/<NN-name>.md`** from `assets/report-template.md`, in under ~2 pages:
   - **Decision-first TL;DR:** the main answer, headline evidence (e.g., finding, metric vs. baseline, or deliverable status), and a concrete next step.
   - **Honest analysis:** compare against the spec's success criteria or baseline and say plainly when a target was not met. Give raw counts next to relative figures, give failure modes and caveats equal weight to wins, and separate observed patterns from causal claims.
   - **Visuals and tables:** compact tables; embed saved charts as `../figures/<NN-name>_<what>.png`.

3. **Check every claim.** Tie each number, percentage lift, and comparison to a source read this turn (e.g., a `nb_summary.py` cell, a `data/` log, a chart). Remove anything unsupported. Confirm every implementation task in the spec is addressed, leaving `- [ ] End-to-end run (user)` unchecked until closeout.

4. **Optional `.docx` export**, only if requested (needs `uv sync --extra docs`): `uv run --no-sync python .agents/skills/report/scripts/to_docx.py docs/reports/<NN-name>.md`. Markdown stays the source of truth.

## Red Flags

- Citing numbers from memory or from reading code instead of fresh output.
- Ignoring an unsaved `.ipynb` when figures or models already exist.
- Soft-pedaling missed baselines, failed checks, or data caveats.

## Exit Gate

- Close out only when the user confirms the initiative is complete, following the closeout rules in `AGENTS.md`. Otherwise (including interim reports or missed targets), leave the spec status unchanged and ask in plain text whether to iterate or close out.
- Share the TL;DR, key observations, and the report path in plain text, mention that `.docx` export is available on request, and stop.
