# Data Science, MLE & DE Workflow Starter Pack (`ds-starter-pack`)

A lightweight, spec-driven framework for Data Science, ML Engineering, and Data Engineering projects paired with AI coding assistants (Google Antigravity, Claude Code, Cursor).

$$\textbf{Brainstorm} \longrightarrow \textbf{Spec} \longleftrightarrow \textbf{Code (+ Verify)} \longrightarrow \textbf{Run}$$

*(Optional add-on skills: `debug`, `review`, `research`, `report`, and `presentation`.)*

---

## Key Design Choices

- **3-Layer Control Architecture:** Clear separation between mechanical guardrails (`.agents/hooks/` and `.agents/tools/`), a single-source-of-truth contract ([AGENTS.md](AGENTS.md)), and craft-focused skills (`.agents/skills/`) with single-source-of-truth rules and no redundant cross-skill boilerplate.
- **2-Tier Execution Control:** Boundaries match real risk. The agent may freely inspect/profile `data/` (e.g., schemas, sizes, distributions, small samples), run `uv run --no-sync ruff`/`.agents/` static tools, and write/run a few focused `pytest` contract/smoke tests in `tests/` on small synthetic fixtures when reusable logic, pipelines, or APIs warrant them—while **you control** executing project entrypoints (`notebooks/`, `pipelines/`, `apps/`), model training/sweeps, external/DB writes, environment changes, and destructive git/filesystem ops.
- **Predictable Layout with Explicit Exceptions:** Separates code cleanly by execution role into lazy folders created only as needed (`notebooks/`, `src/`, `pipelines/`, `apps/`, `tests/`, `specs/`). Standard layout is the default so work stays auditable; if a task genuinely doesn't fit, exceptions are proposed explicitly in `specs/<NN-name>.md` for your approval.
- **Self-Contained, Git-Friendly Notebooks ([Jupytext](https://jupytext.readthedocs.io/) + [nbstripout](https://github.com/kynan/nbstripout) + [uv](https://docs.astral.sh/uv/)):** Agents edit flat Python percent files in `notebooks/py/<NN-name>.py` synced to `notebooks/<NN-name>.ipynb` via `check_notebook.py` (enforcing formatting, `ROOT`-anchored paths, `# # %pip install` completeness, and markdown headers). `nbstripout` strips outputs on Git commit/diff while keeping executed outputs on disk for `nb_summary.py`.
- **Interactive Brainstorm → Auditable Spec → Simple Code Workflow:**
  - *One stage per turn:* Every stage (`brainstorm` → `spec` → `code` → `run`) ends with an explicit exit gate for your review—agents never auto-advance between stages.
  - *Multi-turn Brainstorm:* Interactive discovery dialogue (1–2 sharp questions per turn, grounded in `data/` profiling) that challenges assumptions and converges to 2–3 concrete options starting with the simplest viable option.
  - *Auditable, Contract-First Specs:* Every code change goes through an approved `specs/<NN-name>.md` (`draft | approved | done`) capturing clear goals and success criteria, **Data & Contracts**, **Approach & Execution Order**, pinned **Failure Modes & Edge Cases**, task-relevant risk checks (e.g., leakage, fan-out, idempotency, or parity), and **Out of scope** boundaries.
  - *Simple Code, Pragmatic Checks & Epistemic Rigor:* `code` enforces flat, readable code, fail-fast inline `assert`s (notebooks) or focused contract/smoke tests (`src/`/`pipelines/`/`apps/`), fresh post-edit verification, and spec-sync callouts; `debug` and `review` provide read-only root-cause diagnosis and clean-slate audits; `report` delivers decision-first summaries grounded strictly in observed outputs and updates `specs/context.md`.
- **Cross-Agent Lifecycle Hooks:** Shared `.agents/hooks/` run across **Google Antigravity** (`.agents/hooks.json`), **Claude Code** (`.claude/settings.json`), and **Cursor** (which imports `.claude/settings.json` and `.agents/skills/`).

---

## Starting a New Project from This Template

**Prerequisite:** Install [`uv`](https://docs.astral.sh/uv/getting-started/installation/) if you don't have it yet (no pre-installed Python needed):

- **macOS / Linux:** `curl -LsSf https://astral.sh/uv/install.sh | sh` (or `brew install uv`)
- **Windows (PowerShell):** `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"` *(run `git config --global core.symlinks true` before cloning so `.claude/skills` stays symlinked)*

```bash
# 1. Clone into your new project folder with a fresh Git history
git clone <template-repo-url> my-ds-project && cd my-ds-project
rm -rf .git && git init

# 2. Install base workspace tooling (JupyterLab, Jupytext, nbstripout, Ruff, Pytest)
uv sync
# Optional: include --extra docs if you want python-pptx & pypandoc-binary for reports/decks
# uv sync --extra docs

# 3. Activate the nbstripout Git filter (also runs automatically on agent SessionStart)
uv run nbstripout --install

# 4. Launch JupyterLab to run notebooks interactively
uv run jupyter lab
```

Open the repository in your AI assistant and ask in plain language:
- *"Let's brainstorm how to approach dataset X / problem Y"*
- *"Write a spec to explore the data in table X"*
- *"Let's build a baseline model and evaluate it"*
- *"Design an idempotent pipeline in `pipelines/` for daily scoring"*

---

## Repository Layout

```text
specs/          <NN-name>.md (draft | approved | done) & context.md (living snapshot)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable, importable core logic (transforms, features, models, schemas)
pipelines/      runnable batch jobs, ETL/training scripts, & orchestrator DAGs
apps/           interactive & serving entrypoints (FastAPI APIs, Streamlit dashboards)
tests/          focused contract, smoke & regression tests (test_<name>.py)
models/         serialized models & artifacts (git-ignored)
data/           local datasets, run logs, & outputs (git-ignored)
docs/           figures/ (plus optional reports/, presentations/, research/)
```

---

## Workflow & Skills

Skills live in `.agents/skills/` (linked at `.claude/skills`); full agent rules and handoff boundaries are in [AGENTS.md](AGENTS.md).

### Core Workflow

| Stage | Skill | Deliverable | Owner |
|---|---|---|---|
| **1. Brainstorm** | `brainstorm` | Multi-turn discovery grounded in `data/`, clarified decisions, 2–3 compared approaches | Collaborative |
| **2. Spec** | `spec` | Auditable `specs/<NN-name>.md` (`draft` → `approved`) | Collaborative |
| **3. Code (+ Verify)** | `code` | Simple, auditable `notebooks/py/<NN-name>.py` ↔ `.ipynb`, `src/`, `pipelines/`, `apps/`, `tests/` | Agent |
| **4. Run** | *User executes* | Full runs in `notebooks/`, `pipelines/`, `apps/`, `models/`, `data/` (+ `done` & `specs/context.md` closeout) | **User** |

### Optional Add-On Skills

| Skill | Purpose | Deliverable | Dependency Extra |
|---|---|---|---|
| `debug` | Read-only root-cause investigation for errors, data anomalies, or unexpected metrics | Confirmed root cause + source fix proposal | — |
| `review` | Read-only audit of code/notebooks/diffs or verification of external PR feedback | Graded findings (`Critical`/`Important`/`Minor`) or feedback triage | — |
| `research` | Literature, method, or tool deep-dive brief | `docs/research/<name>.md` | — |
| `report` | Verified summary report from executed runs (`.docx` on request) | `docs/reports/<NN-name>.md` | `--extra docs` (`.docx` only) |
| `presentation` | Executive `.pptx` slide deck with presenter notes | `docs/presentations/<name>/<name>.pptx` | `--extra docs` |

---

## Lifecycle Hooks & Permissions

- **`lint.py` (`PostToolUse`):** Runs `check_notebook.py` on `notebooks/py/*.py` edits (`ruff format`, `ruff check`, `# # %pip` + `importlib.metadata` package checks, `ROOT`-anchored path checks, first-cell markdown header, `.ipynb` sync) and `ruff format` + `ruff check` on all other `.py` edits.
- **`stop_tests.py` (`Stop`):** Catches unresolved Python/notebook lint issues on `Stop` in Antigravity and runs `pytest -x -q` before finishing when Python files under `src/`, `pipelines/`, `apps/`, `tests/`, or `.agents/{hooks,tools,skills}/` changed.
- **`session_start.py` (`SessionStart`):** Injects active Git branch, spec statuses (`draft | approved | done`), living `specs/context.md` presence, and next `NN-` prefix, installs the `nbstripout` Git filter, and warns if workspace tooling is missing.
- **Permissions (`.claude/settings.json`):** Keeps shell execution open for fast data inspection and focused `pytest` checks while denying direct `Read`/`Edit` access to `.env*`, `~/.ssh/**`, and raw `notebooks/*.ipynb` (Claude Code covers all file edits under `Edit`).
