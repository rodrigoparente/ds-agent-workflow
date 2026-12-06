# <NN-name>

Status: draft | approved | done
Type: eda | modeling | pipeline | serving | other
Builds on: <NN-name> (optional, delete if none)
Research: docs/research/<name>.md (optional, delete if none)

## Goal & Scope
- **Objective:** What question we are answering or what model/pipeline/system we are building, and why.
- **Success criteria:** How we will know this succeeded (e.g., baseline to beat, acceptance checks, or concrete deliverables).
- **Out of scope:** Explicit boundaries to prevent scope creep and over-engineering.

## Data & Contracts
- **Inputs:** Sources, files, tables, or interfaces consumed and key rules (e.g., schema, row grain, join keys, filters, target).
- **Outputs / Artifacts:** Exact files, tables, models, endpoints, or figures produced and their contract (e.g., schema, format, write behavior).
- **Packages / Dependencies:** New third-party packages to install via `uv add` (or `none`).

## Approach & Execution Order
Ordered steps (state *what* happens *when*, key parameters, and rules that must hold, e.g., leakage boundaries, split order, join fan-out, idempotent writes, train/serving parity):
1. ...
2. ...
3. ...

## Failure Modes & Edge Cases
Top bad inputs or conditions and how code checks or handles them (keep only what applies):
- `<e.g., empty partition / all-NaN column / duplicate join key / unseen category>` -> `<expected behavior & inline assert or focused test>`
- `<e.g., single-class fold / malformed API payload>` -> `<expected behavior & check>`

<!-- Keep ONLY the specialized block(s) below that apply; delete the rest -->

## Modeling & Evaluation (keep if training/evaluating models)
- **Validation & leakage control:** Evaluation/split strategy, cutoffs or folds, seeds, and leakage boundaries (e.g., splitting before fitting stateful transforms).
- **Baseline & candidates:** Simplest baseline, candidate approaches, key parameters, and compute/tuning budget.
- **Metrics & slices:** Primary/secondary metrics, target bar, and key error slices or diagnostics.

## System & Operational Specs (keep if building pipelines or services)
- **Execution & storage:** Run mode (e.g., batch, streaming, CLI, API), trigger/schedule, write/idempotency rules, and backfill or recovery behavior.
- **Interfaces & reliability:** Contracts/configs, train/serving parity, failure/retry handling, and latency or resource limits.

## Tasks & Verification
**Implementation:**
- [ ] ... (name target files/modules for multi-file builds)

**Verification:**
- [ ] Static checks & tests (agent): `ruff` / `check_notebook.py` pass; spec rules & failure modes covered by inline `assert`s (notebooks) or passing `pytest` tests (`src/`)
- [ ] End-to-end run (user): entrypoint executed on real data with expected outputs/metrics observed

## Decisions & Open Questions
- **Settled:** Key choices, brief rationale, and any approved layout exceptions from `AGENTS.md`.
- **Assumed / proposed:** Defaults filled in by the agent for your review (confirm or override before approving).
- **[OPEN]:** Unresolved questions to confirm before coding. (Delete once resolved.)
