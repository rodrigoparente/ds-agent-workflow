---
name: spec
description: "Writes or revises a verifiable contract in specs/<NN-name>.md before any code is written. Use when a direction is already chosen and a task, experiment, pipeline, app change, or bug fix needs a spec, or when an existing spec needs to be extended or revised."
---

# Spec

Turn a chosen direction into a clear, verifiable contract so implementation stays focused and predictable.

## Precondition

A concrete direction is chosen, or an existing spec is being extended or revised. If *what* to build or *how* is still open, stop and suggest `brainstorm` instead of guessing the design.

## Process

1. **Inspect context and choose extend vs. new.** Read `specs/context.md`, existing `specs/`, relevant outputs (e.g., `nb_summary.py`, `data/` logs), and do light `data/` checks.
   - **Extend `<NN-name>` in place** for follow-ups, contract or parameter changes, and substantive fixes after `done`. Edit the affected sections directly (no changelog), reset the status to `Status: draft`, add new `- [ ]` tasks, and uncheck affected tasks and both `**Verification:**` boxes.
   - **Start `<(NN+1)-name>`** only for the first initiative, a distinct phase (e.g., EDA → modeling), or moving notebook work into `src/` (`Builds on: <NN-name>`).
   - **Closeout check.** Before starting `<(NN+1)-name>`, if a prior `approved` spec is still open or `specs/context.md` looks stale, ask whether to close it out (per `AGENTS.md`). If a prior `draft` was abandoned, ask whether to delete or keep it.
   - **Bug fixes: evidence first.** Find the root cause before drafting a fix, using full tracebacks, `nb_summary.py`, `data/` checks, or a read-only Python probe; patching symptoms wastes the approval round. Record in the spec the confirmed root cause (`file:line` or observed data), the minimal fix, and one safeguard (an inline `assert` for notebooks, one regression test for `src/`). If 2-3 hypotheses fail or core data assumptions look broken, stop and share the evidence first. (Clear bugs against an active `approved` spec and tiny non-contract tweaks skip this and go to `code`.)

2. **Close small gaps.** If 1-2 concrete details are missing (e.g., scope boundary, acceptance bar, key parameters), ask before drafting. Answers to scoping questions are never approval to code.

3. **Draft or update `specs/<NN-name>.md`** from `assets/spec-template.md`:
   - Keep only the specialized blocks that apply; delete the rest.
   - Pin the top 3-5 failure modes in `## Failure Modes & Edge Cases`, each with expected behavior and a light check (`assert` or focused test).
   - Record layout exceptions from `AGENTS.md`, and your own proposed defaults under `Assumed / proposed:` in `## Decisions & Open Questions`.
   - Make `## Tasks & Verification` checkboxes concrete: target files or modules and the check.

4. **Self-review.**
   - Replace vague placeholders (e.g., "TBD", "handle edge cases", "appropriate validation", "tune model") with concrete choices, or mark them `[OPEN]`.
   - Check that contracts, step order, failure modes, and tasks don't contradict each other.
   - For multi-file or complex specs, optionally run one read-only subagent that reads *only* the spec and flags places where an implementer would have to guess. Fold fixes in or add them as `[OPEN]`.

## Red Flags

- Drafting a spec while the goal or approach is still open.
- Vague placeholders left in a draft.
- A bug-fix proposal without root-cause evidence.
- Treating scoping answers as `Status: approved`.

## Exit Gate

Save the spec as `Status: draft`. Share in plain text a short summary, any `Assumed / proposed` calls, and the path to `specs/<NN-name>.md`. If this spec is the first phase of a larger multi-phase plan and `specs/context.md` does not yet capture the roadmap and shared decisions, also offer to save them to `specs/context.md` (write it only if confirmed). Stop until the user explicitly approves.
