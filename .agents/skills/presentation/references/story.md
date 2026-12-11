# Story and slide rules

A deck is a story the audience can follow without reading ahead. Start where the listeners or readers are—whether you are teaching a concept, reviewing a paper, sharing a project update, or pitching a decision.

## Choosing the arc

Pick an arc that fits the goal and audience; adapt section names and skip `summary`/`tldr`, `agenda`, `section`, or `thanks` whenever a shorter or flatter flow works better.

| Goal | Example arc |
|---|---|
| **Study / Teaching** | Intuition & motivation → Core definitions → How it works (step by step) → Worked example → Pitfalls & takeaways |
| **Project / Results** | Context → Problem → Approach → Key results & trade-offs → Next steps |
| **Proposal / Decision** | Recommendation up front (`summary`/`tldr`) → Why now → Options compared → Plan & risks → Decision needed |

Give each `section` divider a one-line `subtitle` (the question that section answers). On full talks or decision decks, opening with `summary`/`tldr` and closing with `conclusion` + `thanks` keeps the takeaway sharp; on study notes or short updates, jump straight into the material if that reads cleaner.

## One idea per slide

- **Title = clear topic label:** State *what the slide shows* in 2–6 words (1 line preferred, 2 max)—neither filler commentary nor a vague single word.
  - Good: *"How Scaled Dot-Product Attention Works"*, *"Accuracy by Title Length"*, *"Staged Rollout Plan"*
  - Bad: *"Each step transforms the vector slightly"* (filler commentary) or *"Results"* (too vague)
- **One focal layout per slide:** Pick the single component that conveys the idea best, or pair `bullets` with `image`, `code`, `stats`, or `table`.
- **Two ideas means two slides:** Build complex concepts or algorithms across consecutive slides, one step at a time.
- **Keep text scannable:** Use concise bullets or short 2–3 line `text` blocks instead of walls of prose. Put deeper background or spoken nuance in `notes`.

## Choosing the evidence

| Evidence | Use for | Example slide |
|---|---|---|
| `bullets` | Classic `•` bullet points (up to 7 items; optional `lead` sentence and 2nd-level `sub` bullets) | Concept breakdown, study takeaways, key drivers, next steps |
| `numbered` | Editorial `01` / `02` / `03` ruled rows for ordered points or headline takeaways (max 6) | Top 3 takeaways, ordered principles, ranked findings |
| `text` | Short prose (1–4 paragraphs) or 1–3 labeled `{"title", "text"}` concept blocks | Definitions, intuition, theorem/paper framing, design principles |
| `statement` | One crisp thesis, definition, or pull-quote (`subtext`, `attribution`) | Core intuition, pivotal shift, guiding principle |
| `callout` | Split hero verdict or key number + 2–5 supporting bullets | `-42% query cost` + caveats; core formula/claim + implications |
| `compare` | 2–3 uniform comparison columns (`title`, optional `subtitle`, `bullets`) | Baseline vs. candidate; supervised vs. self-supervised |
| `grid` | 2, 3, 4, or 6 uniform top-ruled cards (`2x1`, `3x1`, `2x2`, `3x2`, optional `tag`) | 3 model families (`3x1`), risks & mitigations (`2x2`) |
| `flow` | 3–5 sequential steps, pipelines, algorithms, or rollout milestones (`title`/`label`, `text`, optional `phase` eyebrow) | Forward pass steps; ETL pipeline; staged rollout (`phase`: `Weeks 1-2`) |
| `stats` | 2–4 open headline metrics (`value`, `label`, optional `delta`) | Accuracy, p95 latency, sample size with deltas |
| `bars` | On-canvas ranked horizontal bars (max 8 bars; optional `highlight`) | Benchmark comparison across models or cohorts |
| `table` | Exact cross-cuts across a few rows and columns (max 6 rows, 6 cols) | Complexity comparison, metrics by segment or ablation |
| `image` / `images` | 1 saved chart/diagram (`path` + optional `caption`) or 2 side-by-side (`images`) | Attention map, loss curves, before vs. after comparison |
| `code` | 1 snippet (max 14 lines; optional `highlight`, `start_line`, `tone`: `info` \| `bug` \| `fix`) or 2 snippets side-by-side | Minimal PyTorch block, buggy vs. fixed query |
| `+ bullets` combos | Pair `bullets` (with optional `lead`) with `image`, `code`, `stats`, or `table` | Chart + 3 takeaways; code + intuition; KPIs + context; table + reading |

