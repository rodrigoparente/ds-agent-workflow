# Story and slide rules

A deck is a story the audience can follow without reading ahead. Build it from the ground: start where the audience is, not where the report starts.

## The arc

| Section | Answers | Notes |
|---|---|---|
| Context | Why are we here? What do you need to know first? | Define the concepts the audience lacks, even if the report assumes them |
| Problem | What is wrong or missing, and why does it matter? | One problem, stated plainly |
| What we did | How did we approach it? | Simple to detailed; only the depth the audience needs |
| Results | What did we find? | Lead with the strongest finding |
| Conclusion | So what? | What it means, and what comes next if the user wants it |

Adapt section names and count to fit the story. Give each section divider a one-line subtitle: the question that section answers. For full decks, put a 3–5 line TL;DR right after the title, repeat the takeaway with the "so what" in the conclusion, and end with a `thanks` slide. Skip `agenda` and section dividers on short updates.

## One idea per slide

- **Title = clear topic label:** State *what the slide shows* in 2–6 words (1 line preferred, 2 max)—neither forced commentary nor a vague word. Let the evidence and presenter notes deliver the commentary.
  - Good: *"Application HTTP Statuses"*, *"Accuracy by Title Length"*, *"Multimodal Embedding Pipeline"*
  - Bad: *"Each status is triggered by a different condition"* (filler commentary) or *"Results"* (too vague)
- **One piece of evidence** backs it: pick the single layout that shows the idea best (only `image` + `bullets` or a single `code` block + `bullets` may be combined).
- Two ideas means two slides. A complex idea is built across several slides, one step each.
- No paragraphs on slides. Detail goes in the presenter notes.

## Choosing the evidence

| Evidence | Use for | Example slide |
|---|---|---|
| `bullets` | A few parallel points, reasons, or takeaways (max 5) | Why current ingest stalls; next-quarter priorities |
| `image` | A saved chart from `docs/figures/` that carries the message | Cohort retention curve, throughput over time, calibration plot |
| `image` + `bullets` | One saved chart paired with 2–4 concise takeaways | Funnel drop-off chart + top drivers |
| `images` | 2 saved figures side-by-side with captions | Before vs. after migration; train vs. validation curves |
| `stats` | 2–4 headline KPIs (optional `delta` line per card) | Conversion, p95 latency, error rate with deltas |
| `callout` | One hero verdict/metric card + 3–4 supporting bullets | `-42% query cost` headline + key caveats |
| `bars` | Horizontal ranked comparison (max 8 bars, `highlight` winner) | Benchmark comparison across engines or models |
| `compare` | 2–3 side-by-side cards (e.g., baseline vs. candidate, pros vs. cons) | Batch ETL vs. streaming; simple baseline vs. candidate |
| `table` | Exact cross-cuts across a few rows and columns (max 6 rows) | Metrics broken down by region, segment, or tier |
| `flow` | A 3–5 step pipeline, architecture, or modeling process | Ingest -> validate -> transform -> publish |
| `timeline` | 3–5 sequential iterations, milestones, or rollout phases | Prototype -> shadow run -> staged rollout -> cutover |
| `grid` | 2, 3, 4, or 6 structured cards (`2x1`, `3x1`, `2x2`, `3x2`, optional `tag`) | 3 architecture options (`3x1`), risks & mitigations (`2x2`) |
| `code` | 1 snippet (max 14 lines; optional `highlight` line numbers, `start_line`, `tone`: `info` \| `bug` \| `fix`) or 2 snippets side-by-side | Buggy query vs. fixed query; fallback logic refactor |
| `code` + `bullets` | 1 code snippet on the left + 2–4 concise takeaways on the right | Highlighting a bottleneck or fix with key implications |

**Layout selection guardrails:**
- **Match slots to items:** Never cram 3 distinct models or techniques into a 2-column `compare`—use a 3-column `compare`, a 3-card `grid` (`3x1`), or 1 slide per technique when each needs explanation.
- **Keep code readable:** Trim snippets to the 6–14 lines that matter and highlight only the 1–3 critical line numbers.
- **Give datasets & concepts text context:** Use `image` + `bullets` (or a context/`stats` slide before the chart) when introducing a dataset, split, or unfamiliar concept. Save bare `image` slides for self-explanatory charts whose message is clear from the title alone.

