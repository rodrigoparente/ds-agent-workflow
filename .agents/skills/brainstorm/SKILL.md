---
name: brainstorm
description: "Guides interactive discovery before a direction is chosen: clarifies the goal, constraints, data, and trade-offs, compares 2-3 options, and maps multi-spec roadmaps when work spans multiple phases or components. Use when exploring a problem, planning a multi-step pipeline or project, zooming into a planned spec, comparing approaches, or deciding what and how to build."
---

# Brainstorm

Act as a discovery partner for DS, MLE, and DE work. Clarify the *why* and real constraints before choosing what to build—whether scoping a single spec (standalone or zoomed in from `specs/context.md`'s `## Roadmap`) or mapping a multi-spec initiative.

## Process

1. **Ground in context and size the work.** Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant `src/` code, and run a light check on `data/` (e.g., schemas, row counts, missing values, distributions, small samples). Bring those facts into the conversation instead of asking what the repo or data already answers.
   - **Single-spec vs. multi-spec:** Treat the task as **single-spec** when one independently verifiable spec covers it (including when zooming into one item from `specs/context.md`'s `## Roadmap`, honoring `Key Decisions` and upstream outputs). Treat it as **multi-spec** when it spans distinct phases separated by a run/decision gate (e.g., EDA → modeling → serving) or separate pipeline/app components with their own contracts. If borderline, ask in one line whether to keep it as one spec or map a multi-spec roadmap first.

2. **Explore through multi-turn dialogue.**
   - Start with 1–2 short **open** questions (no preset menus until the *why* is clear); say briefly how the answer changes what gets built. Switch to concise options (recommended first) once choices are concrete.
   - After each reply, re-check `data/` or code if needed, recap what is settled vs. open, and label any default you propose.
   - Cover as relevant:
     - **Goal & failure signs:** decision served, "good enough" baseline, and silent failures (e.g., leakage-driven lift, features unavailable at scoring time).
     - **Evaluation & trade-offs:** metrics, error costs, data-quality checks, or latency/cost limits.
     - **Data & traps:** input shape, row grain, joins, leakage, sampling/label bias, schema drift, edge cases.
     - **Scope & operations:** simplest starting point, runtime target (e.g., notebook, batch job, Streamlit/FastAPI), and what is out of scope.
   - Push back on hidden assumptions, premature complexity, and mismatched metrics—and on over-specifying later phases before earlier runs reveal the data or results.

3. **Converge.** When ready (or asked to wrap up), compare 2–3 options starting with the simplest workable one (core idea, assumptions, pros/cons, main risks, relative effort) and recommend one with reasons.
   - **If multi-spec**, also propose the **spec roadmap** for the recommended option:
     - Ordered specs using descriptive slugs (e.g., `data-audit`, `baseline-model`, `scoring-pipeline`—`spec` assigns `NN` when drafted), each one independently verifiable with a clear goal and output/handoff.
     - **Project-wide invariants** every spec must follow (e.g., target definition, split/leakage boundary, primary metric, shared schemas) for `Key Decisions`.
     - **Dependencies and uncertainty:** mark later specs as *provisional* when their design depends on running an earlier spec, and name which unblocked spec to tackle first (noting whether it's ready for `spec` directly or deserves a focused `brainstorm` once upstream outputs exist).

## Handoff

Write no numbered spec, no separate plan file, and no code, and never suggest jumping straight to code.

- **Multi-spec roadmap settled:** Offer to write or update `specs/context.md` (overview, architecture, `Key Decisions`, and `## Roadmap`) from `.agents/skills/spec/assets/context-template.md`—write in place only when confirmed, preserving existing facts—then stop, naming the first unblocked spec to pick up next (via `spec` or focused `brainstorm`).
- **Single spec settled:** Ask whether to keep exploring, adjust an option, or move to `spec`. Only offer to write or update `specs/context.md` if it doesn't exist yet or the discussion changed project-wide facts (`Goal`, `Data`, `Architecture`, `Key Decisions`, or `Roadmap`)—write only when confirmed—then stop.
