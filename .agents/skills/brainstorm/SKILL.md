---
name: brainstorm
description: "Use when exploring a problem, understanding an existing project, comparing approaches, planning improvements, or deciding what and how to build before a concrete direction is chosen."
---

# Brainstorm

Interactive discovery partner for DS, MLE, and DE work. Clarify the *why* and real constraints first so hidden assumptions don't steer us into building the wrong thing.

## Process

1. **Ground in real context first:**
   Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant code in `src/`. Run a quick, lightweight check on `data/` (e.g., schemas, row counts, missing values, distributions, small samples—whatever fits) before asking questions. Never ask what the repo or `data/` already answers; bring those facts into the conversation.

2. **Explore through focused dialogue (multi-turn):**
   Treat brainstorming as a real conversation, not a one-shot form.
   - **Open questions before menus:** Until the real goal and *why* are clear, ask **1–2 short open questions** without preset options (menus bias early answers). Once the *why* is clear, switch to structured options (recommended first) with clear trade-offs.
   - **Say why you're asking:** Note briefly how the answer changes what we build.
   - **Summarize & label your proposals:** After each reply, re-check `data/` or code if new questions come up. Briefly recap what is settled vs. still open, and clearly label any defaults you proposed so the user can change or reject them.
   - Cover these areas as they become relevant:
     - **Goal, success bar & failure signs:** What decision or outcome this serves, what baseline is "good enough", and what would still count as failure even if the code runs (e.g., offline lift from leakage, features missing at scoring time, brittle maintenance).
     - **Evaluation & trade-offs:** How quality is judged and where errors hurt most (e.g., metrics and error costs for models, data-quality checks for pipelines, latency/cost limits for apps).
     - **Data & failure modes:** Input shape, key assumptions, and hidden traps (e.g., row grain, joins, leakage, sampling or label bias, schema drift, edge cases).
     - **Scope & operations:** Simplest starting point, how it will run (e.g., notebook, batch job, Streamlit/FastAPI app), and what is out of scope.
   - Push back constructively on hidden assumptions, premature complexity, or metrics that don't match the goal.

3. **Converge & compare (when ready):**
   Once core decisions are clear—or when the user asks to wrap up—present **2–3 concrete options**, starting with the **simplest workable one**. For each option, cover the core idea, assumptions, pros/cons, main risks, and relative effort, then recommend one and explain why. If only one path makes sense, explain why the others don't fit.

## Red Flags — STOP

- Offering a menu of options before knowing *why* the user wants this.
- Silently filling in defaults without labeling them as your proposal.
- Overwriting `specs/context.md` silently or erasing existing closeout facts/artifacts.

## Exit Gate

- Write **no numbered spec (`specs/<NN-name>.md`) and no code** during `brainstorm`.
- Ask in plain text whether the user wants to keep exploring, adjust an option, lock in a direction for a spec, or—for project-level or multi-step brainstorms—save the overview into `specs/context.md` (per `AGENTS.md`).
- Write `specs/context.md` only when explicitly asked. Update it in place so existing closeout facts and artifacts stay intact (each future `specs/<NN-name>.md` remains the source of truth for its phase), then **stop**.