## Presenter notes

Write **actual spoken words the presenter can read aloud**—not stage directions or bullet summaries.

- **Length & voice:** 3–6 natural, conversational sentences per slide (spoken in 30–60 seconds).
- **Add what isn't on the slide:** Explain the reasoning or context behind the slide, surface important caveats or trade-offs, connect to the audience's decision, and transition naturally to the next slide.
- **Never write meta-instructions:** Avoid phrasing like *"Explain X"*, *"Quote these numbers"*, or *"Walk left to right"*. Write the exact explanation the speaker would say out loud.
- **Never repeat the slide verbatim:** Slides show the headline evidence; notes tell the story behind it.

## Length

Roughly one slide per 1–2 minutes of the allotted time. Fewer, clearer slides beat more.

## Figures from the report & `docs/figures/`

Reuse saved experiment figures whenever they carry the message better than text or tables. One figure per slide (`image`), or two comparable figures (`images`), with a title that clearly names what the chart shows (e.g., *"Monthly Retention by Cohort"* or *"Validation Error by Model"*). If one chart carries two distinct findings, show it on two slides with different titles and notes.

## JSON quick reference

See `assets/example.json` for `tldr`, `agenda`, `section`, `compare`, `flow`, `code`, `callout`, `stats`, `bars`, `table`, `grid`, `timeline`, `conclusion`, and `thanks`.

- **Deck order:** Typical full order is `title` → `[tldr]` → `[agenda]` → (`[section]` → content slides) × N → `conclusion` → `thanks` (keep `tldr`/`agenda`/`section` optional for short decks).
- **Section titles:** Do not prefix section titles with numbers (e.g., `1.`, `01`, `Section 1:`)—`deck.py` auto-numbers section dividers and the agenda.
- **Localization:** For non-English decks, override `title` (and `kicker`, where shown) on `tldr`, `agenda`, `section`, `conclusion`, and `thanks` (e.g., `"title": "Obrigado"`, `"kicker": "Seção"`).

Additional/optional fields:

- **Inline formatting:** Use `**bold**` (great for bullet/card lead-ins) and `` `code` `` inside bullets, cards, flow, timeline, and table cells.
- **Deck theme & kickers:** Optional top-level `"theme"`: `"light"` (default all-light Swiss minimal) or `"framed"` (deep-navy cover, section dividers, and thanks slide). Optional `"kicker"` overrides the eyebrow label above a slide title (auto-derived from section name or slide type by default).
- **Single figure:** `"image": "docs/figures/01-baseline_roc.png"` (combine with `"bullets": [...]` for `image` + `bullets`)
- **Two figures:** `"images": [{"path": "docs/figures/01-baseline_a.png", "caption": "Baseline"}, {"path": "docs/figures/01-baseline_b.png", "caption": "Tuned"}]`
- **Stats cards:** `"stats": [{"value": "89.1%", "label": "Accuracy", "delta": "+8.0 pts", "delta_tone": "pos"}]` (`delta` and `delta_tone`: `"info"` \| `"pos"` \| `"neg"` \| `"neutral"` are optional)
- **Grid cards:** `"grid": [{"title": "...", "tag": "Solved", "tag_tone": "ok", "text": "..."}]` (`tag` and `tag_tone`: `"info"` \| `"ok"` \| `"warn"` \| `"risk"` \| `"neutral"` are optional)
- **Code block(s):** `"code": {"title": "file.py", "tone": "info", "start_line": 10, "highlight": [12], "snippet": "..."}` (or `"lines": [...]`; pass a 2-item list for side-by-side, or pair 1 block with `"bullets"`)
- **Footer attribution:** `"source": "Held-out test set (n = 20,000)"`
- **Thanks fields:** `"thanks"` accepts optional `"title"`, `"subtitle"`, and `"contact"`.
