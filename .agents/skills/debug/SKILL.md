---
name: debug
description: "Use when encountering a traceback, failing check, unexpected metric, data anomaly, join fan-out, leakage suspicion, schema mismatch, or broken pipeline/app output before proposing any fix."
---

# Debug

Read-only root-cause investigation for DS, MLE, and DE failures. **Iron Law: NO FIX PROPOSALS OR SPEC EDITS WITHOUT ROOT-CAUSE EVIDENCE FIRST.**

## Process

1. **Capture the exact failure:**
   Read complete tracebacks, `nb_summary.py` output (`notebooks/<NN-name>.ipynb`), `data/` logs, recent `git diff`/`git log`, and the governing `specs/<NN-name>.md`.

2. **Trace data & boundary flow:**
   Follow bad values or broken behavior backward to where they originate:
   - *Data & pipelines:* schemas, dtypes, nulls, row counts, duplicate keys / join fan-out, filter drops, date/timezone bounds, `ROOT`-anchored I/O paths.
   - *Modeling:* split ordering, fit-before-split leakage, label alignment, target distribution, seeds, train/serving feature parity.
   - *Simple apps (`apps/` — Streamlit/FastAPI):* request/response payloads, serialization types, state/caching, config/path resolution.

3. **Test one hypothesis at a time:**
   State `"Hypothesis: X causes Y because Z"` and check it using allowed read-only inspection (lightweight `data/` profiling, code trace, or tiny synthetic check—never run project entrypoints or edit files).
   - **3-strikes stop:** If 3 hypotheses fail or clues point to a structural/data flaw, stop guessing and question the underlying data assumptions or design with the user.

4. **Propose a defense-in-depth fix (no edits yet):**
   Combine:
   - Confirmed root cause backed by `file:line` and observed evidence.
   - Minimal fix at the source (not a symptom patch).
   - One lightweight safeguard so it cannot silently recur (inline `assert` for notebooks; one focused contract/regression test only for `src/`/`pipelines/`/`apps/`).

## Red Flags — STOP

- Proposing a patch or spec edit before tracing the bad value to its source.
- Bundling multiple speculative guesses into one "fix".
- Running full notebooks, pipelines, or apps yourself instead of inspecting read-only evidence.
- Trying Guess #4 after 3 failed hypotheses.

## Exit Gate

- Write **no code and no spec edits** during `debug`.
- Present (1) confirmed root cause with observed evidence and (2) proposed source fix + lightweight safeguard, then ask in plain text whether to extend `specs/<NN-name>.md` or investigate further, and **stop**.
