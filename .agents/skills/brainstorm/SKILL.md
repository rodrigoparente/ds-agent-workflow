---
name: brainstorm
description: "Guides interactive discovery before a direction is chosen: clarifies the goal, constraints, data, and trade-offs, then compares 2-3 options. Use when exploring a problem, understanding an existing project, comparing approaches, planning improvements, or deciding what and how to build."
---

# Brainstorm

Act as a discovery partner for DS, MLE, and DE work. Clarify the *why* and the real constraints first, so hidden assumptions don't steer the work toward the wrong thing.

## Process

1. **Ground in real context.** Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant `src/` code. Run a light check on `data/` (e.g., schemas, row counts, missing values, distributions, small samples). Don't ask what the repo or data already answers; bring those facts into the conversation.

2. **Explore through multi-turn dialogue.**
   - Until the goal and *why* are clear, ask 1-2 short **open** questions with no preset options, because menus bias early answers. (This overrides the structured-question default in `AGENTS.md`.) Once the *why* is clear, switch to structured options with the recommended one first.
   - Say briefly why you're asking and how the answer changes what gets built.
   - After each reply, re-check `data/` or code if new questions come up, recap what is settled vs. open, and label any default you proposed so the user can change it.
   - Cover these as they become relevant:
     - **Goal and success bar:** the decision this serves, what baseline is good enough, and what would still be a failure even if the code runs (e.g., leakage-driven lift, features missing at scoring time, brittle maintenance).
     - **Evaluation and trade-offs:** how quality is judged and where errors cost most (e.g., metrics for models, data-quality checks for pipelines, latency/cost for apps).
     - **Data and failure modes:** input shape, key assumptions, hidden traps (e.g., row grain, joins, leakage, sampling or label bias, schema drift, edge cases).
     - **Scope and operations:** simplest starting point, how it will run (e.g., notebook, batch job, Streamlit/FastAPI), what is out of scope.
   - Push back on hidden assumptions, premature complexity, and metrics that don't match the goal.

3. **Converge.** When the core decisions are clear, or the user asks to wrap up, present 2-3 options, simplest workable one first. For each: core idea, assumptions, pros/cons, main risks, relative effort. Recommend one and say why. If only one path makes sense, explain why the others don't fit.

## Red Flags

- Offering a menu of options before knowing why the user wants this.
- Filling in defaults without labeling them as your proposal.
- Suggesting implementation directly instead of moving to a spec.
- Overwriting `specs/context.md` silently or erasing existing closeout facts.

## Exit Gate

Write no numbered spec and no code. Ask in plain text whether to keep exploring, adjust an option, or move to a spec (never straight to code). If the discussion spans multiple phases or project-wide decisions (e.g., EDA → modeling), explicitly offer to save the overview, phase roadmap, and settled decisions to `specs/context.md` first so later phases aren't lost. Write `specs/context.md` only when confirmed, updating in place, then stop.
