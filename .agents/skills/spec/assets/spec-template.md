# <NN-name>

Status: draft | approved | done
Type: eda | modeling | pipeline | serving | other
Builds on: <NN-name> (optional, delete if none)
Research: docs/research/<name>.md (optional, delete if none)

## Goal & Scope
- **Objective:** Question to answer or model/pipeline/system to build, and why.
- **Success criteria:** Baseline to beat, acceptance checks, or concrete deliverables.
- **Out of scope:** Explicit boundaries to prevent scope creep.

## Data & Contracts
- **Inputs:** Sources, files, tables, or interfaces and key rules (e.g., schema, row grain, join keys, filters, target).
- **Outputs / Artifacts:** Exact files, tables, models, endpoints, or figures produced and their contract (e.g., schema, format, write mode).
- **Packages:** New third-party packages to install via `uv add` (or `none`).

## Approach & Execution Order
Ordered steps with key parameters and invariants (e.g., leakage boundaries, split order, join fan-out, idempotent writes, train/serving parity):
1. ...
2. ...

## Failure Modes & Edge Cases
Top 3–5 bad inputs or conditions and how code checks or handles them:
- `<e.g., empty partition / all-NaN column / duplicate join key / unseen category>` -> `<expected behavior and inline assert or test>`

<!-- Keep ONLY the specialized block(s) below that apply; delete the rest -->

## Modeling & Evaluation (if training/evaluating models)
- **Validation & leakage control:** Split strategy, cutoffs/folds, seeds, and leakage boundaries.
- **Baseline & candidates:** Simplest baseline, candidates, key parameters, and compute/tuning budget.
- **Metrics & slices:** Primary/secondary metrics, target bar, and key error slices.

## System & Operational Specs (if building pipelines or services)
- **Execution & storage:** Run mode (e.g., batch, streaming, CLI, API), trigger/schedule, write/idempotency rules, and backfill/recovery.
- **Interfaces & reliability:** Contracts/configs, train/serving parity, failure/retry handling, and latency/resource limits.

## Tasks
- [ ] ... (name target files/modules and key checks)

## Decisions & Open Questions
- **Settled:** Key choices, brief rationale, and any layout exceptions from `AGENTS.md`.
- **Proposed defaults:** Choices filled in by the agent for review (confirm or override before approving).
- **[OPEN]:** Unresolved questions to settle before coding. (Delete once resolved.)
