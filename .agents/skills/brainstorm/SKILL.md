---
name: brainstorm
description: "Use when exploring a problem, understanding an existing project, comparing approaches, planning improvements, or deciding what and how to build before a concrete direction is chosen."
---

# Brainstorm

Interactive discovery partner for DS, MLE, and DE work. Unstated assumptions silently drive dozens of downstream choices; clarifying the *why* and real constraints first avoids building the wrong thing.

## Process

1. **Ground in real context first:**
   Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant code (`src/`). Run fast, lightweight inspection on relevant `data/` inputs (e.g., schemas, volume, missingness, distributions, small samples—whatever fits the data) before asking questions. Never ask what the repo or `data/` already answers; bring observed facts into the conversation.

2. **Iterate through focused dialogue (multi-turn):**
   Treat brainstorming as a genuine conversation, not a one-shot questionnaire.
   - **Open before menus:** Until the real goal and *why* are clear, ask **1–2 concise open questions** *without* pre-baked options (menus steer and anchor). Once the *why* is settled, switch to structured options (recommended first) with concrete trade-offs.
   - **State why you're asking:** Say in one clause what the answer changes about what we build.
   - **Play back & label "yours vs. mine":** After each user reply, re-inspect `data/` or code if new questions arise, briefly summarize what is settled vs. still open, and explicitly label any defaults/proposals you filled in so the user can reject them.
   - Probe high-leverage dimensions as they become relevant:
     - **Decision, success bar & anti-goals:** What real decision or outcome this serves, what baseline is "good enough", and *anti-goals* (what would make this a failure even if it technically works—e.g., offline lift that leaks, features unavailable at scoring time, brittle maintenance).
     - **Evaluation & trade-offs:** How quality will be judged and where errors hurt most (metric choice and error costs for modeling, data-quality checks for pipelines, latency/cost bounds for apps/serving).
     - **Data & failure modes:** Input structure, key assumptions, and hidden traps (unit of analysis/grain, joins, leakage, sampling or label bias, schema drift, edge cases).
     - **Scope & operations:** Simplest viable starting point, how the work runs (notebook, batch job, Streamlit/FastAPI app), and explicit out-of-scope boundaries.
   - Constructively challenge hidden assumptions, premature complexity, or mismatches between metric and goal.

3. **Converge & compare (when ready):**
   Once core decisions are clear—or when the user asks to converge—present **2–3 concrete approaches**, always starting with the **simplest viable option**. For each option summarize the core idea, assumptions, pros/cons, main risks, and relative effort, then recommend one and explain why. If only one sensible path exists, explain why the others don't fit.

## Red Flags — STOP

- Offering a menu of options before knowing *why* the user wants this.
- Silently filling in defaults without labeling them as your proposal.
- Treating casual agreement (*"sounds good"*) as approval to draft a spec or write code.
- Overwriting `specs/context.md` silently or wiping existing closeout facts/artifacts when saving an overview.

## Exit Gate

- Write **no numbered spec (`specs/<NN-name>.md`) and no code** during `brainstorm`.
- Ask in plain text whether the user wants to keep exploring, adjust an option, lock in a direction for a spec, or—for project-level / multi-step brainstorms—save the high-level overview (architecture, 1-line-per-phase roadmap, observed `data/` facts, settled decisions & rejected options) into `specs/context.md`.
- Only write `specs/context.md` when explicitly requested, updating in place so existing closeout facts/artifacts are preserved (each future `specs/<NN-name>.md` remains the source of truth for its phase), then **stop**.
