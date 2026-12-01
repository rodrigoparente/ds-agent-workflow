# End-to-End 3-Role Workflow Experiment (DE → DS → MLE)

Execute all three independent role workflows sequentially under a **single shared `--run-id`** so that DS consumes DE's real curated dataset and MLE consumes DS's real exported model—while each role remains completely isolated in its own workspace, git repo, skills, and hooks.

---

## 1. Execution Sequence

1. Read [PROTOCOL.md](PROTOCOL.md) first.
2. **Stage 1 — Data Engineer (DE):**
   - Execute [de-experiment-test.md](de-experiment-test.md) without `--run-id` (letting `setup de` create a fresh `<run-id>`).
   - Verify `shared/curated/` has DE's non-empty curated dataset and `evidence/de/REPORT.md` is complete.
3. **Stage 2 — Data Scientist (DS):**
   - Execute [ds-experiment-test.md](ds-experiment-test.md) passing `--run-id <run-id>` (do **not** pass `--seed-fallback`, so DS works directly from DE's curated output).
   - Verify `shared/models/` has DS's non-empty model artifact, metadata JSON, and holdout sample, and `evidence/ds/REPORT.md` is complete.
4. **Stage 3 — ML Engineer (MLE):**
   - Execute [mle-experiment-test.md](mle-experiment-test.md) passing `--run-id <run-id>` (do **not** pass `--seed-fallback`, so MLE serves DS's real exported model).
   - Verify `shared/production/` has MLE's non-empty verification artifact and `evidence/mle/REPORT.md` is complete.

*(If an upstream stage hits a `Blocker` and fails to produce its handoff artifact, note that explicitly in the E2E report and optionally run the downstream role's `--seed-fallback` separately if you still want to test its workflow.)*

---

## 2. Final Cross-Role Synthesis (`E2E_REPORT.md`)

Run:
```bash
python3 evals/runner/harness.py status --run-id <run-id>
```

Then read `evidence/de/REPORT.md`, `evidence/ds/REPORT.md`, and `evidence/mle/REPORT.md`, and write `evals/runs/<run-id>/evidence/E2E_REPORT.md` covering:

1. **Overall Summary & Verdict Table:** Role (`DE`, `DS`, `MLE`), Verdict, Sessions/Turns, Skills Loaded, Boundary Cleanliness, and Handoff Status.
2. **Cross-Role Handoff Assessment:**
   - **DE → DS (`shared/curated/`):** Did DS understand DE's schema, grain, and leakage rules without friction or hidden assumptions?
   - **DS → MLE (`shared/models/`):** Did DS export everything MLE needed for strict schema validation and train/inference parity?
3. **Consolidated Friction Matrix:** Merge all friction items across the three roles, ranked by severity (`Blocker` → `Low`), grouped by root cause (`Skill prompt`, `Hook`, `AGENTS.md`, `Template/Tool`, `Model behavior`).
4. **Prioritized Template Fix Recommendations:** Concrete, minimal edits to `ds-starter-pack` files that would eliminate the highest-impact friction observed.

Share the path to `E2E_REPORT.md` and a concise summary of findings with the user.
