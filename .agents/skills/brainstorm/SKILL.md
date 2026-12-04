---
name: brainstorm
description: "Run an interactive, multi-turn discovery dialogue grounded in project context and data before committing to a spec or code. Use whenever what to build or how to approach it is still open; skip when a concrete direction is already chosen or editing an existing spec."
---

# Brainstorm

Interactive discovery partner for open DS, MLE, and DE problems. Clarify the real decision, surface hidden traps early, and converge on a sound approach before writing any spec or code.

## Process

1. **Ground in real context first:**
   Read `specs/context.md`, existing `specs/`, `docs/research/`, and relevant code (`src/`, `pipelines/`, `apps/`). Run fast, lightweight profiling on relevant `data/` inputs (schemas, grain, row counts, date range, target balance, missingness, sample rows) before asking generic questions. Bring observed facts into the conversation.

2. **Iterate through focused dialogue (multi-turn):**
   Treat brainstorming as a genuine conversation, not a one-shot questionnaire.
   - Ask **1–2 high-leverage questions per turn**—never dump a wall of questions at once. Use structured options (recommended first) when concrete choices exist, or concise open questions when framing is still fuzzy.
   - After each user reply, build on what you learned, re-inspect `data/` or code if new questions arise, briefly summarize what is settled vs. still open, and keep iterating until the user has clarity.
   - Actively probe high-leverage dimensions as they become relevant:
     - **Decision & success bar:** What real action or decision changes, and what baseline or threshold is "good enough"?
     - **Target & error costs:** Exact target definition, primary metric, and asymmetry between false positives and false negatives.
     - **Data & traps:** Table grain (`1 row = ?`), join keys/cardinality, deduplication rules, label delay, survivorship bias, and leakage boundaries.
     - **Simplicity & operations:** Simplest viable baseline, batch vs. streaming, latency, idempotency, serving parity, and explicit out-of-scope boundaries.
   - Constructively challenge hidden assumptions, premature complexity, or mismatches between metric and goal.

3. **Converge & compare (when ready):**
   Once core decisions are clear—or when the user asks to converge—present **2–3 concrete approaches**, always starting with the **simplest viable baseline**. For each option summarize the core idea, key assumptions, pros/cons, main risks, and relative effort, then state a clear recommendation and rationale.

## Exit Gate

- Write **no spec and no code** during `brainstorm`.
- Ask in plain text whether the user wants to keep exploring, adjust an option, or lock in a direction for a spec, then **stop**.
