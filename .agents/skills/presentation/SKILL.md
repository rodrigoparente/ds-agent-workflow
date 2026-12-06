---
name: presentation
description: "Use when asked to create slides, a presentation, a slide deck, or a talk from a report, research brief, or technical work."
---

# Presentation

Turns a report, research brief, or technical findings into a consistent `.pptx` deck with presenter notes via `scripts/deck.py` (modes: `auto` agent-drafted outline or `guided` user-led outline).

## Process

1. **Gather source material:**
   If source files aren't named, ask which ones to use. Read them fully (for notebooks, read `notebooks/py/<NN-name>.py` and run `uv run --no-sync python .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb`) and scan `docs/figures/` for relevant saved charts. Note key findings, numbers, tables, caveats, figure paths, and relevant code snippets.
2. **Setup (1 short round):**
   Ask via structured questions (recommended option first) only what wasn't already specified:
   - **Mode:** `auto` or `guided` — **never silently default** when unstated
   - **Audience, goal & setting:** who is listening, what they should understand/decide, duration (~1 slide per 1–2 min), and technical depth
   - **Language & deck name:** match source language unless told otherwise; ask what to name `docs/presentations/<name>.pptx` (source at `docs/presentations/json/<name>.json`, never auto-name)
3. **Outline & confirm (HARD GATE):**
   Read `references/story.md` before structuring slides.
   - **`auto`:** Draft the section arc and full numbered slide outline yourself.
   - **`guided`:** Present a compact, scannable brief of available material (core findings/metrics, context/approach, available `docs/figures/` paths, code highlights, caveats/next steps), ask for the user's plain-language outline, and refine it into clean sections, titles, and layouts.
   - Share the full numbered outline (`Slide # · Title · Layout/evidence + figure path · Brief focus`) in **plain text** (no question dialog for approval) and **wait for explicit confirmation** before creating `docs/presentations/json/<name>.json` or running `deck.py` (re-confirm after any requested outline edits).
4. **Build deck:**
   Create `docs/presentations/json/` if needed and write `docs/presentations/json/<name>.json` following `references/story.md` and `assets/example.json`, referencing existing figures directly (e.g., `docs/figures/<NN-name>_<what>.png`—do not duplicate figures into a per-deck folder). Run `uv run --no-sync python .agents/skills/presentation/scripts/deck.py docs/presentations/json/<name>.json` (requires `uv sync --extra docs`; saves `docs/presentations/<name>.pptx`) and fix every `WARNING`.
5. **Visual self-check & iterate:**
   Render previews outside the repo (`rm -rf /tmp/deck && mkdir -p /tmp/deck && soffice --headless --convert-to pdf --outdir /tmp/deck docs/presentations/<name>.pptx`, then `pdftoppm -png -r 60 /tmp/deck/<name>.pdf /tmp/deck/slide`) and inspect every slide for cut-off text, overlaps, or crowding (if LibreOffice isn't installed, note it and review `docs/presentations/json/<name>.json` carefully). Share the `.pptx` path and iterate on requested edits to the JSON until approved.

## Red Flags — STOP

- Auto-naming `docs/presentations/<name>.pptx` or silently defaulting `auto`/`guided`.
- Writing `docs/presentations/json/<name>.json` or running `deck.py` before explicit outline confirmation.
- Skipping `soffice`/`pdftoppm` visual inspection because `docs/presentations/json/<name>.json` "looks clean".

## Exit Gate

- Share `docs/presentations/<name>.pptx` in plain text, mention optional PDF export (`soffice --headless --convert-to pdf --outdir docs/presentations docs/presentations/<name>.pptx`, or export immediately if already requested), and **stop**.
