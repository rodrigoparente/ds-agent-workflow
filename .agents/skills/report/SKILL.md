---
name: report
description: "Turns observed run outputs into a short, decision-first report in docs/reports/<NN-name>.md and closes out the initiative once the user confirms. Use when asked to summarize results, analyze executed outputs, or write up findings."
---

# Report

Write a short, verified report from observed outputs in `docs/reports/<NN-name>.md`. Never report unrun code or numbers from memory.

## Process

1. **Inspect observed outputs.** Read `specs/<NN-name>.md`, list `docs/figures/<NN-name>_*.png` and any `models/` artifacts, and check real outputs:
   - **Notebooks:** run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`.
     - If outputs are missing/partial/failed *while charts or models for `<NN-name>` already exist*, the `.ipynb` is likely unsaved—ask the user to save (`Ctrl+S`) in JupyterLab before assuming an unrun notebook or missing package.
     - If there are no outputs and no artifacts, stop and ask the user to run the notebook first.
   - **`src/` modules, scripts, or apps:** run `uv run --no-sync pytest` (if `tests/` exists) and review user-shared outputs, `data/` logs/metrics, and `docs/figures/`.

2. **Draft `docs/reports/<NN-name>.md`** from `assets/report-template.md` (aim for under ~2 pages):
   - **Decision-first TL;DR:** main answer, headline evidence (e.g., finding, metric vs. baseline, deliverable status), and next step.
   - **Honest analysis:** compare against the spec's success criteria or baseline and state plainly when a target was not met. Include raw counts next to relative figures, give caveats equal weight to wins, and separate observed patterns from causal claims.
   - **Visuals & tables:** keep tables compact; embed saved charts as `../figures/<NN-name>_<what>.png`.

3. **Verify every claim.** Tie every number, lift, and comparison to a source read this turn (e.g., a `nb_summary.py` cell, `data/` log, or chart) and remove anything unsupported.

4. **Optional `.docx` export** (only if requested; needs `uv sync --extra docs`): `uv run --no-sync python .agents/skills/report/scripts/to_docx.py docs/reports/<NN-name>.md`. Markdown stays the source of truth.

## Handoff

Share the TL;DR, key observations, and report path, and note that `.docx` export is available on request. If the user already confirmed the initiative is finished, close it out per `AGENTS.md` (`Status: done` + refresh `specs/context.md`); otherwise leave the spec status unchanged and ask whether to iterate or close out, then stop.
