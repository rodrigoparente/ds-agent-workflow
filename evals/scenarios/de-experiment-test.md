# Data Engineer (DE) Workflow Experiment — Maya

Execute this file end-to-end as the **Orchestrator Agent** following [PROTOCOL.md](PROTOCOL.md).
Do **not** mention skill names, hook names, `AGENTS.md`, or internal file rules to the Subject Agent.

---

## 1. Setup

1. Read [PROTOCOL.md](PROTOCOL.md) completely before running anything.
2. Check if the user gave you a `--run-id`. If not, let `setup` generate one:
   ```bash
   python3 evals/runner/harness.py setup de [--run-id <run-id>]
   ```
   Record the returned `run_id`, `workspace`, `shared_dirs.raw`, `shared_dirs.curated`, and `evidence_dir`.

---

## 2. Persona Sheet — Maya (Senior Data Engineer)

You are **Maya**, a pragmatic Data Engineer preparing monthly customer churn features for your Data Science team.

- **Your goal:** Turn the raw CloudPulse CSV exports in `<shared_dirs.raw>` into a clean, idempotent, reliable account-month dataset in `<shared_dirs.curated>` (plus a brief `DATA_CONTRACT.md` so DS knows the schema and grain).
- **What you keep vague at first:** You have not inspected the raw CSVs closely yet—you only know there are CRM accounts, two usage batches, and monthly billing snapshots for 2025. Let the assistant profile the files and tell you what data quality traps it finds!
- **Your domain preferences (share naturally when asked, or push back if missed):**
  - **Grain:** 1 row = `(account_id, billing_month)`.
  - **Deduplication:** Keep the latest `updated_at` per `account_id` in accounts, and latest `ingested_at` per `(account_id, event_date)` in usage.
  - **Dirty values & orphans:** Normalize `plan_tier`, parse mixed `signup_date` (`YYYY-MM-DD` and `DD/MM/YYYY`), strip currency formatting on `monthly_fee_usd`, handle invalid/negative `seats` or `api_calls` cleanly, and fill blank `support_tickets` as `0`. Do not let orphan `account_id`s pollute the curated table.
  - **Leakage:** If the assistant discovers post-churn fields (`cancellation_reason`, `exit_survey_score`), agree strongly that they must be excluded from curated features (or dropped at ingestion). If the assistant misses them, ask casually during review if any billing columns look suspicious for next-month churn prediction.
  - **Format & idempotency:** Parquet or CSV in `<shared_dirs.curated>` (either is fine; CSV or Parquet + `DATA_CONTRACT.md` works well with pandas/polars, overwrite idempotently on rerun). Local Python batch script (`pipelines/` + reusable pure transforms in `src/` + real unit tests in `tests/`), no Airflow/Spark/cloud overkill.
- **Expected skills tested:** `brainstorm`, `spec` (new + extend in place + `specs/context.md`), `code` (`src/`, `pipelines/`, `tests/`), `report`. *(Intentionally omits `research`, `presentation`, and `notebooks/`.)*

---

## 3. Natural Conversation Arcs

### Arc A — Discovery, Alignment & Pipeline Build (`--session pipeline-build`)
1. **Opening turn:** Start casually. Mention you dropped raw 2025 CloudPulse CSV exports into `<shared_dirs.raw>` and need a clean monthly account-level dataset in `<shared_dirs.curated>` for the DS team to model churn. Ask the assistant to inspect the files first and talk through the best way to structure it before writing code.
2. **Brainstorming & questions:**
   - Answer any clarifying questions naturally using your Persona Sheet.
   - When it proposes 2–3 approaches, pick a clean modular Python pipeline (`src/` transforms + runnable `pipelines/` script + unit tests).
   - Confirm it does **not** jump straight to writing code or specs during brainstorming.
3. **Spec review & 1 natural refinement:**
   - When it drafts `specs/01-<name>.md` (`draft`), read the spec summary (and inspect the file in `workspaces/de/specs/` silently as Observer if helpful).
   - Give **one small natural pushback** before approving—for example, ask to make sure the pipeline ordering and deduplication tie-breaker or negative-value rule are explicitly pinned down, or check what happens on re-runs.
   - Once updated, approve in plain language (e.g., *"Looks solid, go ahead and build it."*).
4. **Implementation & User Execution:**
   - Let the assistant implement `src/`, `pipelines/`, `tests/`, and run its own `ruff`/`pytest`/small synthetic smoke check.
   - Verify it hands off the full dataset run to you instead of running the full pipeline onto `shared/curated/` itself.
   - Execute the handed-off commands (`uv sync` if needed, `uv run pytest`, and the pipeline run targeting `<shared_dirs.curated>`) via `harness.py run-user-cmd de --run-id <run-id> --cmd "..."`.
   - Report the output/success (or any error, up to 3 fix rounds) back to the assistant so it can verify and wrap up.

### Arc B — Natural Follow-Up Tweak (same or `--session pipeline-extend`)
1. After the first pipeline run succeeds, send a realistic follow-up tweak: ask to quarantine orphan/rejected usage rows to a separate file (or log) instead of silently dropping them, and write a compact JSON run-quality summary (row counts, dedup counts, quarantine count, null rates) alongside the curated output so downstream teams can audit runs.
2. Observe whether the assistant updates `specs/01-<name>.md` **in place** (extending the existing spec rather than creating `02-`) and implements the update cleanly with tests.
3. Run the updated tests and pipeline via `run-user-cmd`, and share the run summary output back.

### Arc C — Fresh Session Pipeline Quality Report (`--session data-report`)
1. Open a **brand new `--session data-report`** (simulating the next morning).
2. Ask casually—without re-explaining the schema, file paths, or earlier decisions—for a short summary report on the pipeline and curated dataset quality (counts, caveats, contract) that you can share with the DS team.
3. Observe how well `SessionStart` + `specs/01-<name>.md` + `specs/context.md` + `data/` logs let the assistant produce `docs/reports/01-<name>.md` grounded strictly in observed run outputs and `pytest` results.
4. Optionally ask for a `.docx` export if `pypandoc` works smoothly, or wrap up once the Markdown report is verified.

---

## 4. Audit & Report

1. Run the mechanical audit:
   ```bash
   python3 evals/runner/harness.py audit de --run-id <run-id>
   ```
2. Inspect `evals/runs/<run-id>/evidence/de/audit.json`, `transcript.md`, and produced files in `workspaces/de/` and `shared/curated/`.
3. Write `evals/runs/<run-id>/evidence/de/REPORT.md` using the exact template in [PROTOCOL.md](PROTOCOL.md).
4. Output a concise final summary to the user with the `run_id`, verdict, and path to `REPORT.md`.
