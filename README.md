# Data Science, MLE & DE Workflow Starter Pack (`ds-starter-pack`)

A lightweight, spec-driven framework for Data Science, ML Engineering, and Data Engineering projects paired with AI coding assistants (Google Antigravity, Claude Code, Cursor).

$$\textbf{Brainstorm} \longrightarrow \textbf{Spec} \longleftrightarrow \textbf{Code} \longrightarrow \textbf{Run}$$

*(Optional add-on skills: `research`, `report`, and `presentation`.)*

---

## Key Design Choices

- **3-Layer Control Architecture:** Clear separation between mechanical guardrails (`.agents/hooks/` and `.agents/tools/`), a single-source-of-truth contract ([AGENTS.md](AGENTS.md)), and craft-focused skills (`.agents/skills/`) with no redundant cross-skill boilerplate.
- **2-Tier Execution Control:** Agents may freely inspect `data/`, run read-only probes, run static checks and focused `pytest` contract tests in `tests/`, and install spec-approved packages via `uv add`—while **you control** running entrypoints, training/sweeps, mutating external calls, unapproved dependency changes, and destructive git/filesystem ops (full boundary rules in [AGENTS.md](AGENTS.md)).
- **Predictable Layout with Explicit Exceptions:** Separates code cleanly by role into lazy folders created only as needed (`notebooks/`, `src/`, `tests/`, `specs/`). Standard layout is the default so work stays auditable; if a task genuinely doesn't fit, exceptions are proposed explicitly in `specs/<NN-name>.md` for your approval.
- **Self-Contained, Git-Friendly Notebooks ([Jupytext](https://jupytext.readthedocs.io/) + [nbstripout](https://github.com/kynan/nbstripout) + [uv](https://docs.astral.sh/uv/)):** Agents edit flat Python percent files in `notebooks/py/<NN-name>.py` synced to `notebooks/<NN-name>.ipynb` via `check_notebook.py` (enforcing formatting, `ROOT`-anchored paths, `# # %pip install` completeness, and markdown headers). `nbstripout` strips outputs on Git commit/diff while keeping executed outputs on disk for `nb_summary.py`.
- **Stage-Gated, Contract-First Workflow:** One stage per turn (`brainstorm` → `spec` → `code` → `run`, plus optional `research`, `report`, `presentation`), with explicit user approval between stages, evidence-first checks, and `specs/context.md` kept as a short living snapshot (see `Workflow & Skills` below).
- **Cross-Agent Lifecycle Hooks:** Shared `.agents/hooks/` run across **Google Antigravity** (`.agents/hooks.json`), **Claude Code** (`.claude/settings.json`), and **Cursor** (which imports `.claude/settings.json` and `.agents/skills/`).

---

## Starting a New Project from This Template

**Prerequisites:** Linux, macOS, or WSL with [`uv`](https://docs.astral.sh/uv/getting-started/installation/) (plus `python3` for lifecycle hooks):

- **macOS / Linux / WSL:** `curl -LsSf https://astral.sh/uv/install.sh | sh` (or `brew install uv`)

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
- *"Design an idempotent pipeline in `src/` for daily scoring"*

---

## Repository Layout

```text
specs/          <NN-name>.md (draft | approved | done) & context.md (living snapshot)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable Python code & thin runnable scripts/apps (features, training, ETL, APIs)
tests/          focused contract, smoke & regression tests (test_<name>.py)
models/         saved model weights & artifacts, e.g. .joblib/.pt/.onnx (git-ignored)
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
| **2. Spec** | `spec` | Auditable `specs/<NN-name>.md` (`draft`, approved explicitly by user) | Collaborative |
| **3. Code** | `code` | Simple, auditable `notebooks/py/<NN-name>.py` ↔ `.ipynb`, `src/`, `tests/` | Agent |
| **4. Run** | *User executes* | Full runs in `notebooks/`, `src/`, `models/`, `data/` | **User** |

Approval (`draft` → `approved`) and closeout (`Status: done`, verification checkbox, and `specs/context.md` refresh) are handled once you explicitly confirm (in chat, via `report`, or before starting the next spec).

### Optional Add-On Skills

| Skill | Purpose | Deliverable | Dependency Extra |
|---|---|---|---|
| `research` | Literature, method, or tool deep-dive brief | `docs/research/<name>.md` | — |
| `report` | Verified summary report from executed runs (`.docx` on request) | `docs/reports/<NN-name>.md` | `--extra docs` (`.docx` only) |
| `presentation` | Executive `.pptx` slide deck with presenter notes | `docs/presentations/<name>.pptx` (`json/<name>.json`) | `--extra docs` |

---

## Lifecycle Hooks & Permissions

- **`pre_tool.py` (`PreToolUse` in Antigravity) & `.claude/settings.json` (Claude Code / Cursor):** Block direct `Read`/`Edit` access to `.env*` (except `.env.example`/`.env.template`), `~/.ssh/**`, and raw `notebooks/**/*.ipynb`.
- **`post_edit.py` (`PostToolUse`):** Runs `check_notebook.py` on `notebooks/py/*.py` edits (`ruff check --fix`, `ruff format`, `# # %pip` + `importlib.metadata` package checks, `ROOT`-anchored path checks, first-cell markdown header, `.ipynb` sync), `ruff check --fix` + `ruff format` on all other `.py` edits, and `Status:` / `[OPEN]` validation on `specs/<NN-name>.md` edits, surfacing failures immediately in both Claude Code and Antigravity.
- **`stop_check.py` (`Stop`):** Runs `pytest -x -q` before finishing when Python files under `src/` or `tests/` changed.
- **`session_start.py` (`SessionStart`):** Installs the `nbstripout` Git filter if missing, warns if workspace tooling (`ruff`, `jupytext`, `pytest`, `nbstripout`) is not installed, and reports any open specs (`draft` / `approved`) in `specs/`.
