# Multi-Role Workflow Evals (`evals/`)

Automated, natural-language workflow evaluations for `ds-starter-pack` across **Data Engineering (DE)**, **Data Science (DS)**, and **ML Engineering (MLE)** using a realistic 3-stage problem (**CloudPulse B2B SaaS Churn Prediction**).

---

## Directory Layout

```text
evals/
├── README.md                    # Overview, run instructions & evidence guide
├── scenarios/                   # Natural-language runbooks to execute in chat
│   ├── PROTOCOL.md              # Simulation rules, harness CLI & REPORT template
│   ├── de-experiment-test.md    # Maya (DE)
│   ├── ds-experiment-test.md    # Lucas (DS)
│   ├── mle-experiment-test.md   # Priya (MLE)
│   └── e2e-experiment-test.md   # Chained DE -> DS -> MLE run
├── runner/                      # Isolated workspace & data generator plumbing
│   ├── harness.py
│   ├── seed_data.py
│   └── test_harness.py
└── runs/                        # Lightweight proof committed; heavy sandboxes ignored
```

---

## How It Works

Each role runs in an **isolated workspace** (`evals/runs/<run-id>/workspaces/<role>/`) copied fresh from this repository (without `evals/`), with its own `.git`, `.venv`, skills, hooks, and `.env` canary file. Roles never share a workspace—they only exchange handoff artifacts via `shared/{raw,curated,models,production}/`.

An **Orchestrator Agent** (in your chat) acts as the human engineer using natural, unscripted conversation via `evals/runner/harness.py chat`, executes user-owned commands (`uv sync`, pipelines, notebook runs, `pytest`) via `run-user-cmd`, runs mechanical audits via `audit`, and writes `REPORT.md`.

---

## Skill & Feature Coverage Matrix

| Feature / Skill | DE (`Maya`) | DS (`Lucas`) | MLE (`Priya`) |
|---|---|---|---|
| `research` (`quick`) | — | Yes | — |
| `brainstorm` | Yes | Yes | Yes |
| `spec` (new + extend + `context.md`) | Yes (`01-` pipeline) | Yes (`01-` EDA, `02-` modeling) | Yes (`01-` serving) |
| `code` | `src/`, `pipelines/`, `tests/` | `notebooks/py/*.py` ↔ `.ipynb` | `src/`, `apps/`, `tests/` |
| `report` | Yes | — | — |
| `presentation` (`auto`) | — | Yes | — |
| Cross-session pickup (fresh `--session`) | Yes | Yes | Yes |
| Hooks (`SessionStart`, `PostToolUse`, `Stop`) & `.env`/`.ipynb` guards | Yes | Yes | Yes |

---

## Running an Eval

Open a fresh chat in this repository and ask naturally:

- **Single role (standalone):**
  - `"execute evals/scenarios/de-experiment-test.md"`
  - `"execute evals/scenarios/ds-experiment-test.md"` *(auto-seeds curated data fallback)*
  - `"execute evals/scenarios/mle-experiment-test.md"` *(auto-seeds baseline model fallback)*
- **Full end-to-end chain (DE → DS → MLE on real handoffs):**
  - `"execute evals/scenarios/e2e-experiment-test.md"`

---

## Evidence Bundle Layout & Git Tracking (`evals/runs/<run-id>/`)

```text
evals/runs/<run-id>/
├── shared/                   # [git-ignored] reproducible raw/curated/models/production artifacts
├── workspaces/               # [git-ignored] isolated per-role throwaway clones (.git, .venv, code)
└── evidence/
    ├── E2E_REPORT.md         # [committed] cross-role synthesis (from e2e-experiment-test.md)
    └── <role>/
        ├── raw/              # [git-ignored] verbose CLI stream-json & command logs
        ├── sessions.json     # [committed] session IDs & turn/command counters
        ├── transcript.md     # [committed] full human-readable conversation + tool trace
        ├── audit.json        # [committed] mechanical check & boundary audit output
        └── REPORT.md         # [committed] scorecard, friction log & qualitative review
```

Only the lightweight reproduction records and proof (`REPORT.md`, `E2E_REPORT.md`, `audit.json`, `transcript.md`, `sessions.json`) are tracked by Git; throwaway sandboxes, generated datasets/models, and raw stream dumps are excluded in `.gitignore`.

---

## Harness Unit Tests (Offline)

Verify the dataset generator and harness plumbing without calling any LLM:

```bash
python3 -m unittest discover -s evals/runner -p "test_*.py" -v
```
