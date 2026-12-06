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
   - **Extend `<NN-name>` in place** (e.g., follow-ups, contract/parameter changes, or fixes after `done`): Edit affected sections directly—never append a changelog—reset `Status: approved` or `Status: done` back to `Status: draft`, add new `- [ ]` tasks, and uncheck affected tasks plus both `**Verification:**` checkboxes (`- [ ]`). For bug fixes, note the root cause and safeguard under `## Failure Modes & Edge Cases` or `## Decisions & Open Questions`. (Clear bugs violating an approved spec go straight to `code`.)
   - **Start `<(NN+1)-name>`:** Use a new spec only for the first initiative, a distinct phase (e.g., EDA → modeling), or moving notebook work into `src/` (`Builds on: <NN-name>`).
   - **Closeout check:** Before starting `<(NN+1)-name>`, if a prior `approved` spec is still open or `specs/context.md` looks stale, ask whether to close it out (per the `AGENTS.md` closeout checklist: verify observed outputs, check off `- [x] End-to-end run (user)`, set `Status: done`, and refresh `specs/context.md` in place); if a prior `draft` spec was abandoned, ask whether to delete or keep it.
   - **Bug fixes & anomalies (evidence first):** Trace the root cause before drafting a fix—use full tracebacks, `nb_summary.py`, `data/` checks, or a quick read-only Python probe. Never guess or patch symptoms. Record three things in the spec: the confirmed root cause (`file:line` or observed data), the minimal fix, and one small safeguard (an inline `assert` for notebooks, or one regression test for `src/`). If 2–3 hypotheses fail or core data assumptions look broken, stop and share the evidence before drafting a fix.

2. **Close small gaps:**
   If 1–2 concrete details are still missing (e.g., scope boundary, acceptance bar, key parameters), ask before drafting. Answers to scoping questions **never** count as approval to code.

3. **Draft or update `specs/<NN-name>.md`:**
   Fill in `assets/spec-template.md` so the contract is concrete and verifiable before coding:
   - Keep only the specialized block(s) that apply and delete the rest.
   - Pin the top 3–5 failure modes in `## Failure Modes & Edge Cases` with expected behavior and a lightweight check (`assert` or focused test).
   - Record any layout exceptions from `AGENTS.md` and any agent-proposed defaults under `Assumed / proposed:` in `## Decisions & Open Questions`.
   - Keep `## Tasks & Verification` checkboxes concrete, naming target files/modules and checks.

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
- Share a short summary, any `Assumed / proposed` calls, and a link to `specs/<NN-name>.md` in **plain text** (no question dialog for approval). Then **stop** until the user explicitly approves (at which point flip `Status: draft` → `Status: approved`, and only move to `code` if the user also asks to implement with no `[OPEN]` items or edits remaining).
