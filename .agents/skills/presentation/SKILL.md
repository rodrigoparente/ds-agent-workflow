---
name: presentation
description: "Builds a .pptx slide deck with presenter notes from a report, research brief, or technical work, from an outline the user confirms first. Use when asked to create slides, a presentation, a slide deck, or a talk."
---

# Presentation

Build `docs/presentations/<name>.pptx` with presenter notes via `scripts/deck.py`, in `auto` (you draft the outline) or `guided` (the user leads it) mode.

## Process

1. **Gather sources.** If sources aren't named, ask which to use. Read them fully and scan `docs/figures/` for saved charts. For notebooks, read `notebooks/py/<NN-name>.py` and run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`. Note key findings, numbers, tables, caveats, figure paths, and useful code snippets.

2. **Setup (one short round).** Ask only for what isn't already stated:
   - **Mode:** `auto` or `guided` (never default silently).
   - **Audience, goal, setting:** who listens, key takeaway/decision, duration (~1 slide per 1–2 min), technical depth.
   - **Theme & font pair:** suggest a theme suited to the setting (`paper` warm editorial, `swiss` crisp technical, `forest` executive calm, `midnight` full dark keynote, or `ink` boardroom framed) and a font pair (`editorial`: Georgia + Calibri, `classic`: Georgia + Arial, `modern`: Arial + Arial, `clean`: Calibri + Calibri, `humanist`: Trebuchet MS + Calibri, or custom `{"heading", "body"}`); optional `"accent": "#RRGGBB"`.
   - **Language & deck name:** match the source language unless told otherwise; ask what to name `docs/presentations/<name>.pptx` (never auto-name; JSON goes in `docs/presentations/json/<name>.json`).

3. **Outline & confirm (before writing JSON or running `deck.py`).** Read `references/story.md` first.
   - `auto`: draft the section arc and full numbered outline, varying layouts and including 1–2 pacing/emphasis beats (e.g., `statement`, split `callout`, or `"emphasis": "soft"` / `"accent"`).
   - `guided`: share a compact brief of available material (e.g., findings and metrics, context and approach, figure paths, code highlights, caveats and next steps), ask for the user's outline, and refine it into sections, titles, layouts, and emphasis beats.
   - Share the numbered outline (`Slide # · Title · Layout/evidence + emphasis/figure path · Focus`) and wait for explicit confirmation (re-confirm after outline edits).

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
