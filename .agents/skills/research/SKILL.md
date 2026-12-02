---
name: research
description: Explore concepts, methods, tools, or domain topics and write a cited storyline brief to docs/research/<name>.md (modes: quick web search or deep web + Semantic Scholar/arXiv). Use whenever the user wants to learn about or understand a subject—rather than analyzing project data or changing code.
---

# Research

Produces a cited storyline brief in `docs/research/<name>.md` (modes: `quick` web search in minutes, or `deep` web + academic papers; match the user's language unless requested otherwise).

## Process

1. **Interview & confirm scope (HARD GATE):**
   Do **not** run web searches, run `papers.py`, or create `docs/research/<name>.md` until alignment is confirmed.
   - Ask 1 short round of structured questions (recommended option first) for anything not already stated:
     - **Goal / Purpose:** what the user will do with it (learn, decide, build, write, teach)
     - **Focus & level:** specific angles, constraints, or current background
     - **Mode:** `quick` or `deep` — **never silently default** when unstated
   - Never invent the goal or question. After the user answers, share a concise 3–4 line scope recap (core questions, focus, chosen mode, and proposed `docs/research/<name>.md`, inviting a rename) in **plain text** and **wait for explicit user confirmation** before researching.
2. **Research:**
   - **Primary sources, not snippets:** Read official docs, original posts, and papers; cross-check key claims with parallel searches; number sources (`[1]`, `[2]`, ...) as you go and cover necessary foundations.
   - **`quick`:** ~4–6 high-signal web sources (2–3 parallel searches).
   - **`deep`:** Everything in `quick` plus papers via:
     - `python3 .agents/skills/research/scripts/papers.py search "query" --limit 10` (Semantic Scholar)
     - `python3 .agents/skills/research/scripts/papers.py search "query" --source arxiv` (arXiv)
     Start with surveys, then specific and foundational papers; triage abstracts, read full text via `https://arxiv.org/html/<id>` (fallback `/abs/<id>`); aim for 20+ sources.
3. **Write `docs/research/<name>.md`:**
   Create `docs/research/` if needed. Read `references/storyline.md` and follow its structure, uncertainty/citation rules, and length targets.
4. **Deliver & stop (HARD GATE):**
   Share the file path and a 2–3 line summary in plain text and **stop**. Never auto-start `brainstorm`, `spec`, `code`, or another skill.
