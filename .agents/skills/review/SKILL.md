---
name: review
description: "Use when asked to review code, notebooks, diffs, or PRs for bugs, data/ML risks, or spec drift, or when evaluating external/PR review comments before implementing changes."
---

# Review

Read-only audit and feedback triage tailored to DS, DE, and MLE work (no SWE test-bloat or ceremony).

## Mode A: Auditing Changes (diff, notebook, module, or PR)

1. **Assemble clean scope:**
   Read governing `specs/<NN-name>.md` (and `specs/context.md` if present) plus target files or `git diff`. If a read-only subagent tool is available and you authored these changes in this session, dispatch one fresh read-only reviewer subagent with *only* the spec, target paths, and diff (never session history). Otherwise run a deliberate clean-slate pass and label output `self-review`.

2. **Audit for DS/DE/MLE reality:**
   - *Spec & silent edge cases:* Contracts, step order, pinned `## Failure Modes & Edge Cases`, plus realistic data/user inputs the spec didn't explicitly name.
   - *DS/DE/MLE traps:* Leakage, join fan-out/grain drift, silent NaN/row drops, non-idempotent writes, train/serving skew, non-`ROOT` paths, silent `except Exception: pass`, missing `# # %pip`/`pyproject.toml` deps.
   - *Simplicity & YAGNI:* Flag premature abstractions, dead code, **and unnecessary test bloat** (notebooks use inline `assert`s, not unit tests; `src/`/`pipelines/`/`apps/` need only focused contract/smoke tests).
   - *Test honesty (only when `tests/` exist):* Expected values derived independently by hand (not computed with the transform under test) and asserting real behavior rather than mocks.

3. **Present findings (in this order):**
   - **Strengths:** 1–3 specific `file:line` observations.
   - **Issues:** Graded `Critical` (wrong results, leakage, data corruption, crash) / `Important` (broken contract, missing key invariant, real edge-case bug) / `Minor` (clarity/cleanup), each with `file:line`, impact, and minimal fix.
   - **Declined to judge / unverified:** Items outside scope or needing user execution so nothing is dropped silently.
   - **Verdict:** `Ready` | `Ready after fixes` | `Needs rethink` (1–2 sentences).

## Mode B: Receiving External / PR Feedback

- Read all comments first; skip performative agreement.
- Verify each suggestion against code, `specs/<NN-name>.md`, and `data/` before accepting; push back with technical reasoning on inaccuracies, missing context, or SWE over-engineering / YAGNI.
- Clarify ambiguous items before proposing any fix.

## Red Flags — STOP

- Saying "looks good" without reading the full diff and governing spec.
- Demanding SWE ceremony or unit-test bloat on notebooks or simple scripts.
- Editing code/specs during `review`, or blindly agreeing with unverified feedback.

## Exit Gate

- Write **no code and no spec edits** during `review`.
- Present the graded audit (or verified feedback triage) in plain text and ask which findings—if any—the user wants to address (via `spec` extend → `code`), then **stop**.
