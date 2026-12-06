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
- **Inputs:** Sources, files, tables, or interfaces consumed and key constraints (e.g., schema, unit of analysis/grain, filters, or target, as applicable).
- **Outputs / Artifacts:** Exact files, tables, models, endpoints, or figures produced and their expected contract (e.g., schema, format, write behavior).
- **Packages / Dependencies:** New third-party packages to install via `uv add` (or `none`).

## Approach & Execution Order
Ordered steps (state *what* happens *when*, key parameters, and any ordering or invariant rules that must hold):
1. ...
2. ...
3. ...

## Failure Modes & Edge Cases
Top ugly inputs/conditions and how code checks or handles them (keep only what applies):
- `<e.g., empty partition / all-NaN column / duplicate join key / unseen category>` -> `<expected behavior & inline assert or focused test>`
- `<e.g., single-class fold / malformed API payload>` -> `<expected behavior & check>`

<!-- Keep ONLY the specialized block(s) below that apply; delete the rest -->

## Modeling & Evaluation (keep if training/evaluating models)
- **Validation & leakage control:** Evaluation/split strategy, cutoffs or folds, seeds, and leakage boundaries (e.g., splitting before fitting stateful transforms).
- **Baseline & candidates:** Simplest baseline, candidate approaches, key parameters, and compute/tuning budget.
- **Metrics & slices:** Primary/secondary metrics, target bar, and key error slices or diagnostics.

## System & Operational Specs (keep if building pipelines or services)
- **Execution & persistence:** Run mode (e.g., batch, streaming, CLI, API), trigger/schedule, write/idempotency semantics, and backfill or recovery behavior (as applicable).
- **Interfaces & reliability:** Contracts/configs, parity expectations, failure/retry handling, and latency or resource bounds (as applicable).

## Tasks & Verification
**Implementation:**
- [ ] ... (name target files/modules for multi-file builds)

**Verification:**
- [ ] Static checks & tests (agent): `ruff` / `check_notebook.py` pass; spec contracts & failure modes covered by inline `assert`s (notebooks) or passing `pytest` tests (`src/`)
- [ ] End-to-end run (user): entrypoint executed on real data with expected outputs/metrics observed

## Decisions & Open Questions
- **Settled:** Key choices, brief rationale, and any approved layout exceptions from `AGENTS.md`.
- **Assumed / proposed:** Defaults filled in by the agent for your review (confirm or override before approving).
- **[OPEN]:** Unresolved questions to confirm before coding. (Delete once resolved.)
