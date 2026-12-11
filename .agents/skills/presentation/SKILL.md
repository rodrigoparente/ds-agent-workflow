---
name: presentation
description: "Builds an editable .pptx slide deck with optional presenter or study notes from project files, research, study material, or a topic. Use when asked to create slides, a presentation, a slide deck, or a talk."
---

# Presentation

Build `docs/presentations/<name>.pptx` via `scripts/deck.py` in `auto` (you draft the outline) or `guided` (the user leads it) mode.

## Process

1. **Gather sources.** Check which repo files (reports, specs, research briefs, `docs/figures/`, or notebooks via `notebooks/py/<NN-name>.py` + `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`) or user-provided notes/topics to use. If unclear, ask before proceeding. Note key concepts, numbers, tables, caveats, figure paths, and useful code snippets.

2. **Setup (one short round).** Ask only for what isn't already stated:
   - **Mode:** `auto` or `guided` (never default silently).
   - **Audience, goal & tone:** who this is for and what style fits best (e.g., study/teaching, paper walkthrough, technical deep-dive, project update, executive decision, or general talk).
   - **Size / pacing:** talk duration (~1 slide per 1–2 min) **or** scope/target slide count for study or async decks (e.g., short ~5–8, standard ~10–15, deep ~15–25).
   - **Notes:** spoken script or study notes (default), or no notes (`"notes": false`).
   - **Theme & accent:** suggest a light theme (`paper` warm editorial, `swiss` clean minimalist, or `forest` calm structured) with optional `"accent": "#RRGGBB"`.
   - **Language & deck name:** match the source/request language unless told otherwise; ask what to name `docs/presentations/<name>.pptx` (never auto-name; JSON goes in `docs/presentations/json/<name>.json`).

3. **Outline & build gate.** Read `references/story.md` first.
   - `auto`: propose an arc suited to the goal and share the full numbered outline (`Slide # · Title · Layout/evidence + emphasis/figure path · Focus`), varying layouts and pacing beats (`statement`, `callout`, or `"emphasis": "soft"` / `"accent"`). Wait for explicit confirmation before building (re-confirm after outline edits).
   - `guided` (**strict two-turn flow**):
     1. **Inventory only — do NOT suggest slides yet:** share a compact brief of available material (core topics/concepts, key numbers, figure paths, code snippets, caveats) and ask how the user wants to structure or select the slides. Stop and wait for their reply.
     2. **After the user replies:** if they give a high-level direction (e.g., focus areas or loose blocks), map it into a numbered outline (`Slide # · Title · Layout/evidence + figure path · Focus`) for a quick confirmation before building. If they already listed the slides in detail or asked to build right away, go straight to Step 4.

4. **Build.** Create `docs/presentations/json/` if needed and write `<name>.json` following `references/story.md` and `assets/example.json`. Reference existing figures in place (e.g., `docs/figures/<NN-name>_<what>.png`); don't copy them. Run `uv run --no-sync python .agents/skills/presentation/scripts/deck.py docs/presentations/json/<name>.json` (needs `uv sync --extra docs`) and fix every `WARNING`.

5. **Visual self-check & iterate.** Render previews outside the repo:
   ```bash
   mkdir -p /tmp/deck && rm -f /tmp/deck/*.pdf /tmp/deck/slide-*.png
   soffice --headless --convert-to pdf --outdir /tmp/deck docs/presentations/<name>.pptx
   pdftoppm -png -r 60 /tmp/deck/<name>.pdf /tmp/deck/slide
   ```
   Inspect every slide for cut-off text, overlaps, and crowding (if LibreOffice isn't installed, say so and review the JSON carefully). Share `docs/presentations/<name>.pptx` and iterate on requested edits until approved.

## Handoff

Share the final `docs/presentations/<name>.pptx` path and stop. Mention optional PDF export—or run `soffice --headless --convert-to pdf --outdir docs/presentations docs/presentations/<name>.pptx` right away if the user already asked for PDF.
