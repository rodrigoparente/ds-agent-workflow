---
name: spec
description: "Use when a concrete direction is chosen and a task, experiment, pipeline, app change, or bug fix needs a spec—or an existing spec needs to be extended or revised—before editing code."
---

# Spec

Turns a chosen direction into a clear, verifiable contract (`specs/<NN-name>.md`) so implementation stays focused and predictable.

## Precondition

- A concrete direction is already chosen (or an existing spec is being extended or revised). If *what* to build or *how* to approach it is still open, stop and suggest `brainstorm` first instead of guessing the design.

## Process

1. **Inspect context & choose extend vs. new:**
   Read `specs/context.md` (if present), existing `specs/`, relevant outputs (e.g., `nb_summary.py` or `data/` logs), and lightweight `data/` checks.
   - **Extend `<NN-name>` in place** (follow-ups, contract/parameter changes, or fixes after `done`): Edit affected sections directly so the spec stays a compact snapshot of the current plan—never append a changelog. Add only new `- [ ]` tasks. For bug fixes, note the root cause and safeguard under `## Failure Modes & Edge Cases` or `## Decisions & Open Questions`, and set `Status: done` back to `Status: draft`. Clear bugs that violate an approved spec go straight to `code`.
   - **Start `<(NN+1)-name>`:** Use a new spec only for the first initiative, a distinct phase (e.g., EDA → modeling), or moving notebook work into `src/` (`Builds on: <NN-name>`).
   - **Closeout & `context.md` check:** Before starting `<(NN+1)-name>`, if a prior spec is still `Status: approved` (or was reopened) or `specs/context.md` looks stale, ask whether that prior work is done so we can mark it `Status: done` and refresh `specs/context.md` in place.
   - **Bug fixes & anomalies (evidence first):** Trace the root cause before drafting a fix—use full tracebacks, `nb_summary.py`, `data/` checks, or a quick read-only Python probe. Never guess or patch symptoms. Record three things in the spec: the confirmed root cause (`file:line` or observed data), the minimal fix, and one small safeguard (an inline `assert` for notebooks, or one regression test for `src/`). If 2–3 hypotheses fail or core data assumptions look broken, stop and share the evidence before drafting a fix.

2. **Close small gaps:**
   If 1–2 concrete details are still missing (e.g., scope boundary, acceptance bar, key parameters), ask before drafting. Answers to scoping questions **never** count as approval to code.

3. **Draft or update `specs/<NN-name>.md`:**
   Start from `assets/spec-template.md`, keep only the specialized block(s) that apply, and delete the rest. Make the contract clear and testable:
   - **Goal & success bar:** Exact objective or hypothesis and how success is judged (e.g., baseline to beat, checks, or deliverables) *before* coding.
   - **Inputs, outputs & packages:** Inputs, expected outputs/artifacts, any new third-party packages to install via `uv add`, and key rules (e.g., schema, row grain, join keys, write/idempotency behavior, or API format).
   - **Step order & invariants:** Exact step sequence where order matters, plus rules that must hold (e.g., leakage boundaries, split order, join fan-out, idempotent writes, train/serving parity).
   - **Failure modes & edge cases:** Under `## Failure Modes & Edge Cases`, list the top 3–5 bad real-world inputs or conditions (e.g., empty partition, all-NaN column, duplicate join key, unseen category at scoring, single-class fold, malformed API input), the expected behavior, and a lightweight check (`assert` or focused test).
   - **Scope, layout & defaults:** Clear `Out of scope` boundaries, any justified exception to the `AGENTS.md` layout, and any defaults you proposed under `Assumed / proposed:` in `## Decisions & Open Questions`.
   - **Verifiable tasks:** Concrete `- [ ]` items under `## Tasks & Verification` naming target files/modules and checks.

4. **Self-review before handing off:**
   - Replace vague placeholders (e.g., *"TBD"*, *"handle edge cases"*, *"appropriate validation"*, *"tune model"*) with concrete choices or mark them `[OPEN]`.
   - Check that contracts, step order, failure modes, and `## Tasks & Verification` agree with no contradictions.
   - *Optional fresh-eyes review (multi-file or complex specs only):* If a read-only subagent tool is available, you can run one fast subagent reading *only* the spec to flag places where an implementer would have to guess and a wrong guess would matter. Fold fixes in or add them to `[OPEN]`.

## Red Flags — STOP

- Drafting a spec when the goal or approach is still open (brainstorm first).
- Leaving vague placeholders (e.g., *"TBD"*, *"handle edge cases"*, *"appropriate validation"*) in a draft spec.
- Proposing a bug fix without root-cause evidence from tracebacks, `nb_summary.py`, or `data/`.
- Treating scoping answers as `Status: approved` and jumping straight to `code`.

## Exit Gate

- Save new or revised specs as `Status: draft`.
- Share a short summary, any `Assumed / proposed` calls, and a link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval). Then **stop** until the user explicitly approves (at which point update `Status: draft` → `Status: approved`).
