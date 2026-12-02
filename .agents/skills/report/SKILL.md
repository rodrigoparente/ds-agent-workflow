---
name: report
description: "Generate a clear, verified summary report from executed notebook, pipeline, or module outputs. Triggers whenever the user requests results, summaries, findings, analysis write-ups, or reports after running code."
---

# Report

Transforms executed notebook, pipeline, or module outputs into a concise, verified summary report in `docs/reports/<NN-name>.md`.

## Process

1. **Verify inputs & outputs:**
   Read `specs/<NN-name>.md`, list saved charts in `docs/figures/<NN-name>_*.png` (and artifacts in `models/`), and extract actual outputs:
   - *Notebooks (`notebooks/<NN-name>.ipynb`):* Run `python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`, then:
     - Outputs look complete: continue.
     - No outputs, partial execution, or an error, **but charts or models for `<NN-name>` already exist**: the `.ipynb` on disk is probably unsaved. Ask the user to save (`Ctrl+S`) in JupyterLab; don't assume missing packages or an unrun notebook.
     - No outputs and no artifacts: STOP and ask the user to run the notebook in JupyterLab first.
   - *Modules, pipelines, or apps (`src/`, `pipelines/`, `apps/`):* Run `uv run --no-sync pytest` (if tests exist) and review user-shared outputs, run logs/metrics/summaries in `data/`, or saved charts in `docs/figures/`.
2. **Draft or update report (`docs/reports/<NN-name>.md`):**
   Populate `assets/report-template.md` under 2 pages:
   - Ground every metric, table, and claim in observed outputs; give caveats, failure modes, and open questions equal weight as successes.
   - Embed relevant saved charts from `docs/figures/` as `../figures/<NN-name>_<what>.png`.
3. **Audit claims before finalizing:**
   - Trace every number, percentage lift, and comparison to an observed output; remove unsupported causal or speculative claims.
   - Confirm baseline comparisons (if applicable) and all `## Tasks & Verification` items in `specs/<NN-name>.md` are addressed.
4. **Deliver & stop (HARD GATE):**
   Update `specs/<NN-name>.md` to `Status: done`, and **create `specs/context.md` if missing (or update it in place)** as a concise current snapshot—never a changelog—covering: *Project & Current State*, *Data Sources & Grain*, *Settled Rules & Decisions*, and *Shared Code & Artifacts*. Share the TL;DR and key observations in plain text with a link to `docs/reports/<NN-name>.md`, mention that a `.docx` export is available on request, and **stop** (never auto-start `presentation` or another skill).
5. **Optional Word (`.docx`) export:**
   If requested (requires `uv sync --extra docs`), run `uv run --no-sync python .agents/tools/export_docx.py docs/reports/<NN-name>.md` (for PDF, open the `.docx` and Save as PDF; Markdown remains the source of truth).
