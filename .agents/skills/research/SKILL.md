---
name: research
description: "Use when asked to learn about, compare, or investigate an external concept, method, paper, library, tool, or domain topic rather than exploring this repository or changing project code."
---

# Research

Produces a cited storyline brief in `docs/research/<name>.md` (modes: `quick` web search in minutes, or `deep` web + academic papers; match the user's language unless requested otherwise).

## Process

1. **Interview & scope (HARD GATE):**
   Do **not** run web searches, run `papers.py`, or create `docs/research/<name>.md` before completing the interview.
   - Ask 1 short round of structured questions (recommended option first) for anything not already stated:
     - **Goal / Purpose:** what the user will do with it (learn, decide, build, write, teach)
     - **Focus & level:** specific angles, constraints, or current background
     - **Mode:** `quick` or `deep` — **never silently default** when unstated
   - Never invent the goal or question. Once the user answers:
     - **`quick`:** State the target file `docs/research/<name>.md` in 1 line and proceed directly to Step 2 (do not repeat the user's answers for a second confirmation).
     - **`deep`:** Present a concise 3–4 line research plan (specific questions and subtopics you will investigate + proposed `docs/research/<name>.md`, inviting a rename) in **plain text** and wait for confirmation before launching the full deep search.
2. **Research:**
   - **Primary sources, not snippets:** Read official docs, original posts, and papers; cross-check key claims with parallel searches; number sources (`[1]`, `[2]`, ...) as you go and cover necessary foundations.
   - **`quick`:** ~4–6 high-signal web sources (2–3 parallel searches).
   - **`deep`:** Everything in `quick` plus deeper primary literature appropriate to the topic—academic papers via `papers.py` for scientific/ML subjects, or official specs, RFCs, benchmarks, and engineering postmortems for tools/systems:
     - `uv run --no-sync python .agents/skills/research/scripts/papers.py search "query" --limit 10` (Semantic Scholar)
     - `uv run --no-sync python .agents/skills/research/scripts/papers.py search "query" --source arxiv` (arXiv)
     Read full texts rather than relying on snippets or abstracts alone (for arXiv, try `https://arxiv.org/html/<id>`, fallback `/abs/<id>`); aim for thorough cross-checked coverage (~15–25 sources as the topic warrants).
3. **Write `docs/research/<name>.md`:**
   Create `docs/research/` if needed. Read `references/storyline.md` and follow its structure, uncertainty/citation rules, and length targets.

## Red Flags — STOP

- Running web searches or `papers.py` before finishing Step 1 interview, or silently defaulting `quick`/`deep`.
- Citing from search snippets or memory without opening the source (or marking `(abstract only)`).
- Skipping the 3–4 line plan confirmation in `deep` mode.

## Exit Gate

- Share the file path and a 2–3 line summary in plain text and **stop**.
