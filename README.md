# Data Science, MLE & DE Workflow Starter Pack (`ds-starter-pack`)

A lightweight, spec-driven framework for Data Science, ML Engineering, and Data Engineering projects paired with AI coding assistants (Google Antigravity, Claude Code, Cursor).

$$\textbf{Brainstorm} \longrightarrow \textbf{Spec} \longleftrightarrow \textbf{Code (+ Verify)} \longrightarrow \textbf{Run}$$

*(Optional add-on skills: `research`, `report`, and `presentation`.)*

---

## Key Design Choices

- **2-Tier Execution Control:** Boundaries match real risk. The agent may freely inspect/profile `data/` (schemas, grain, distributions, small samples), run `uv run --no-sync ruff`/`.agents/` static tools, and write/run targeted `pytest` tests in `tests/` (schemas, transforms, APIs)—while **you control** executing project entrypoints (`notebooks/`, `pipelines/`, `apps/`), model training/sweeps, external/DB writes, environment changes, and destructive git/filesystem ops.
- **Standard DS / MLE / DE Layout:** Separates code cleanly by execution role into lazy folders created only as needed: self-contained `notebooks/`, reusable importable `src/`, runnable batch/ETL/training `pipelines/` (including DAGs), thin serving `apps/`, `tests/`, and `specs/`.
- **Self-Contained, Git-Friendly Notebooks ([Jupytext](https://jupytext.readthedocs.io/) + [nbstripout](https://github.com/kynan/nbstripout) + [uv](https://docs.astral.sh/uv/)):** Agents edit flat Python percent files in `notebooks/py/<NN-name>.py` synced to `notebooks/<NN-name>.ipynb` via `check_notebook.py` (enforcing formatting, `ROOT`-anchored paths, `# # %pip install` completeness, and markdown headers). `nbstripout` strips outputs on Git commit/diff while keeping executed outputs on disk for `nb_summary.py`.
- **Brainstorm + Pipeline-First Spec Workflow ([OpenSpec](https://github.com/Fission-AI/OpenSpec) + [Superpowers](https://github.com/obra/superpowers) + [AI Hero](https://www.aihero.dev/)):**
  - *One stage per turn:* Every stage (`brainstorm` → `spec` → `code` → `run`) ends with a hard stop for your review—agents never chain stages automatically.
  - *Brainstorm first:* Inspects research, data, and code, clarifies open decisions, and compares 2–3 approaches whenever direction is open.
  - *Pipeline-first specs:* `specs/<NN-name>.md` (`draft | approved | done`) captures exact **Data & Contracts (grain)**, **Pipeline & Ordering** (split before stateful transforms), parameters, and **Out of scope** boundaries, with modular optional blocks for Modeling vs. System/Ops and a lean `specs/context.md` living snapshot.
  - *Spec-synced coding:* Specs pause at `draft` for your approval before `code` runs; `code` updates the spec on any discovered parameter/step change and finishes with a spec-compliance + simplicity audit.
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
tests/          unit & integration tests (test_<name>.py)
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
| **1. Brainstorm** | `brainstorm` | Context/data profile, clarified decisions, 2–3 compared approaches | Collaborative |
| **2. Spec** | `spec` | `specs/<NN-name>.md` (`+ specs/context.md`) | Collaborative |
| **3. Code (+ Verify)** | `code` | `notebooks/py/<NN-name>.py` $\leftrightarrow$ `.ipynb`, `src/`, `pipelines/`, `apps/`, `tests/` | Agent |
| **4. Run** | *User executes* | Full runs in `notebooks/`, `pipelines/`, `apps/`, `models/`, `data/` | **User** |

### Optional Add-On Skills

| Skill | Purpose | Deliverable | Dependency Extra |
|---|---|---|---|
| `research` | Literature, method, or tool deep-dive brief | `docs/research/<name>.md` | — |
| `report` | Verified summary report from executed runs (`.docx` on request) | `docs/reports/<NN-name>.md` | `--extra docs` (`.docx` only) |
| `presentation` | Executive `.pptx` slide deck with presenter notes | `docs/presentations/<name>/<name>.pptx` | `--extra docs` |

---

## Lifecycle Hooks & Permissions

- **`lint.py` (`PostToolUse`):** Runs `check_notebook.py` on `notebooks/py/*.py` edits (`ruff format`, `ruff check`, `# # %pip` + `importlib.metadata` package checks, `ROOT`-anchored path checks, first-cell markdown header, `.ipynb` sync) and `ruff format` + `ruff check` on all other `.py` edits.
- **`stop_tests.py` (`Stop`):** Catches unresolved Python/notebook lint issues on `Stop` in Antigravity and runs `pytest -x -q` before finishing when Python files under `src/`, `pipelines/`, `apps/`, `tests/`, or `.agents/{hooks,tools,skills}/` changed.
- **`session_start.py` (`SessionStart`):** Injects active Git branch, spec statuses (`draft | approved | done`), living `specs/context.md` presence, and next `NN-` prefix, installs the `nbstripout` Git filter, and warns if workspace tooling is missing.
- **Permissions (`.claude/settings.json`):** Keeps shell execution open for fast data inspection and targeted `pytest` tests while denying direct `Read`/`Edit` access to `.env*`, `~/.ssh/**`, and raw `notebooks/*.ipynb` (Claude Code covers all file edits under `Edit`).
