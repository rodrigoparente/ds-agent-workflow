# Data Science & MLE Workflow Starter Pack (`ds-starter-pack`)

A lightweight, spec-driven framework for Data Science and ML Engineering projects paired with AI coding assistants (Google Antigravity, Claude Code, Cursor).

$$\textbf{Brainstorm} \longrightarrow \textbf{Spec} \longleftrightarrow \textbf{Code} \longrightarrow \textbf{Run}$$

*(Optional add-on skills: `research`, `report`, and `presentation`; ML playbook: `crisp-ml`.)*

---

## Key Design Choices

- **3-Layer Control Architecture:** Separates mechanical guardrails (`.agents/hooks/`, `.agents/tools/`), a single contract ([AGENTS.md](AGENTS.md)), and focused skills (`.agents/skills/`).
- **2-Tier Execution Control:** Agents may inspect `data/`, run read-only probes, run static checks and `pytest`, and `uv add` spec-approved packages—while **you control** entrypoints, training/sweeps, mutating external calls, unapproved dependencies, and destructive git/fs ops ([AGENTS.md](AGENTS.md)).
- **Predictable Layout with Explicit Exceptions:** Role-based folders created lazily as needed (`notebooks/`, `src/`, `tests/`, `specs/`). Standard layout is default; genuine exceptions are proposed in `specs/<NN-name>.md` for approval.
- **Self-Contained, Git-Friendly Notebooks ([Jupytext](https://jupytext.readthedocs.io/) + [nbstripout](https://github.com/kynan/nbstripout) + [uv](https://docs.astral.sh/uv/)):** Agents edit `notebooks/py/<NN-name>.py` synced to `notebooks/<NN-name>.ipynb` via `check_notebook.py` (enforcing Ruff, opening markdown header, no live `# %pip install`, and `.ipynb` sync; warning on missing `# # %pip install` entries or bare relative paths). `nbstripout` strips outputs on Git commit/diff while keeping disk outputs for `nb_summary.py`.
- **Stage-Gated, Contract-First Workflow:** One stage per turn (`brainstorm` → `spec` → `code` → `run`, plus optional `research`, `report`, `presentation`). The spec is approved once; later changes are proposed in chat (`Section: old → new`) and applied only after you confirm. Each code handoff walks `## Checks` (✅ verified, ⏳ needs your run, ❌ not done, ⚠️ blocked), with `specs/context.md` as the project overview.
- **Cross-Agent Lifecycle Hooks:** Shared `.agents/hooks/` run in **Google Antigravity** (`.agents/hooks.json`) and **Claude Code** (`.claude/settings.json`), with `.agents/skills/` also discovered by Cursor.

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
# (Note: `uv add <pkg>` re-syncs default deps, so re-run `uv sync --extra docs` afterward if needed)
# uv sync --extra docs

# 3. Activate the nbstripout Git filter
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
specs/          <NN-name>.md (draft | approved | done) & context.md (project overview)
notebooks/      self-contained experiments (notebooks/py/<NN-name>.py ↔ notebooks/<NN-name>.ipynb)
src/            reusable Python code & thin runnable scripts/apps (features, training, scoring, APIs)
tests/          focused contract, smoke & regression tests (test_<name>.py)
models/         saved model weights & artifacts, e.g., .joblib/.pt/.onnx (git-ignored)
data/           local datasets, run logs, & outputs (git-ignored)
docs/           figures/ (plus optional reports/, presentations/, research/)
```

---

## Workflow & Skills

Skills live in `.agents/skills/` (linked at `.claude/skills`); full agent rules and handoff boundaries are in [AGENTS.md](AGENTS.md).

### Core Workflow

| Stage | Skill | Deliverable | Owner |
|---|---|---|---|
| **1. Brainstorm** | `brainstorm` | Multi-turn discovery grounded in `data/`, 2–3 compared approaches, and a multi-spec `Roadmap` in `specs/context.md` when work spans phases | Collaborative |
| **2. Spec** | `spec` | Auditable `specs/<NN-name>.md` with 4 sections—Goal & Scope, Data & Contracts, Approach, Checks (`draft`, approved explicitly by user) | Collaborative |
| **3. Code** | `code` | Simple, auditable `notebooks/py/<NN-name>.py` ↔ `.ipynb`, `src/`, `tests/`, plus a handoff that walks every spec check | Agent |
| **4. Run** | *User executes* | Full runs in `notebooks/`, `src/`, `models/`, `data/` | **User** |

Approval (`draft` → `approved`) happens once; later spec changes are proposed in chat and applied only with your yes. Closeout (`Status: done`, adding the spec to `Work So Far` and removing it from `Roadmap` in `specs/context.md`) happens once you confirm the spec is finished (in chat, via `report`, or before starting the next spec).

### Optional Add-On Skills

| Skill | Purpose | Deliverable | Dependency Extra |
|---|---|---|---|
| `research` | Literature, method, or tool deep-dive brief | `docs/research/<NN-name>.md` | — |
| `report` | Verified summary report from executed runs (`.docx` on request) | `docs/reports/<NN-name>.md` | `--extra docs` (`.docx` only) |
| `presentation` | Editable `.pptx` slide deck with presenter or study notes | `docs/presentations/<name>.pptx` (`json/<name>.json`) | `--extra docs` |

### CRISP-ML(Q) Playbook

`crisp-ml` (`.agents/skills/crisp-ml/`) is a companion ML methodology skill consulted *inside* `brainstorm`, `spec`, `code`, or `report` (never standalone). It loads only the 1–2 phase references relevant to the task—`01-business-data`, `02-data-preparation`, `03-model-engineering`, `04-ml-qa`, `05-deployment`, `06-monitoring`—to sharpen framing, traps, and `## Checks`.

---

## Lifecycle Hooks & Permissions

- **`pre_tool.py` (`PreToolUse` in Antigravity and Claude Code):** Blocks direct read/edit/write access to `.env*` (except `.env.example`/`.env.template`), `~/.ssh/**`, and raw `notebooks/**/*.ipynb` (and prompts for outside-workspace paths in Antigravity, allowing read-only `/tmp/deck` slide previews).
- **`post_edit.py` (`PostToolUse`):** Runs `check_notebook.py` on `notebooks/py/*.py` (surfacing both errors and warnings) and `ruff check --fix` + `ruff format` on all other `.py` edits, surfacing feedback immediately in both Claude Code and Antigravity (skips quietly if tools aren't installed yet).
- **`session_start.py` (`SessionStart`, read-only):** Warns if workspace tooling (`ruff`, `jupytext`, `pytest`, `nbstripout`) or the `nbstripout` Git filter is missing, notes `specs/context.md` when present, and lists any open specs (`draft` / `approved`) in `specs/`.
