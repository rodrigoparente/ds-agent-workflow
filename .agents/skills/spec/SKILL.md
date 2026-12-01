---
name: spec
description: Draft, update, or sync an initiative spec before writing or modifying code, and keep living project context current. Use whenever the user wants to explore project data, run or extend an experiment, add or compare models/metrics, or build/modify notebooks, src modules, pipelines, or apps.
---

# Spec

Aligns on data contracts, exact pipeline ordering, parameters, and verification before writing code.

## Process

1. **Check context & choose extend vs. new:**
   Read `specs/context.md` (if present), existing `specs/`, relevant outputs (`python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb` or logs in `data/`), and lightweight schemas/samples in `data/`.
   - **Extend `<NN-name>` (default for follow-ups, even if `done`):** Adding or comparing models, features, metrics, slices, plots, or fixes on the same setup stays in `<NN-name>`.
   - **Start `<(NN+1)-name>`:** Only for the first initiative, a distinct phase/setup (e.g., EDA → modeling), or productionizing notebook work into `src/`/`pipelines/`/`apps/` (`Builds on: <NN-name>`).
2. **Clarify only if needed:**
   If the problem is broad or has open architectural/modeling trade-offs, suggest or run `brainstorm` first. If only 1–2 small details are missing, ask via your structured question tool (2–3 concrete options, recommended first). Never treat scoping answers as approval to code.
3. **Write or update `specs/<NN-name>.md`:**
   Use `assets/spec-template.md` and keep only the specialized block(s) that apply (delete unused ones). Always be explicit about **grain**, **pipeline/transformation ordering**, **when/how splits happen** (anti-leakage), **parameters**, and **Out of scope** boundaries. Track work with `- [ ]` checkboxes under `## Tasks & Verification`.
4. **Two-speed confirmation:**
   - **New initiative or change with open trade-offs / `[OPEN]` items (`Status: draft`):** Share a concise summary and link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval) and wait for the user's go-ahead. Once confirmed, set `Status: approved`.
   - **Small, clear edit on an existing spec (zero `[OPEN]` items):** Update the affected sections and add unchecked `- [ ]` task(s) directly in place (set `Status: approved`). If the user only asked to update the spec, stop and share a one-line summary in plain text; if the user explicitly asked to make the change (intent to implement), proceed straight into `code`.
5. **Mark `done` & keep `specs/context.md` current:**
   Once verified/executed, set `Status: done`. Whenever a permanent project truth is confirmed (data sources & grain, domain quirks/rules, shared modules, current baselines/production artifacts), edit `specs/context.md` directly in place (create lazily; keep as a concise current snapshot, never a changelog).
