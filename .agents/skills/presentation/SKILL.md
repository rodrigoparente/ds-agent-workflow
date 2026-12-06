---
name: presentation
description: "Use when asked to create slides, a presentation, a slide deck, or a talk from a report, research brief, or technical work."
---

# Presentation

Turns a report, research brief, or technical findings into a `.pptx` deck with presenter notes via `scripts/deck.py`. Modes: `auto` (agent drafts the outline) or `guided` (user leads the outline).

## Process

1. **Gather source material:**
   If source files aren't named, ask which ones to use. Read them fully and scan `docs/figures/` for relevant saved charts. For notebooks, read `notebooks/py/<NN-name>.py` and run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`. Note key findings, numbers, tables, caveats, figure paths, and useful code snippets.

2. **Setup (1 short round):**
   Ask via structured questions (recommended option first) only for what wasn't already specified:
   - **Mode:** `auto` or `guided` — **never silently default** when unstated.
   - **Audience, goal & setting:** Who is listening, what they should take away or decide, duration (~1 slide per 1–2 min), and technical depth.
   - **Language & deck name:** Match the source language unless told otherwise. Ask what to name `docs/presentations/<name>.pptx` (source JSON lives at `docs/presentations/json/<name>.json`; never auto-name).

3. **Outline & confirm (HARD GATE):**
   Read `references/story.md` before structuring slides.
   - **`auto`:** Draft the section arc and full numbered slide outline yourself.
   - **`guided`:** Share a compact brief of available material (e.g., core findings/metrics, context/approach, available `docs/figures/` paths, code highlights, caveats/next steps), ask for the user's plain-language outline, and refine it into clean sections, titles, and layouts.
   - Share the full numbered outline (`Slide # · Title · Layout/evidence + figure path · Brief focus`) in **plain text** (no question dialog for approval). Wait for **explicit confirmation** before creating `docs/presentations/json/<name>.json` or running `deck.py`, and re-confirm after any requested outline edits.

4. **Build deck:**
   Create `docs/presentations/json/` if needed and write `docs/presentations/json/<name>.json` following `references/story.md` and `assets/example.json`. Reference existing figures directly (e.g., `docs/figures/<NN-name>_<what>.png`—don't copy figures into a per-deck folder). Run `uv run --no-sync python .agents/skills/presentation/scripts/deck.py docs/presentations/json/<name>.json` (requires `uv sync --extra docs`; saves `docs/presentations/<name>.pptx`) and fix every `WARNING`.

5. **Visual self-check & iterate:**
   Render slide previews outside the repo:
   - `mkdir -p /tmp/deck && rm -f /tmp/deck/*.pdf /tmp/deck/slide-*.png`
   - `soffice --headless --convert-to pdf --outdir /tmp/deck docs/presentations/<name>.pptx`
   - `pdftoppm -png -r 60 /tmp/deck/<name>.pdf /tmp/deck/slide`
   Inspect every slide for cut-off text, overlaps, or crowding. If LibreOffice isn't installed, note that and review `docs/presentations/json/<name>.json` carefully. Share the `.pptx` path and iterate on requested edits to the JSON until approved.

## Red Flags — STOP

- Auto-naming `docs/presentations/<name>.pptx` or silently defaulting `auto`/`guided`.
- Writing `docs/presentations/json/<name>.json` or running `deck.py` before explicit outline confirmation.
- Skipping `soffice`/`pdftoppm` visual checks because `docs/presentations/json/<name>.json` "looks clean".

## Exit Gate

- Share `docs/presentations/<name>.pptx` in plain text, mention optional PDF export (`soffice --headless --convert-to pdf --outdir docs/presentations docs/presentations/<name>.pptx`, or export right away if already requested), and **stop**.
