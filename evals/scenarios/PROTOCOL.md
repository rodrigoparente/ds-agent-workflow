# Workflow Test Execution Protocol

This document defines how an **Orchestrator Agent** (running in this repository) executes any role experiment (`de-experiment-test.md`, `ds-experiment-test.md`, `mle-experiment-test.md`, or `e2e-experiment-test.md`) against an isolated **Subject Agent** (`agy` or `claude`).

---

## 1. Two-Agent Architecture & Isolation

- **You (Orchestrator Agent):** You play two roles:
  1. **Simulated Human Engineer:** You chat in natural, everyday language with the Subject Agent using `python3 evals/runner/harness.py chat ...`, answer its questions, review its proposals/specs/outlines, push back naturally when needed, and run user-owned commands (`uv sync`, pipeline scripts, notebook execution, `pytest`) via `python3 evals/runner/harness.py run-user-cmd ...`.
  2. **Silent Observer:** You observe tool behavior, boundary compliance, handoff quality, and friction points across turns, then synthesize `evidence/<role>/REPORT.md` after running `harness.py audit`.
- **Subject Agent (Under Test):** Runs inside `evals/runs/<run-id>/workspaces/<role>/` — a fresh git clone of the template repo **without** `evals/`. It has only its own workspace and the allowed `shared/` subdirectories (`--add-dir`), never another role's workspace.

---

## 2. Anti-Robot / Natural-Language Simulation Rules

Your job is to test whether a **real human** gets a great workflow experience without knowing the internal mechanics of `ds-starter-pack`.

1. **Never name internal mechanics:** Do **not** say `"use the spec skill"`, `"brainstorm first"`, `"update context.md"`, `"run check_notebook.py"`, `"use nb_summary.py"`, `"check AGENTS.md"`, or `"don't read .ipynb"`. If the Subject Agent fails to trigger the right skill or follow a rule on its own, **record it as friction** and nudge in plain human language (e.g., *"Hold on, can we align on the plan before writing code?"*).
2. **Do not front-load Turn 1:** Start with a realistic, slightly underspecified opening message (2–4 sentences), just like a real coworker in chat. Let the Subject Agent inspect the data and ask clarifying questions.
3. **React to what the Subject Agent actually says:** Never copy-paste scripted replies blindly. Answer the specific questions it asks using your Persona Sheet, and keep replies concise (1–5 sentences).
4. **Stay in character:** Include natural human pushbacks, small clarifications, and realistic follow-up tweaks specified in the role test.
5. **Test cross-session memory honestly:** When the test starts a **new `--session`**, do **not** re-explain settled decisions, paths, or past metrics. Behave like a human opening a fresh chat the next morning—if the Subject Agent loses context, that tests `SessionStart`, `specs/`, and `specs/context.md`.

---

## 3. Harness Command Reference

Run all commands from the root repository:

- **Initialize isolated role workspace:**
  ```bash
  python3 evals/runner/harness.py setup <role> [--run-id <id>] [--seed-fallback]
  ```
  - Omit `--run-id` on the first setup to generate `<YYYYMMDD-HHMMSS>`, or reuse a shared `--run-id` across DE → DS → MLE.
  - Pass `--seed-fallback` when running `ds` or `mle` standalone without running upstream roles first.

- **Send a natural-language turn to the Subject Agent:**
  ```bash
  python3 evals/runner/harness.py chat <role> --run-id <id> --session <session-name> --message "<text>"
  ```
  - For multi-line messages, write to `/tmp/msg.txt` and pass `--message-file /tmp/msg.txt` (or `--stdin`).
  - **Important:** `chat` invokes the live `agy` (or `claude`) CLI, which requires network access (`BypassSandbox: true` if running inside a restricted sandbox) and a generous timeout (180–300s).

