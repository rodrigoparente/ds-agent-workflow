---
name: research
description: "Use when asked to learn about, compare, or investigate an external concept, method, paper, library, tool, or domain topic rather than exploring this repository or changing project code."
---

# Research

Writes a cited brief in `docs/research/<name>.md` (match the user's language unless asked otherwise). Modes: `quick` (fast web search) or `deep` (web + academic papers).

## Process

1. **Interview & scope (HARD GATE):**
   Do **not** run web searches, run `papers.py`, or create `docs/research/<name>.md` until this step is done.
   - Ask 1 short round of structured questions (recommended option first) for anything not yet stated:
     - **Goal:** What the user will do with it (e.g., learn, decide, build, write, teach).
     - **Focus & level:** Specific angles, constraints, or current background.
     - **Mode:** `quick` or `deep` — **never silently default** when unstated.
   - Never invent the goal or question. After the user replies:
     - **`quick`:** Name the target file `docs/research/<name>.md` in 1 line and go straight to Step 2 (no second confirmation).
     - **`deep`:** Share a 3–4 line plan in **plain text** (key questions/subtopics + proposed `docs/research/<name>.md`, inviting a rename) and wait for confirmation before searching.

2. **Research:**
   - **Primary sources, not snippets:** Read official docs, original posts, and papers. Cross-check key claims with parallel searches, number sources (`[1]`, `[2]`, ...) as you go, and cover needed foundations.
   - **`quick`:** ~4–6 strong web sources (2–3 parallel searches).
   - **`deep`:** Everything in `quick`, plus deeper primary sources—academic papers via `papers.py` for ML/scientific topics, or primary engineering sources (e.g., official specs, RFCs, benchmarks, postmortems) for tools/systems:
     - `uv run --no-sync python .agents/skills/research/scripts/papers.py search "query" --limit 10` (Semantic Scholar)
     - `uv run --no-sync python .agents/skills/research/scripts/papers.py search "query" --source arxiv` (arXiv)
     Read full texts rather than relying on snippets or abstracts alone (for arXiv, try `https://arxiv.org/html/<id>`, or fall back to `/abs/<id>`). Aim for ~15–25 cross-checked sources as the topic warrants.

3. **Write `docs/research/<name>.md`:**
   Create `docs/research/` if needed. Read `references/storyline.md` and follow its structure, citation rules, and length targets.

## Red Flags — STOP

- Running web searches or `papers.py` before finishing Step 1, or silently defaulting `quick`/`deep`.
- Citing search snippets or memory without opening the source (mark `(abstract only)` if only the abstract was read).
- Skipping the 3–4 line plan confirmation in `deep` mode.

## Exit Gate

- Share the file path and a 2–3 line summary in plain text, then **stop**.
