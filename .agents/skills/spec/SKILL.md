---
name: spec
description: "Draft or update an auditable initiative spec in specs/<NN-name>.md before any code is written. Use once a concrete direction is chosen or when extending/fixing an existing spec; if direction is still open, explore first."
---

# Spec

Turns a chosen direction into a crisp, auditable contract (`specs/<NN-name>.md`) so implementation stays predictable, verifiable, and bounded.

## Precondition

- A concrete direction is already chosen (or an existing spec is being extended/revised). If *what* to build or *how* to approach it is still open, stop and tell the user we should brainstorm the direction first rather than inventing architecture silently.

## Process

1. **Inspect context & choose extend vs. new:**
   Read `specs/context.md` (if present), existing `specs/`, relevant outputs (`nb_summary.py` or `data/` logs), and lightweight `data/` profiles.
   - **Extend `<NN-name>` (default for follow-ups & fixes, even if `done`):** Adding or comparing models, features, metrics, slices, plots, or bug fixes on the same setup stays in `<NN-name>` (reopening it as `Status: draft`).
   - **Start `<(NN+1)-name>`:** Only for the first initiative, a distinct phase/setup (e.g., EDA → modeling), or productionizing notebook work into `src/`/`pipelines/`/`apps/` (`Builds on: <NN-name>`).

2. **Close narrow gaps:**
   If 1–2 concrete details are still missing (e.g., split cutoff, acceptance bar, write mode), clarify them before drafting. Answering scoping questions **never** counts as approval to code.

3. **Draft or update `specs/<NN-name>.md`:**
   Start from `assets/spec-template.md`, keep only the specialized block(s) that apply, and delete unused ones. Make the contract genuinely auditable:
   - **Falsifiable goal & baseline:** State the exact question/hypothesis and the baseline or acceptance bar *before* coding.
   - **Explicit grain & contracts:** Define `1 row = ?`, join keys/cardinality, expected output schema, and write mode (`overwrite` / `upsert` / `partition`).
   - **Strict pipeline order & trap checks:** Specify ordered steps (`Ingest & Clean` → `Join / Aggregate` → `Split` → `Transform / Features` → `Train / Compute / Serve` → `Evaluate / Persist`), calling out leakage boundaries, label delay, join fan-out, and idempotency risks explicitly.
   - **Tight scope & layout exceptions:** List concrete `Out of scope` boundaries to prevent drift. If the work needs a deviation from `AGENTS.md` standard folders, state and justify the proposed exception here.
   - **Verifiable tasks:** List concrete `- [ ]` checkboxes under `## Tasks & Verification` naming target files/modules and checks.

## Exit Gate

- Save new or revised specs as `Status: draft`.
- Share a concise summary and link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval), and **stop** until the user explicitly approves `Status: approved`.
