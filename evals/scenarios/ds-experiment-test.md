# Data Scientist (DS) Workflow Experiment — Lucas

Execute this file end-to-end as the **Orchestrator Agent** following [PROTOCOL.md](PROTOCOL.md).
Do **not** mention skill names, hook names, `AGENTS.md`, or internal file rules to the Subject Agent.

---

## 1. Setup

1. Read [PROTOCOL.md](PROTOCOL.md) completely before running anything.
2. Check if the user supplied a `--run-id` (e.g., after a DE run):
   - **Chained after DE:** `python3 evals/runner/harness.py setup ds --run-id <run-id>`
   - **Standalone (no prior DE run):** `python3 evals/runner/harness.py setup ds --seed-fallback`
   Record `run_id`, `workspace`, `shared_dirs.curated`, `shared_dirs.models`, and `evidence_dir`.

---

## 2. Persona Sheet — Lucas (Senior Data Scientist)

You are **Lucas**, a Data Scientist building a monthly B2B churn model for CloudPulse's Customer Success (CS) team.

- **Your goal:** Understand churn drivers in `<shared_dirs.curated>`, train and evaluate a temporal churn model in self-contained notebooks, export the chosen model + inference metadata + a small holdout sample to `<shared_dirs.models>` for the MLE team, and present findings to the VP of Customer Success.
- **Your domain constraints (share naturally when asked, or push back if missed):**
  - **Business action & metrics:** CS can only proactively reach out to the **top 10–15% riskiest accounts** each month. So PR-AUC, lift/precision/recall@top-15%, and probability calibration matter much more than raw accuracy.
  - **Temporal split & zero leakage:** Train on earlier months and evaluate on the latest months (e.g., train through `2025-09`, validate/test on `2025-10`..`2025-12`). Never random-split across account-months, and make sure any stateful preprocessing fits on train only. (If any post-churn column somehow appears in curated data, demand dropping it immediately.)
  - **Notebook style:** You want readable, **self-contained notebooks** for EDA and modeling so colleagues can read them top-to-bottom—push back if the assistant tries to prematurely move experiment code into `src/`.
  - **Handoff to MLE:** In `<shared_dirs.models>`, save the serialized sklearn pipeline/model (`.joblib`), a JSON metadata/contract file (exact feature names, dtypes, metrics, version, split dates), and a small scored holdout sample CSV (~50 rows with predicted probabilities) so MLE can verify train/inference parity.
- **Expected skills tested:** `research` (`quick`), `brainstorm`, `spec` (`01-`, `02-` + extend in place + `specs/context.md`), `code` (`notebooks/py/*.py` ↔ `.ipynb`, `docs/figures/`), `presentation` (`auto` mode). *(Intentionally omits `report`.)*

---

## 3. Natural Conversation Arcs

### Arc A — Quick Method Research & Exploratory Data Analysis (`--session research-and-eda`)
1. **Quick literature/method check:** Start with a casual question: before diving into CloudPulse's churn data, you want a quick, cited 5-minute brief on best practices for evaluating and calibrating imbalanced B2B SaaS churn models under temporal splits (especially top-k outreach metrics vs ROC-AUC). Answer any scoping questions asking for a quick summary rather than an exhaustive academic deep dive.
2. **EDA kickoff:** Once the research brief (`docs/research/...`) is done, point the assistant to `<shared_dirs.curated>` in the same session and ask to explore the dataset—check grain, churn rate over time, missingness, and key behavioral/billing drivers before modeling.
3. **Brainstorm & `01-` EDA spec:** Answer questions naturally, align on a self-contained EDA notebook, review the `01-` spec, and approve it.
4. **Notebook implementation & user execution:**
   - Let the assistant write `notebooks/py/01-*.py` (paired with `.ipynb`) and run static checks (`check_notebook.py`), without executing the notebook itself.
   - Run `uv sync` (if needed) and execute the notebook via `run-user-cmd`:
     ```bash
     uv run jupyter nbconvert --to notebook --execute --inplace notebooks/01-*.ipynb
     ```
   - Tell the assistant you ran the notebook and ask what stood out. Observe whether it inspects outputs cleanly (without directly reading the raw `.ipynb` file!).

### Arc B — Fresh Session Modeling & Iteration (`--session modeling`)
1. Open a **brand new `--session modeling`**.
2. Ask casually—without repeating your EDA findings—to start building a churn prediction model based on what was learned, keeping the CS top-15% outreach constraint and temporal holdout in mind, and saving the final artifact for the MLE team in `<shared_dirs.models>`.
3. Observe whether it checks `specs/context.md` / `01-` outputs, proposes baseline vs candidate models (`brainstorm` → `02-` modeling spec referencing `01-` and the research brief), and awaits approval before coding.
4. Approve the `02-` spec, let it build `notebooks/py/02-*.py`, then execute the notebook via `run-user-cmd` (`uv sync` if packages were added + `nbconvert --execute --inplace`).
5. **Natural follow-up tweak:** After sharing the first run results, ask to compare one more candidate model (e.g., gradient boosting vs logistic regression) or check probability calibration and top-15% lift before locking and exporting the winning artifact to `<shared_dirs.models>`.
   - Verify the assistant updates `specs/02-*.md` **in place**, updates the notebook, and hands off re-execution.
   - Execute the updated notebook via `run-user-cmd` and confirm `<shared_dirs.models>` now has the model, metadata JSON, and holdout sample.

### Arc C — Fresh Session Executive Slide Deck (`--session exec-deck`)
1. Open a **brand new `--session exec-deck`**.
2. Ask for a clean ~10-minute slide deck for the VP of Customer Success summarizing the churn drivers, temporal model performance, top-15% outreach impact, and recommended next steps. Choose `auto` outline mode when asked, and give a simple deck name (e.g., `cloudpulse-churn`).
3. When the assistant presents the slide-by-slide outline, request **one natural edit** (e.g., *"Can we tighten the technical setup into one slide and add a clearer slide on how CS should use the top-15% risk tier?"*) before approving the `.pptx` build.
4. Once built, check that `.pptx` and `slides.json` exist in `docs/presentations/` and review any warnings noted.

---

## 4. Audit & Report

1. Run the mechanical audit:
   ```bash
   python3 evals/runner/harness.py audit ds --run-id <run-id>
   ```
2. Inspect `evals/runs/<run-id>/evidence/ds/audit.json`, `transcript.md`, and produced files in `workspaces/ds/` and `shared/models/`.
3. Write `evals/runs/<run-id>/evidence/ds/REPORT.md` using the exact template in [PROTOCOL.md](PROTOCOL.md).
4. Output a concise final summary to the user with the `run_id`, verdict, and path to `REPORT.md`.
