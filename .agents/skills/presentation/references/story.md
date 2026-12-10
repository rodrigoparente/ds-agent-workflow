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
| `statement` | One crisp thesis, pull-quote, or pivotal insight (`subtext`, `attribution`) | Core bottleneck, strategic shift, framing principle |
| `image` | A saved chart from `docs/figures/` that carries the message | Cohort retention curve, throughput over time, calibration plot |
| `image` + `bullets` | One saved chart paired with 2–4 concise takeaways | Funnel drop-off chart + top drivers |
| `images` | 2 saved figures side-by-side with captions | Before vs. after migration; train vs. validation curves |
| `stats` | 2–4 open headline KPIs (optional `delta` line) | Conversion, p95 latency, error rate with deltas |
| `callout` | Full-bleed split hero verdict/metric + 2–5 supporting takeaways | `-42% query cost` headline + key caveats |
| `bars` | On-canvas ranked horizontal bars (max 8 bars; optional `highlight`) | Benchmark comparison across engines or models |
| `compare` | 2–3 uniform open comparison columns (e.g., baseline vs. candidate) | Batch ETL vs. streaming; simple baseline vs. candidate |
| `table` | Exact cross-cuts across a few rows and columns (max 6 rows, 6 cols) | Metrics broken down by region, segment, or tier |
| `flow` | A 3–5 step pipeline, architecture, or modeling process | Ingest -> validate -> transform -> publish |
| `timeline` | 3–5 uniform sequential milestones or rollout phases (`phase`, `title`, `text`) | Prototype -> shadow run -> staged rollout -> cutover |
| `grid` | 2, 3, 4, or 6 uniform top-ruled items (`2x1`, `3x1`, `2x2`, `3x2`, optional `tag`) | 3 architecture options (`3x1`), risks & mitigations (`2x2`) |
| `code` | 1 snippet (max 14 lines; optional `highlight` line numbers, `start_line`, `tone`: `info` \| `bug` \| `fix`) or 2 snippets side-by-side | Buggy query vs. fixed query; fallback logic refactor |
| `code` + `bullets` | 1 code snippet on the left + 2–4 concise takeaways on the right | Highlighting a bottleneck or fix with key implications |

**Layout selection & visual consistency guardrails:**
- **Match theme & font pair to audience/topic:** Pick `"paper"` (warm editorial, default), `"swiss"` (crisp technical), `"forest"` (executive calm), `"midnight"` (full dark keynote), or `"ink"` (boardroom framed), pair with `"fonts"` (`"editorial"`, `"classic"`, `"modern"`, `"clean"`, `"humanist"`, or `{"heading": "...", "body": "...", "code": "..."}`), and optionally `"accent": "#RRGGBB"`.
- **Vary visual rhythm:** Avoid back-to-back identical layouts; weave in 1–2 tonal pacing beats (`"emphasis": "soft"` or `"accent"`, `statement`, or split-screen `callout`) so the deck stays engaging without jarring color jumps—reserve `"dark"` (or `"light"` on `midnight`) for rare deliberate contrast.
- **Visual consistency:** Sibling items in `compare`, `stats`, `grid`, `flow`, and `timeline` always follow one consistent pattern and palette—communicate status or recommendations through clear headings, subtitles, or `phase`/`tag` labels rather than mismatched backgrounds or extra colors (`bars` keeps optional `"highlight": true` for focal benchmark comparison; `code` keeps `"tone": "info" | "bug" | "fix"`).
- **Keep slide text crisp:** Aim for 1–2 lines per bullet, step, or grid item, and keep code lines under ~65 chars single (~48 chars when split). Put depth in presenter notes.
- **Match slots to items:** Never cram 3 distinct models or techniques into a 2-column `compare`—use a 3-column `compare`, a 3-item `grid` (`3x1`), or 1 slide per technique when each needs explanation.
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

- **Inline formatting:** Use `**bold**` (great for bullet/table lead-ins and accent phrase emphasis in `statement`) and `` `code` `` inside bullets, statements, flow, timeline, grid items, and table cells.
- **Deck theme, font pair, accent & per-slide emphasis:** Top-level `"theme"`: `"paper"` (warm editorial, default), `"swiss"` (technical white, alias `"light"`), `"forest"` (executive calm), `"midnight"` (full dark keynote), or `"ink"` (boardroom framed, alias `"framed"`). Top-level `"fonts"`: preset `"editorial"` (`Georgia` + `Calibri`), `"classic"` (`Georgia` + `Arial`), `"modern"` (`Arial` + `Arial`), `"clean"` (`Calibri` + `Calibri`), `"humanist"` (`Trebuchet MS` + `Calibri`), or `{"heading": "...", "body": "...", "code": "..."}`. Optional `"accent": "#RRGGBB"` overrides the theme accent; optional `"kicker"` overrides the eyebrow label; per-slide `"emphasis"`: `"default"` \| `"soft"` \| `"accent"` \| `"dark"` \| `"light"` adds pacing beats (`"soft"` and `"accent"` apply subtle tonal washes that harmonize with the deck; `"dark"` and `"light"` switch polarity); optional content `"subtitle"` adds a 1-line subtitle beneath the slide title.
- **Statement slide:** `"statement": "..."` or `{"text": "...", "subtext": "...", "attribution": "..."}`.
- **Single figure:** `"image": "docs/figures/01-baseline_roc.png"` (combine with `"bullets": [...]` for `image` + `bullets`)
- **Two figures:** `"images": [{"path": "docs/figures/01-baseline_a.png", "caption": "Baseline"}, {"path": "docs/figures/01-baseline_b.png", "caption": "Tuned"}]`
- **Stats KPIs:** `"stats": [{"value": "89.1%", "label": "Accuracy", "delta": "+8.0 pts"}]` (`delta` optional; all KPIs share the same typography and palette)
- **Grid items:** `"grid": [{"title": "...", "tag": "Solved", "text": "..."}]` (`tag` optional; all items share uniform top rules and tag styling)
- **Bars highlight:** Optional `"highlight": true` on a bar in `bars` distinguishes a single focal benchmark against neutral peers.
- **Code block(s):** `"code": {"title": "file.py", "tone": "info", "start_line": 10, "highlight": [12], "snippet": "..."}` (or `"lines": [...]`; pass a 2-item list for side-by-side, or pair 1 block with `"bullets"`)
- **Footer attribution:** `"source": "Held-out test set (n = 20,000)"`
- **Thanks fields:** `"thanks"` accepts optional `"title"`, `"subtitle"`, and `"contact"`.
