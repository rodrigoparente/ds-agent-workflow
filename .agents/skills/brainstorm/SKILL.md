---
name: brainstorm
description: Explore a problem, inspect relevant data/code, grill key trade-offs, and compare 2–3 concrete approaches before writing a spec or code. Use for new initiatives, open-ended DS/MLE/DE design decisions, or whenever the user wants to think through options before committing to a spec. Skip for small, unambiguous edits to an existing spec.
---

# Brainstorm

Think through the problem with real data and codebase context before committing to a spec or writing code.

## Process

1. **Inspect ground truth first:**
   Read `specs/context.md` (if present), existing `specs/`, and relevant modules in `src/`, `pipelines/`, or `apps/`. Profile relevant inputs in `data/` via fast lightweight checks (schemas, grain, row counts, target distribution, date range, missingness, small samples—never dump huge raw tables into context).
2. **Grill the real decisions (1–2 short rounds):**
   Ask focused questions via your structured question tool (2–3 concrete options, recommended first), skipping anything already stated. Focus on genuine open choices:
   - Problem framing, target definition, and primary evaluation metric
   - Table grain, join keys, and deduplication rules
   - Split strategy and leakage boundaries (what must only fit on train)
   - Operational constraints (batch vs. streaming, idempotency, latency, serving parity)
3. **Compare 2–3 concrete approaches:**
   Present 2–3 options starting with the **simplest baseline**, summarizing pros, cons, risks, and a clear recommendation.
4. **Hard boundary:**
   Write **no code and no spec** during `brainstorm`. Ask the user in plain text which direction they want to take; move to `spec` only once they pick one.
