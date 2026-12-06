---
name: spec
description: "Use when a concrete direction is chosen and a task, experiment, pipeline, app change, or bug fix needs to be specified or an existing spec needs to be extended or revised before editing code."
---

# Spec

Turns a chosen direction into a crisp, auditable contract (`specs/<NN-name>.md`) so implementation stays predictable, bounded, and verifiable.

## Precondition

- A concrete direction is already chosen (or an existing spec is being extended/revised). If *what* to build or *how* to approach it is still open, stop and tell the user we should brainstorm first rather than inventing architecture silently.

## Process

1. **Inspect context & choose extend vs. new:**
   Read `specs/context.md` (if present), existing `specs/`, relevant outputs (`nb_summary.py` or `data/` logs), and lightweight `data/` profiles.
   - **Extend `<NN-name>` in place (follow-ups, contract/parameter changes, or post-`done` fixes):** Update affected sections directly so the spec stays a compact contract of the current state (never append a changelog), add only new `- [ ]` tasks, and briefly note bug-fix root cause/safeguard under `## Failure Modes & Edge Cases` or `## Decisions & Open Questions` (reopening `done` as `Status: draft`). Clear implementation defects violating an already-`approved` spec go directly to `code`.
   - **Start `<(NN+1)-name>`:** Only for the first initiative, a distinct phase/setup (e.g., EDA → modeling), or productionizing notebook work into `src/` (`Builds on: <NN-name>`).
   - **Closeout & `context.md` sync check:** When starting `<(NN+1)-name>` while a prior spec is still `Status: approved` (or was reopened and never re-closed) or `specs/context.md` looks stale relative to existing specs/code, ask whether that prior initiative is finished so we can mark it `Status: done` and refresh `specs/context.md` in place.
   - **Bug fixes & anomalies (evidence first):** Before drafting a fix in `specs/<NN-name>.md`, trace the root cause using observed evidence (full traceback, `nb_summary.py`, `data/` profiling, or a quick read-only local Python probe)—never guess or patch symptoms. Record the confirmed root cause (`file:line` / observed data), minimal source fix, and one lightweight safeguard (inline `assert` for notebooks; one focused regression test for `src/`) in the spec; if 2–3 hypotheses fail or underlying data assumptions look broken, stop and surface the evidence to the user before drafting a fix.

2. **Close narrow gaps:**
   If 1–2 concrete details are still missing (e.g., scope boundary, acceptance bar, key parameters), clarify them before drafting. Answering scoping questions **never** counts as approval to code.

3. **Draft or update `specs/<NN-name>.md`:**
   Start from `assets/spec-template.md`, keep only the specialized block(s) that apply, and delete unused ones. Make the contract auditable:
   - **Clear goal & success bar:** Exact objective or hypothesis and how success is judged (baseline to beat, acceptance checks, or concrete deliverables) *before* coding.
   - **Explicit input/output & dependency contracts:** Inputs, expected outputs/artifacts, any new third-party packages to install via `uv add`, and applicable constraints (schema, row grain, join keys, write/idempotency behavior, or API request/response contracts).
   - **Ordered execution & risk checks:** Exact step sequence where order matters, calling out task-relevant invariants (leakage boundaries, split ordering, join fan-out, idempotency, train/serving parity).
   - **Pin failure modes & edge cases:** Under `## Failure Modes & Edge Cases`, list the top 3–5 ugly real-world inputs or conditions the happy path doesn't mention (e.g., empty partition, all-NaN column, duplicate join key, unseen category at scoring, single-class fold, malformed API input) paired with expected behavior and a lightweight check (`assert` or focused contract test).
   - **Tight scope, layout & defaults:** Concrete `Out of scope` boundaries, any justified exception to `AGENTS.md` layout, and any agent-chosen defaults recorded under `Assumed / proposed:` in `## Decisions & Open Questions`.
   - **Verifiable tasks:** Concrete `- [ ]` checkboxes under `## Tasks & Verification` naming target files/modules and checks.

4. **Self-review before handing off:**
   - Strip non-decisions (*"TBD"*, *"handle edge cases"*, *"appropriate validation"*, *"tune model"*)—either decide/propose concretely or tag `[OPEN]`.
   - Verify contracts, step order, failure modes, and `## Tasks & Verification` checkboxes match without contradiction.
   - *Optional fresh-eyes check (multi-file / complex specs only):* When a spec spans multiple files or components and a subagent tool is available, you may run one fast read-only subagent reading *only* the spec to flag places where an implementer would have to guess and a wrong guess would matter; fold answers in or add to `[OPEN]`.

## Red Flags — STOP

- Drafting a spec when the goal or approach is still open (should brainstorm first).
- Leaving non-decisions (*"TBD"*, *"handle edge cases"*, *"appropriate validation"*) in a draft spec.
- Proposing a bug fix without root-cause evidence from tracebacks, `nb_summary.py`, or `data/`.
- Treating scoping answers as `Status: approved` and jumping straight to `code`.

## Exit Gate

- Save new or revised specs as `Status: draft`.
- Share a concise summary, any `Assumed / proposed` calls, and a link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval), then **stop** until the user explicitly approves (at which point update `Status: draft` → `Status: approved`).
