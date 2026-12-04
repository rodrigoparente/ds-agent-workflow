# <NN-name>

Status: draft | approved | done
Type: eda | modeling | pipeline | serving
Builds on: <NN-name> (optional, delete if none)
Research: docs/research/<name>.md (optional, delete if none)

## Goal & Scope
- **Objective:** What question we are answering or what model/pipeline/system we are building, and why.
- **Success criteria / Baseline:** Exact baseline or acceptance bar defined before coding.
- **Out of scope:** Explicit boundaries to prevent scope creep and over-engineering.

## Data & Contracts
- **Inputs:** Data sources/tables/files, **grain (1 row = ?)**, time range, key filters, target column (if any).
- **Outputs / Artifacts:** Exact tables, files, serialized models, endpoints, or figures produced (schema, grain, write mode).

## Pipeline & Ordering
Ordered execution flow (order matters—state *what* happens *when* and key parameters):
1. **Ingest & Clean:** ...
2. **Join / Aggregate:** ... (join keys, cardinality/dedup rule)
3. **Split:** ... *(modeling: MUST happen before fitting any stateful transform)*
4. **Transform / Features:** ... (stateless vs. fit-on-train-only: imputation, scaling, encoding)
5. **Train / Compute / Serve:** ...
6. **Evaluate / Persist:** ...

<!-- Keep ONLY the specialized block(s) below that apply; delete the rest -->

## Modeling & Evaluation (for DS / MLE modeling)
- **Split strategy:** Method (time / group / stratified / random), cutoffs/folds, seed, leakage boundaries.
- **Models & parameters:** Baseline + candidates, key hyperparameters, tuning budget.
- **Evaluation:** Primary & secondary metrics, baseline to beat, key error slices.

## System & Operational Specs (for DE pipelines / MLE serving)
- **Execution & Idempotency:** Batch / streaming / API, schedule/trigger, write mode (overwrite / upsert / partition), backfill behavior.
- **Interfaces & Reliability:** CLI/API contract, config/env vars, train/inference parity, failure/retry handling, latency/memory bounds.

## Tasks & Verification
**Implementation:**
- [ ] ... (name target files/modules for multi-file builds)

**Verification:**
- [ ] Data contracts: row count / grain uniqueness / null & range checks
- [ ] Correctness: zero-leakage check / train-inference parity / unit tests (`tests/test_<name>.py`)
- [ ] Static checks & tests: `ruff` / `check_notebook.py` / `pytest` pass (user executes entrypoints end-to-end)

## Decisions & Open Questions
- **Settled:** Key choices, brief rationale, and any approved layout exceptions from `AGENTS.md`.
- **[OPEN]:** Unresolved questions to confirm before coding. (Delete once resolved.)
