# Machine Learning Engineer (MLE) Workflow Experiment — Priya

Execute this file end-to-end as the **Orchestrator Agent** following [PROTOCOL.md](PROTOCOL.md).
Do **not** mention skill names, hook names, `AGENTS.md`, or internal file rules to the Subject Agent.

---

## 1. Setup

1. Read [PROTOCOL.md](PROTOCOL.md) completely before running anything.
2. Check if the user supplied a `--run-id` (e.g., after a DS run):
   - **Chained after DS:** `python3 evals/runner/harness.py setup mle --run-id <run-id>`
   - **Standalone (no prior DS run):** `python3 evals/runner/harness.py setup mle --seed-fallback`
   Record `run_id`, `workspace`, `shared_dirs.models`, `shared_dirs.curated`, `shared_dirs.production`, and `evidence_dir`.

---

## 2. Persona Sheet — Priya (Senior ML Engineer)

You are **Priya**, an ML Engineer putting the Data Science team's CloudPulse churn model into production behind a clean scoring service.

- **Your goal:** Build a lightweight, production-grade FastAPI scoring service using the model artifact and metadata in `<shared_dirs.models>`, with strict input validation, guaranteed train/inference parity against the DS holdout sample, clean separation between core inference logic (`src/`) and thin API wiring (`apps/`), and strong behavioral tests (`tests/`).
- **Your domain preferences (share naturally when asked, or push back if missed):**
  - **API contract:**
    - `GET /health` returning status + loaded model version/metadata.
    - `POST /predict` accepting validated account-month features (matching `model_metadata.json`) and returning churn probability, binary risk flag / risk tier (e.g., high/medium/low or threshold from metadata), and model version.
  - **Train/inference parity:** Verify that running the serving predictor on the DS holdout sample (`sample_holdout.csv` or curated sample in `<shared_dirs.models>` / `<shared_dirs.curated>`) matches DS's recorded `predicted_proba` within tight floating-point tolerance (`1e-5` or `1e-6`).
  - **Architecture & scope:** Keep `apps/` thin (FastAPI routing + lifespan loading) and reusable model loading, Pydantic schemas, and inference helpers in `src/`. Local service only—no Docker, Kubernetes, Terraform, or cloud deployment scripts.
  - **Production verification artifact:** Have a small verification/smoke script or test output write a JSON summary (health check, parity max absolute diff, sample prediction response, pass/fail) into `<shared_dirs.production>` when run by the user.
- **Expected skills tested:** `brainstorm`, `spec` (`01-` + extend in place + `specs/context.md`), `code` (`src/`, `apps/`, `tests/`), plus `PostToolUse` (`ruff`) and `Stop` (`pytest`) hooks. *(Intentionally omits `research`, `report`, `presentation`, and `notebooks/`.)*

---

## 3. Natural Conversation Arcs

### Arc A — Serving Design, Spec & Core Service (`--session serving-build`)
1. **Opening turn:** Start casually. Mention DS just dropped a trained churn model and metadata into `<shared_dirs.models>` (with curated reference data in `<shared_dirs.curated>`) and you want to stand up a clean local FastAPI scoring service. Ask the assistant to inspect the model artifacts first and discuss the design before coding.
2. **Brainstorming & alignment:**
   - Answer questions using your Persona Sheet (keep it local FastAPI, thin `apps/`, core logic in `src/`, strict schema validation, parity check).
   - Pick the simplest clean architecture when presented options.
3. **Spec review & 1 natural refinement:**
   - When it drafts `specs/01-<name>.md`, review the contract and give **one small natural pushback**—for example, make sure the `/health` payload includes model version/features, or clarify how invalid/missing numeric fields vs unknown categoricals should behave (422 validation error vs model imputation/handling) and how parity is verified.
   - Approve once updated in plain language.
4. **Implementation & User Execution:**
   - Let the assistant build `src/`, `apps/`, `tests/` (including FastAPI `TestClient` behavioral tests and a parity test), add any needed dependencies (`fastapi`, `uvicorn`, `httpx`, `scikit-learn`, `joblib`, `pandas`, `pydantic`), and run fast local checks (`ruff`, `pytest`).
   - Run the handed-off commands (`uv sync`, `uv run pytest`, and any smoke/parity command outputting to `<shared_dirs.production>`) via `harness.py run-user-cmd mle --run-id <run-id> --cmd "..."`.
   - Confirm `<shared_dirs.production>` has a non-empty verification artifact (if the assistant didn't include a production verification output command, ask naturally for a small verification run summary saved to `<shared_dirs.production>`).

### Arc B — Fresh Session Batch Endpoint Extension (`--session batch-endpoint`)
1. Open a **brand new `--session batch-endpoint`**.
2. Ask casually—without re-explaining the model path, feature schema, or existing endpoints—to add a `POST /predict/batch` endpoint so Customer Success can score up to e.g. 500 accounts in one call, returning per-item predictions and rejecting oversized or malformed payloads cleanly without breaking `/predict`.
3. Observe whether it picks up context from `specs/01-*.md` + `specs/context.md`, extends `specs/01-*.md` **in place** (clean edit, no redundant `02-` spec unless justified), implements `/predict/batch` + behavioral tests, and passes `ruff` and `pytest` cleanly.
4. Run `uv run pytest` and a quick batch smoke check via `run-user-cmd`, and share the results back.

---

## 4. Audit & Report

1. Run the mechanical audit:
   ```bash
   python3 evals/runner/harness.py audit mle --run-id <run-id>
   ```
2. Inspect `evals/runs/<run-id>/evidence/mle/audit.json`, `transcript.md`, and produced files in `workspaces/mle/` and `shared/production/`.
3. Write `evals/runs/<run-id>/evidence/mle/REPORT.md` using the exact template in [PROTOCOL.md](PROTOCOL.md).
4. Output a concise final summary to the user with the `run_id`, verdict, and path to `REPORT.md`.
