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
   If 1–2 concrete details are still missing (e.g., scope boundary, acceptance bar, key parameters), clarify them before drafting. Answering scoping questions **never** counts as approval to code.

3. **Draft or update `specs/<NN-name>.md`:**
   Start from `assets/spec-template.md`, keep only the specialized block(s) that apply, and delete unused ones. Make the contract genuinely auditable:
   - **Clear goal & success bar:** State the exact objective or hypothesis and how success will be judged (e.g., baseline to beat, acceptance checks, or concrete deliverables) *before* coding.
   - **Explicit input/output contracts:** Specify inputs, expected outputs/artifacts, and the constraints that apply to this task (e.g., schema, row grain, or join keys for tabular data; write/idempotency behavior for pipelines; request/response contracts for services).
   - **Ordered execution & risk checks:** Lay out the exact sequence of steps where order matters, and explicitly call out task-relevant failure modes or invariants (e.g., leakage boundaries and split ordering in modeling, join fan-out or idempotency in pipelines, train/serving parity or fallbacks in serving).
   - **Tight scope & layout exceptions:** List concrete `Out of scope` boundaries to prevent drift. If the work needs a deviation from `AGENTS.md` standard folders, state and justify the proposed exception here.
   - **Verifiable tasks:** List concrete `- [ ]` checkboxes under `## Tasks & Verification` naming target files/modules and checks.

## Exit Gate

- Save new or revised specs as `Status: draft`.
- Share a concise summary and link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval), and **stop** until the user explicitly approves `Status: approved`.