**Visual & pacing guardrails:**
- **Pick 1 of 3 light themes:** `"paper"` (warm editorial, Georgia + Calibri, default), `"swiss"` (clean minimalist white, Arial), or `"forest"` (calm structured off-white, Georgia + Arial), plus optional `"accent": "#RRGGBB"`.
- **Vary visual rhythm:** Avoid back-to-back identical layouts; weave in 1–2 pacing beats (`"emphasis": "soft"` or `"accent"`, `statement`, or split `callout`) without jarring color jumps.
- **Keep sibling items uniform:** Columns in `compare`, cards in `grid`, steps in `flow`, and KPIs in `stats` share one clean palette—signal status with headings, `subtitle`, `phase`, or `tag` labels rather than extra colors (`bars` keeps optional `"highlight": true`; `code` keeps `"tone": "info" | "bug" | "fix"`).
- **Match slots to items & keep lines tight:** Aim for 1–2 lines per bullet/card, keep code lines under ~65 chars single (~48 chars split/with bullets), and use `image` + `bullets` when a chart needs reading guidance.

## Notes (presenter or study)

Adapt notes to how the deck will be used:
- **Live presentation:** Write **actual spoken words** (3–5 natural sentences, ~30–60s per slide) that add context, caveats, and transitions—never meta-directions like *"Explain X"* or *"Walk through the bullets"*.
- **Study or async reference deck:** Write concise **explanatory notes**—extra intuition, worked details, edge cases, or links between concepts that wouldn't fit cleanly on the slide.
- **No notes needed:** Set `"notes": false` at the top level of the JSON to skip notes cleanly without warnings.

## Length & pacing

Match the deck size to its format:
- **Live talk:** Roughly 1 slide per 1–2 minutes of speaking time.
- **Study or async deck:** Size by scope—short (~5–8 slides) for a focused concept, standard (~10–15) for a topic or paper, deeper (~15–25) for a full lecture/module. Fewer, clearer slides always beat crowded ones.

## Figures from the repo & `docs/figures/`

Reuse saved figures whenever they carry the idea better than text or tables. Use `image` (with optional `caption`) for a single figure, `image` + `bullets` when it needs context, or `images` for two comparable figures.

## JSON quick reference

See `assets/example.json` for a complete working deck covering `summary`, `agenda`, `section`, `statement`, `bullets` (with `lead` and `sub`), `text`, `compare`, `flow` (with and without `phase`), `code`, `callout`, `stats` + `bullets`, `bars`, `table`, `grid`, `conclusion`, and `thanks`.

- **Deck order:** Optional framing (`title` → `[summary|tldr]` → `[agenda]`) → (`[section]` → content slides) × N → `[conclusion]` → `[thanks]`.
- **Section titles:** Do not prefix section titles with numbers (`1.`, `01`, `Section 1:`)—`deck.py` auto-numbers section dividers and the agenda.
- **Localization:** For non-English decks, override `title` (and `kicker`, where shown) on `summary`, `tldr`, `agenda`, `section`, `conclusion`, and `thanks` (e.g., `"title": "Obrigado"`, `"kicker": "Seção"`).

Optional fields:
- **Inline formatting:** `**bold**` and `` `code` `` work inside `bullets`, `lead`, `text`, `statement`, `flow`, `grid`, `table`, `subtitle`, `caption`, and `footnote`.
- **Top-level styling & notes:** `"theme"`: `"paper"` (default) \| `"swiss"` \| `"forest"`; `"accent": "#RRGGBB"`; `"notes": false` to disable missing-notes warnings.
- **Per-slide header & emphasis:** `"kicker"`, `"subtitle"`, and `"emphasis"`: `"default"` \| `"soft"` \| `"accent"`.
- **Bullets (`bullets`):** Strings or `{"text": "...", "sub": ["..."]}` for 2nd-level bullets; optional slide-level `"lead": "..."` intro line above the list.
- **Numbered (`numbered`):** List of up to 6 strings rendered as `01` / `02` / `03` ruled rows (also works inside `summary`, `tldr`, and `conclusion`).
- **Text (`text`):** A single string, list of up to 4 paragraphs, or list of up to 3 `{"title": "...", "text": "..."}` concept blocks.
- **Flow (`flow`):** List of 3–5 `{"title": "...", "text": "...", "phase": "..."}` steps (`"label"` works as an alias for `"title"`; `"phase"` adds an optional top eyebrow for timelines/milestones).
- **Images:** `"image": "path.png"` or `{"path": "path.png", "caption": "..."}` (also works in `image` + `bullets`); `"images": [{"path": "...", "caption": "..."}, ...]`.
- **Agenda (`agenda`):** Auto-lists `section` slides, or pass `"items": ["Part 1", {"title": "Part 2", "subtitle": "..."}]` when no `section` slides are used.
- **Footer & footnotes:** `"source": "..."` in the footer; `"footnote": "..."` (or list of strings) directly above the footer hairline.
- **Thanks (`thanks`):** Optional `"title"`, `"subtitle"`, and `"contact"`.
