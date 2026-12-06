---
name: report
description: "Use when asked to summarize observed run outputs, analyze executed results, write up findings, or close out a completed initiative."
---

# Report

Turns observed notebook, pipeline, or module outputs into a verified, decision-first report in `docs/reports/<NN-name>.md`, and closes out the initiative once confirmed complete.

## Precondition

- Observed execution outputs exist for `<NN-name>`. Never report unrun code, estimated numbers, or memory-reconstructed metrics.

## Process

1. **Verify observed inputs & outputs:**
   Read `specs/<NN-name>.md`, list saved charts in `docs/figures/<NN-name>_*.png` (and artifacts in `models/`), and inspect actual outputs:
   - *Notebooks (`notebooks/<NN-name>.ipynb`):* Run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`:
     - Complete outputs: continue.
     - Missing/partial/error outputs **while charts or models for `<NN-name>` already exist**: the `.ipynb` on disk is likely unsaved—ask the user to save (`Ctrl+S`) in JupyterLab rather than assuming missing packages or an unrun notebook.
     - No outputs and no artifacts: stop and ask the user to run the notebook in JupyterLab first.
   - *Modules, scripts, or apps (`src/`):* Run `uv run --no-sync pytest` (if `tests/` exists) and review user-shared outputs, run logs/metrics in `data/`, or saved charts in `docs/figures/`.

2. **Draft or update `docs/reports/<NN-name>.md`:**
   Populate `assets/report-template.md` concisely (target under ~2 pages):
   - **Decision-first TL;DR:** Lead with the main answer or outcome, headline evidence (e.g., key finding, metric vs. baseline, or deliverable status), and concrete recommendation.
   - **Analytical rigor:** Measure against the spec's success criteria or baseline; state explicitly when a criterion or baseline was **not** met (never reframe a miss as a win); give counts alongside relative figures; give failure modes and caveats equal weight to wins; separate observed patterns from causal claims.
   - **Visuals & tables:** Keep tables compact and embed saved charts as `../figures/<NN-name>_<what>.png` (when figures exist).

3. **Audit every claim:**
   - Trace every number, percentage lift, and comparison directly to a specific observed source read in this turn (notebook cell via `nb_summary.py`, log/artifact path in `data/`, or saved chart in `docs/figures/`); remove unsupported or speculative claims.
   - Verify all `## Tasks & Verification` items in `specs/<NN-name>.md` are addressed.

4. **Optional Word (`.docx`) export:**
   If requested (requires `uv sync --extra docs`), run `uv run --no-sync python .agents/skills/report/scripts/to_docx.py docs/reports/<NN-name>.md` (Markdown remains the source of truth).

## Red Flags — STOP

- Citing numbers from memory or reading code instead of fresh observed output.
- Ignoring an unsaved `.ipynb` when figures/models for `<NN-name>` already exist on disk.
- Soft-pedaling missed baselines, failed checks, or data caveats.

## Exit Gate

- Only when the user confirms the initiative is complete, set `specs/<NN-name>.md` to `Status: done` and create or refresh `specs/context.md` in place (removing obsolete details so it matches current specs and code, per `AGENTS.md`). For interim or missed-bar reports, leave spec status unchanged and ask whether to iterate or close out.
- Share the TL;DR, key observations, and link to `docs/reports/<NN-name>.md` in plain text, note that `.docx` export is available on request, and **stop**.
