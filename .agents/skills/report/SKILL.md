---
name: report
description: "Write a concise, decision-first summary report in docs/reports/<NN-name>.md grounded strictly in observed execution outputs and close out the initiative. Use whenever the user asks to summarize results, analyze outputs, write up findings, or create a report after running code."
---

# Report

Turns observed notebook, pipeline, or module outputs into a verified, decision-first report in `docs/reports/<NN-name>.md`, and closes out the initiative.

## Precondition

- Observed execution outputs exist for `<NN-name>`. Never report unrun code, estimated numbers, or memory-reconstructed metrics.

## Process

1. **Verify observed inputs & outputs:**
   Read `specs/<NN-name>.md`, list saved charts in `docs/figures/<NN-name>_*.png` (and artifacts in `models/`), and inspect actual outputs:
   - *Notebooks (`notebooks/<NN-name>.ipynb`):* Run `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`:
     - Complete outputs: continue.
     - Missing/partial/error outputs **while charts or models for `<NN-name>` already exist**: the `.ipynb` on disk is likely unsaved—ask the user to save (`Ctrl+S`) in JupyterLab rather than assuming missing packages or an unrun notebook.
     - No outputs and no artifacts: stop and ask the user to run the notebook in JupyterLab first.
   - *Modules, pipelines, or apps (`src/`, `pipelines/`, `apps/`):* Run `uv run --no-sync pytest` (if tests exist) and review user-shared outputs, run logs/metrics in `data/`, or saved charts in `docs/figures/`.

2. **Draft or update `docs/reports/<NN-name>.md`:**
   Populate `assets/report-template.md` concisely (target under ~2 pages):
   - **Decision-first TL;DR:** Lead with the main answer or outcome, headline evidence (e.g., key finding, metric vs. baseline, or deliverable status), and concrete recommendation.
   - **Analytical rigor:** Measure against the spec's success criteria or baseline (when applicable); give counts/context alongside relative figures; give failure modes, edge cases, and caveats equal weight to headline wins; separate observed patterns from causal claims and state uncertainty or assumptions plainly.
   - **Visuals & tables:** Keep tables compact and embed saved charts as `../figures/<NN-name>_<what>.png` (when figures exist).

3. **Audit every claim:**
   - Trace every number, percentage lift, and comparison directly to an observed output; remove unsupported or speculative claims.
   - Verify all `## Tasks & Verification` items in `specs/<NN-name>.md` are addressed.

4. **Optional Word (`.docx`) export:**
   If requested (requires `uv sync --extra docs`), run `uv run --no-sync python .agents/tools/export_docx.py docs/reports/<NN-name>.md` (Markdown remains the source of truth).

## Exit Gate

- Set `specs/<NN-name>.md` to `Status: done` and create/update `specs/context.md` (per `AGENTS.md`).
- Share the TL;DR, key observations, and link to `docs/reports/<NN-name>.md` in plain text, note that `.docx` export is available on request, and **stop**.
