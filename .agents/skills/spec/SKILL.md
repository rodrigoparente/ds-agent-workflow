---
name: spec
description: "Draft, update, or sync an initiative spec before writing or modifying code, and keep living project context current. Use only once a concrete direction is chosen (or when updating an existing spec); if what to build or how to approach it is still open, use brainstorm first."
---

# Spec

Aligns on data contracts, pipeline ordering, parameters, and verification in `specs/<NN-name>.md` before writing code.

## Process

1. **Inspect context & choose extend vs. new:**
   Read `specs/context.md` (if present), existing `specs/`, relevant outputs (`python3 .agents/tools/nb_summary.py notebooks/<NN-name>.ipynb` or logs in `data/`), and lightweight schemas/samples in `data/`.
   - **Extend `<NN-name>` (default for follow-ups, even if `done`):** Adding or comparing models, features, metrics, slices, plots, or fixes on the same setup stays in `<NN-name>`.
   - **Start `<(NN+1)-name>`:** Only for the first initiative, a distinct phase/setup (e.g., EDA → modeling), or productionizing notebook work into `src/`/`pipelines/`/`apps/` (`Builds on: <NN-name>`).
2. **Clarify only if needed:**
   If direction or architecture is still open, **stop and use `brainstorm` first**. If only 1–2 concrete details are missing, ask via structured questions (2–3 options, recommended first). Scoping answers **never** count as approval to code.
3. **Draft or update `specs/<NN-name>.md`:**
   Use `assets/spec-template.md` and keep only the specialized block(s) that apply (delete unused ones). Always be explicit about **grain**, **pipeline/transformation ordering**, **split/leakage boundaries**, **parameters**, and **Out of scope** boundaries. Track work with `- [ ]` checkboxes under `## Tasks & Verification`.
4. **Deliver & stop for approval (HARD GATE):**
   Always save new or revised specs as `Status: draft`. Share a concise summary and link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval) and **stop**. Wait for explicit user approval before setting `Status: approved` or invoking `code`—never draft/revise a spec and implement code in the same turn.
5. **Close & sync `specs/context.md`:**
   Once user-confirmed runs finish an initiative, set `Status: done` and **create `specs/context.md` if missing (or update it in place)** as a concise current snapshot—never a changelog—covering: *Project & Current State*, *Data Sources & Grain*, *Settled Rules & Decisions*, and *Shared Code & Artifacts*.
