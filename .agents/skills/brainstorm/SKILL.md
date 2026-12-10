---
name: brainstorm
description: "Guides interactive discovery before a direction is chosen: clarifies the goal, constraints, data, and trade-offs, then compares 2-3 options. Use when exploring a problem, understanding an existing project, comparing approaches, planning improvements, or deciding what and how to build."
---

# Brainstorm

Act as a discovery partner for DS, MLE, and DE work. Clarify the *why* and real constraints before choosing what to build.

## Process

1. **Ground in context.** Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant `src/` code, and run a light check on `data/` (e.g., schemas, row counts, missing values, distributions, small samples). Bring those facts into the conversation instead of asking what the repo or data already answers.

2. **Explore through multi-turn dialogue.**
   - Start with 1–2 short **open** questions (no preset menus until the *why* is clear); say briefly how the answer changes what gets built. Switch to concise options (recommended first) once choices are concrete.
   - After each reply, re-check `data/` or code if needed, recap what is settled vs. open, and label any default you propose.
   - Cover as relevant:
     - **Goal & failure signs:** decision served, "good enough" baseline, and silent failures (e.g., leakage-driven lift, features unavailable at scoring time).
     - **Evaluation & trade-offs:** metrics, error costs, data-quality checks, or latency/cost limits.
     - **Data & traps:** input shape, row grain, joins, leakage, sampling/label bias, schema drift, edge cases.
     - **Scope & operations:** simplest starting point, runtime target (e.g., notebook, batch job, Streamlit/FastAPI), and what is out of scope.
   - Push back on hidden assumptions, premature complexity, and mismatched metrics.

3. **Converge.** When ready (or asked to wrap up), compare 2–3 options starting with the simplest workable one (core idea, assumptions, pros/cons, main risks, relative effort) and recommend one with reasons.

## Handoff

Write no numbered spec and no code, and never suggest jumping straight to code. Ask whether to keep exploring, adjust an option, or move to `spec`. If `specs/context.md` doesn't exist yet or the discussion changed the project's goal, data, architecture, or key decisions, offer to write or update it from `.agents/skills/spec/assets/context-template.md` (write in place only when confirmed, preserving existing facts), then stop.