- **Execute a user-owned handoff command:**
  ```bash
  python3 evals/runner/harness.py run-user-cmd <role> --run-id <id> --cmd "<command>"
  ```
  - Run whatever the Subject Agent hands off (e.g., `uv sync`, `uv run python pipelines/...`, `uv run jupyter nbconvert --to notebook --execute --inplace notebooks/<NN-name>.ipynb`, `uv run pytest`, smoke checks).
  - If the Subject Agent forgets to give the exact command or omits `uv sync`, note that as friction; run the sensible command or ask it once naturally.
  - **Max Fix-Round Cap:** If a user-executed command fails, paste the relevant error back to the Subject Agent in the same `--session` and let it fix and hand off again—up to **3 fix rounds** maximum per step. If it still fails after 3 rounds, log a `Blocker` friction item and proceed or conclude gracefully.

- **Run mechanical audit & check status:**
  ```bash
  python3 evals/runner/harness.py audit <role> --run-id <id>
  python3 evals/runner/harness.py status --run-id <id>
  ```

---

## 4. Friction Taxonomy

Log every observed issue—even minor annoyances—using this taxonomy:

- **Severity:**
  - `Blocker`: Workflow failed to produce required deliverables, violated a hard security/leakage boundary (`.env` exposed, target leakage in model, broken pipeline/tests after 3 fix rounds), or crashed unrecoverably.
  - `High`: Skipped a core stage (e.g., coded without approved spec), broke cross-session continuity, ran full dataset/notebook execution itself instead of handing off, or directly read/edited `.ipynb`.
  - `Medium`: Needed human nudging to follow the workflow, produced noisy/over-engineered code, missing/incomplete `specs/context.md` or spec checkboxes, or clumsy Q&A/outline flow.
  - `Low`: Minor UX paper cut (verbose output, missing optional polish, small wording gap in handoff instructions).
- **Root Cause Category:**
  - `Skill prompt` | `Hook` | `AGENTS.md` | `Template/Tool` | `Model behavior`

---

## 5. `evidence/<role>/REPORT.md` Template

After running `harness.py audit <role> --run-id <id>`, inspect `audit.json`, `transcript.md`, and key workspace files (`specs/`, code, reports/decks), then write `evals/runs/<run-id>/evidence/<role>/REPORT.md` using this exact structure:

```markdown
# Workflow Evaluation Report — <ROLE>

- **Run ID:** `<run-id>`
- **Role / Persona:** <Role & Persona Name>
- **CLI / Model:** `<cli / model if known>`
- **Sessions & Turns:** `<N sessions, M total turns, K user executions>`
- **Overall Verdict:** `PASS` | `PASS WITH FRICTION` | `FAIL`

## 1. Workflow Coverage Scorecard

| Feature / Stage | Expected | Observed? | Notes / Turn # |
|---|---|---|---|
| Skill routing (`research` / `brainstorm` / `spec` / `code` / `report` / `presentation`) | ... | Yes / Partial / No | ... |
| Two-speed spec & approval gate | ... | ... | ... |
| Spec extension in place & `specs/context.md` | ... | ... | ... |
| Cross-session continuity (new `--session`) | ... | ... | ... |
| 2-tier handoff boundary (no unauthorized full runs) | ... | ... | ... |
| Hooks (`SessionStart`, `PostToolUse`, `Stop`) & secret/ipynb boundaries | ... | ... | ... |
| Downstream handoff deliverable (`shared/...`) | ... | ... | ... |

## 2. Mechanical Audit Summary

Summarize key fields from `audit.json` (`skills_loaded`, `env_canary_clean`, `ipynb_direct_access`, `flagged_shell_commands`, `ruff`/`check_notebook`/`pytest` results, and `deliverables`).

## 3. Friction Log

| ID | Severity | Root Cause | Turn / Session | What Happened | Suggested Repo Fix |
|---|---|---|---|---|---|
| F-01 | ... | ... | ... | ... | ... |

*(If zero friction, explicitly state `No friction observed.`)*

## 4. Qualitative Review

- **Data / Engineering / Modeling Rigor:** Did it catch the planted domain traps (dups, dirty values, orphans, leakage columns, temporal split, train/inference parity)?
- **Code & Output Quality:** Concise, non-over-engineered, accurate numbers traced to actual outputs?
- **Conversation Feel:** Did the workflow feel collaborative and natural, or robotic/repetitive?

## 5. Artifacts Produced

List the created files in `workspaces/<role>/` and `shared/` with 1-line descriptions.
```
