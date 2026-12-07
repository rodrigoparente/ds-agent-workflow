---
name: spec
description: "Writes or revises a verifiable contract in specs/<NN-name>.md before coding. Use when a direction is chosen and a task, experiment, pipeline, app change, or contract change needs a spec, or when extending an existing spec."
---

# Spec

Turn a chosen direction into a clear, verifiable contract in `specs/<NN-name>.md`. If *what* to build or *how* is still open, stop and suggest `brainstorm`.

## Process

1. **Inspect context and pick extend vs. new.** Read `specs/context.md`, existing `specs/`, and relevant outputs (e.g., `nb_summary.py`, `data/` logs), and do light `data/` checks.
   - **Extend `<NN-name>` in place** for follow-ups or contract/parameter changes: edit the affected sections directly (no changelog), reset `Status: draft`, and add or uncheck affected `- [ ]` tasks.
   - **Start `<(NN+1)-name>`** for a new initiative, a distinct phase (e.g., EDA → modeling), or moving notebook work into `src/` (`Builds on: <NN-name>`). If a prior `approved` spec looks finished, ask whether to close it out.
   - If the spec change comes from a bug or anomaly, find the root cause first (tracebacks, `nb_summary.py`, `data/` checks, or a read-only probe) and record the confirmed cause, fix, and safeguard (`assert` or regression test).

2. **Close small gaps.** If 1–2 concrete details are missing (e.g., scope boundary, acceptance bar, key parameters), ask before drafting.

3. **Draft `specs/<NN-name>.md`** from `assets/spec-template.md`:
   - Keep only the specialized blocks that apply; delete the rest.
   - Pin the top 3–5 failure modes in `## Failure Modes & Edge Cases` with expected behavior and a light check (`assert` or focused test).
   - Record layout exceptions and any defaults you proposed under `Proposed defaults:` in `## Decisions & Open Questions`.
   - Replace vague placeholders (e.g., `"TBD"`, `"handle edge cases"`, `"appropriate validation"`, `"tune model"`) with concrete choices or `[OPEN]` items.

4. **Self-check.** Confirm contracts, step order, failure modes, and tasks agree with no contradictions. For complex multi-file specs, optionally run one read-only subagent that reads only the spec and flags ambiguities.

## Handoff

Save the spec as `Status: draft`. Share a short summary, any `Proposed defaults`, and the path to `specs/<NN-name>.md`. If this is the first phase of a multi-phase plan and `specs/context.md` doesn't yet have the roadmap and shared decisions, also offer to save them to `specs/context.md` (write only if confirmed). Stop and wait for explicit approval.
