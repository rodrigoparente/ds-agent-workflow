---
name: brainstorm
description: "Explore options, inspect relevant context/data/code, clarify key trade-offs, and compare 2–3 concrete approaches before writing a spec or code. Use whenever what to build or how to approach it is still open; skip only when a concrete direction is already chosen or editing an existing spec."
---

# Brainstorm

Think through open problems with real project context before committing to a spec or writing code.

## Process

1. **Inspect context:**
   Read relevant project material (`docs/research/`, `specs/context.md`, existing `specs/`, and relevant modules in `src/`, `pipelines/`, or `apps/`). Profile relevant inputs in `data/` via fast lightweight checks (schemas, grain, row counts, target distribution, date range, missingness, small samples—never dump large tables into context).
2. **Clarify key decisions (1–2 short rounds):**
   Ask focused structured questions (2–3 concrete options, recommended first), skipping anything already stated. Focus on genuine open choices:
   - Problem framing, target definition, and primary evaluation metric
   - Table grain, join keys, and deduplication rules
   - Split strategy and leakage boundaries (what must only fit on train)
   - Operational constraints (batch vs. streaming, idempotency, latency, serving parity)
3. **Compare 2–3 approaches:**
   Present concrete options starting with the **simplest baseline**, summarizing pros, cons, risks, and a clear recommendation.
4. **Deliver & stop (HARD GATE):**
   Write **no spec and no code** during `brainstorm` and **never auto-advance** to `spec`. Ask the user in plain text which direction they want to take and **stop**.
