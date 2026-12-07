---
name: research
description: "Researches an external concept, method, paper, library, tool, or domain topic and writes a cited brief to docs/research/<name>.md, in quick (web) or deep (web plus papers) mode. Use when asked to learn about, compare, or investigate something outside this repository rather than explore the repo or change project code."
---

# Research

Write a cited brief in `docs/research/<name>.md`, in the user's language unless told otherwise. Modes: `quick` (fast web search) or `deep` (web plus academic papers). The brief is for the user to read; it does not feed a spec automatically.

## Process

1. **Interview and scope (hard gate).** Do not search, run `papers.py`, or create the file until this step is done, because the goal decides what is worth reading.
   - Ask one short round of structured questions (recommended option first) for anything not already stated:
     - **Goal:** what the user will do with it (e.g., learn, decide, build, write, teach).
     - **Focus and level:** specific angles, constraints, current background.
     - **Mode:** `quick` or `deep`. Never default silently.
   - Never invent the goal or question. After the user replies:
     - `quick`: name the target `docs/research/<name>.md` in one line and go to step 2.
     - `deep`: share a 3-4 line plan in plain text (key questions, proposed file name, inviting a rename) and wait for confirmation before searching.

2. **Research.** Read primary sources (e.g., official docs, original posts, papers), not snippets. Cross-check key claims with parallel searches, number sources `[1]`, `[2]` as you go, and cover needed foundations.
   - `quick`: about 4-6 strong web sources from 2-3 parallel searches.
   - `deep`: everything in `quick`, plus academic papers for ML or scientific topics, or primary engineering sources (e.g., specs, RFCs, benchmarks, postmortems) for tools and systems:
     - `uv run --no-sync python .agents/skills/research/scripts/papers.py search "query" --limit 10` (Semantic Scholar)
     - `uv run --no-sync python .agents/skills/research/scripts/papers.py search "query" --source arxiv` (arXiv)

     Read full texts, not abstracts alone (for arXiv try `https://arxiv.org/html/<id>`, falling back to `/abs/<id>`). Aim for about 15-25 cross-checked sources, as the topic warrants.

3. **Write `docs/research/<name>.md`.** Create the folder if needed. Read `references/storyline.md` and follow its structure, citation rules, and length targets.

## Red Flags

- Searching or running `papers.py` before step 1 is done, or defaulting silently to `quick` or `deep`.
- Citing snippets or memory without opening the source (mark `(abstract only)` if only the abstract was read).
- Skipping the plan confirmation in `deep` mode.

## Exit Gate

Share the file path and a 2-3 line summary in plain text, then stop.
