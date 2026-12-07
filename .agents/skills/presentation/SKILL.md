---
name: presentation
description: "Builds a .pptx slide deck with presenter notes from a report, research brief, or technical work, from an outline the user confirms first. Use when asked to create slides, a presentation, a slide deck, or a talk."
---

# Presentation

Turn a report, research brief, or technical findings into `docs/presentations/<name>.pptx` via `scripts/deck.py`. Modes: `auto` (you draft the outline) or `guided` (the user leads it).

## Process

1. **Gather source material.** If sources aren't named, ask which to use. Read them fully and scan `docs/figures/` for saved charts. For notebooks, read `notebooks/py/<NN-name>.py` and run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`. Note key findings, numbers, tables, caveats, figure paths, and useful code snippets.

2. **Setup (one short round).** Ask via structured questions (recommended option first), only for what isn't already stated:
   - **Mode:** `auto` or `guided`. Never default silently.
   - **Audience, goal, setting:** who listens, what they should take away or decide, duration (about one slide per 1-2 minutes), technical depth.
   - **Language and deck name:** match the source language unless told otherwise. Ask what to name `docs/presentations/<name>.pptx` (source JSON goes in `docs/presentations/json/<name>.json`). Never auto-name.

3. **Outline and confirm (hard gate).** Read `references/story.md` before structuring slides.
   - `auto`: draft the section arc and the full numbered outline yourself.
   - `guided`: share a compact brief of available material (e.g., findings and metrics, context and approach, figure paths, code highlights, caveats and next steps), ask for the user's outline in plain language, and refine it into sections, titles, and layouts.
   - Share the numbered outline in plain text (`Slide # · Title · Layout/evidence + figure path · Focus`). Wait for explicit confirmation before creating the JSON or running `deck.py`, and re-confirm after any outline edit, since rebuilding a deck is slower than fixing an outline.

4. **Build.** Create `docs/presentations/json/` if needed and write `<name>.json` following `references/story.md` and `assets/example.json`. Reference existing figures in place (e.g., `docs/figures/<NN-name>_<what>.png`); don't copy them. Run `uv run --no-sync python .agents/skills/presentation/scripts/deck.py docs/presentations/json/<name>.json` (needs `uv sync --extra docs`) and fix every `WARNING`.

5. **Visual self-check and iterate.** Render previews outside the repo:
   ```bash
   mkdir -p /tmp/deck && rm -f /tmp/deck/*.pdf /tmp/deck/slide-*.png
   soffice --headless --convert-to pdf --outdir /tmp/deck docs/presentations/<name>.pptx
   pdftoppm -png -r 60 /tmp/deck/<name>.pdf /tmp/deck/slide
   ```
   Inspect every slide for cut-off text, overlaps, and crowding. If LibreOffice isn't installed, say so and review the JSON carefully. Share the `.pptx` path as a draft for review and iterate on requested edits to the JSON until the user approves the slides.

## Red Flags

- Auto-naming the deck, or defaulting silently to `auto` or `guided`.
- Writing the JSON or running `deck.py` before explicit outline confirmation.
- Skipping the visual check because the JSON "looks clean".

## Exit Gate

Once the user approves the slides, unless the format was already stated, ask via a structured question which format to export: `pptx` (recommended, already built) or `pdf`. Don't assume. If `pdf`, run `soffice --headless --convert-to pdf --outdir docs/presentations docs/presentations/<name>.pptx`. Share the final file path in plain text and stop.
