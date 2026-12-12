---
name: report
description: "Turns observed run outputs into a focused, prose-first report in docs/reports/<NN-name>.md and closes out the spec once the user confirms. Use when asked to summarize results, analyze executed outputs, or write up findings."
---

# Report

Write a focused, verified narrative report from observed outputs in `docs/reports/<NN-name>.md`. Never report unrun code or numbers from memory.

## Process

1. **Inspect observed outputs.** Read `specs/<NN-name>.md`, list `docs/figures/<NN-name>_*.png` and any `models/` artifacts, and check real outputs:
   - **Notebooks:** run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`. If it shows missing or partial outputs: when figures or models for `<NN-name>` already exist, ask the user to save the notebook (`Ctrl+S`) in JupyterLab; otherwise stop and ask them to run it first.
   - **`src/` modules, scripts, or apps:** run `uv run --no-sync pytest` (if `tests/` exists) and review user-shared outputs, `data/` logs/metrics, and `docs/figures/`.
   - For ML work, check `.agents/skills/crisp-ml/references/04-ml-qa.md` (and `01-business-data.md` for business success criteria) for missing caveats or acceptance gaps.

2. **Draft `docs/reports/<NN-name>.md`** from `assets/report-template.md` as a focused narrative memo (~2–3 pages as needed, without padding):
   - **Prose-first technical explainer:** Write clear, direct paragraphs explaining the *what, how, and why*—what was run and observed, how the setup or data produced those patterns, and why they matter for the decision. Avoid bullet-point dumps; reserve bullets and numbered lists for true enumerations (e.g., `Next Steps`) or compact recaps.
   - **Decision-first TL;DR:** Open with one short connected paragraph stating the main answer, headline evidence (finding, metric vs. baseline, raw counts, or deliverable status), and recommended next step.
   - **Honest, interpretive analysis:** Compare directly against the spec's `Success criteria` and `## Checks` and state plainly when a target was not met. Explain *why* key setup choices were made, pair relative figures with raw counts, give caveats equal weight to wins, and separate observed patterns from causal claims.
   - **Visuals & tables anchored in prose:** Keep tables compact and embed saved charts as `../figures/<NN-name>_<what>.png`. Surround every table and figure with prose explaining what pattern it shows, how it likely arises, and what it implies.

3. **Verify every claim.** Tie every number, lift, and comparison to a source read this turn (e.g., a `nb_summary.py` cell, `data/` log, or chart) and remove anything unsupported.

4. **Optional `.docx` export** (only if requested; needs `uv sync --extra docs`): `uv run --no-sync python .agents/skills/report/scripts/to_docx.py docs/reports/<NN-name>.md`. Markdown stays the source of truth.

## Handoff

Share the TL;DR, key observations, and report path, and note that `.docx` export is available on request. Ask whether to iterate or close out; close out per `AGENTS.md` only once the user confirms the spec is finished, then stop.
