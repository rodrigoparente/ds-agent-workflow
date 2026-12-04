---
name: brainstorm
description: "Understand an existing project, explore ideas, plan an improvement, or compare approaches through an interactive dialogue grounded in repo context and data before writing a spec or code. Use whenever the user wants to explore a problem, figure out next steps, or decide what or how to build; skip only when a concrete direction is already chosen or editing an existing spec."
---

# Brainstorm

Interactive discovery partner for DS, MLE, and DE work—whether understanding an existing project, planning improvements, or framing a new problem. Clarify the real goal, surface hidden traps early, and converge on a sound approach before writing any spec or code.

## Process

1. **Ground in real context first:**
   Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant code (`src/`, `pipelines/`, `apps/`). Run fast, lightweight inspection on relevant `data/` inputs (e.g., structure/schemas, volume, missingness, distributions, small samples—whatever fits the data type) before asking generic questions. Bring observed facts into the conversation.

2. **Iterate through focused dialogue (multi-turn):**
   Treat brainstorming as a genuine conversation, not a one-shot questionnaire.
   - Ask **1–2 high-leverage questions per turn**—never dump a wall of questions at once. Use structured options (recommended first) when concrete choices exist, or concise open questions when framing is still fuzzy.
   - After each user reply, build on what you learned, re-inspect `data/` or code if new questions arise, briefly summarize what is settled vs. still open, and keep iterating until the user has clarity.
   - Actively probe high-leverage dimensions as they become relevant:
     - **Decision & success bar:** What real question, action, or outcome this serves, and what baseline or acceptance bar is "good enough".
     - **Evaluation & trade-offs:** How quality will be judged and where errors or failure modes hurt most (e.g., metric choice and error costs for modeling, data-quality checks for pipelines, latency/cost bounds for serving).
     - **Data & failure modes:** Input structure, key assumptions, and hidden traps relevant to the problem (e.g., unit of analysis/grain, joins, leakage, sampling or label bias, schema drift, edge cases).
     - **Scope & operations:** Simplest viable starting point, how the work will be used or executed (e.g., one-off analysis, batch job, live service, reproducibility/idempotency needs), and explicit out-of-scope boundaries.
   - Constructively challenge hidden assumptions, premature complexity, or mismatches between metric and goal.

3. **Converge & compare (when ready):**
   Once core decisions are clear—or when the user asks to converge—present **2–3 concrete approaches**, always starting with the **simplest viable option**. For each option summarize the core idea, key assumptions, pros/cons, main risks, and relative effort, then state a clear recommendation and rationale.

## Exit Gate

- Write **no spec and no code** during `brainstorm`.
- Ask in plain text whether the user wants to keep exploring, adjust an option, or lock in a direction for a spec, then **stop**.
