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

Which layout fits which idea (JSON syntax is in the quick reference below):

| Evidence | Use for (limit) | Example slide |
|---|---|---|
| `bullets` | Classic bullet points (max 7) | Concept breakdown, study takeaways, key drivers, next steps |
| `numbered` | Editorial `01` / `02` / `03` ruled rows for ordered points (max 6) | Top 3 takeaways, ordered principles, ranked findings |
| `text` | Short prose (max 4 paragraphs) or labeled concept blocks (max 3) | Definitions, intuition, theorem/paper framing, design principles |
| `statement` | One crisp thesis, definition, or pull-quote | Core intuition, pivotal shift, guiding principle |
| `callout` | Split hero verdict or key number + 2–5 supporting bullets | `-42% query cost` + caveats; core formula/claim + implications |
| `compare` | 2–3 uniform comparison columns | Baseline vs. candidate; supervised vs. self-supervised |
| `grid` | 2, 3, 4, or 6 uniform cards | 3 model families (`3x1`), risks & mitigations (`2x2`) |
| `flow` | 3–5 sequential steps, pipelines, algorithms, or milestones | Forward pass steps; data-prep pipeline; staged rollout |
| `stats` | 2–4 headline metrics | Accuracy, p95 latency, sample size with deltas |
| `bars` | Ranked horizontal bars (max 8) | Benchmark comparison across models or cohorts |
| `table` | Exact cross-cuts (max 6 rows, 6 cols) | Complexity comparison, metrics by segment or ablation |
| `image` / `images` | 1 saved chart/diagram, or 2 side by side | Attention map, loss curves, before vs. after comparison |
| `code` | 1 snippet (max 14 lines), or 2 side by side | Minimal PyTorch block, buggy vs. fixed query |
| `+ bullets` combos | `bullets` paired with `image`, `code`, `stats`, or `table` | Chart + 3 takeaways; code + intuition; KPIs + context |

**Visual & pacing guardrails:**
- **Vary visual rhythm:** Avoid back-to-back identical layouts; weave in 1–2 pacing beats (`"emphasis": "soft"` or `"accent"`, `statement`, or split `callout`) without jarring color jumps.
- **Keep sibling items uniform:** Columns in `compare`, cards in `grid`, steps in `flow`, and KPIs in `stats` share one clean palette—signal status with headings, `subtitle`, `phase`, or `tag` labels rather than extra colors (`bars` keeps optional `"highlight": true`; `code` keeps `"tone"`).
- **Match slots to items & keep lines tight:** Aim for 1–2 lines per bullet/card, keep code lines under ~65 chars single (~48 chars split/with bullets), and use `image` + `bullets` when a chart needs reading guidance.
- **Reuse repo figures:** Prefer saved figures (e.g., `docs/figures/`) whenever they carry the idea better than text or tables.

## Notes (presenter or study)

- **Live presentation:** Write **actual spoken words** (3–5 natural sentences, ~30–60s per slide) that add context, caveats, and transitions—never meta-directions like *"Explain X"* or *"Walk through the bullets"*.
- **Study or async reference deck:** Write concise **explanatory notes**—extra intuition, worked details, edge cases, or links between concepts that wouldn't fit cleanly on the slide.
- **No notes needed:** Set `"notes": false` at the top level of the JSON to skip notes cleanly without warnings.

## Length & pacing

- **Live talk:** Roughly 1 slide per 1–2 minutes of speaking time.
- **Study or async deck:** Size by scope—short (~5–8 slides) for a focused concept, standard (~10–15) for a topic or paper, deeper (~15–25) for a full lecture/module. Fewer, clearer slides always beat crowded ones.

## JSON quick reference

See `assets/example.json` for a complete working deck covering `summary`, `agenda`, `section`, `statement`, `bullets` (with `lead` and `sub`), `text`, `compare`, `flow` (with and without `phase`), `code`, `callout`, `stats` + `bullets`, `bars`, `table`, `grid`, `conclusion`, and `thanks`.

- **Deck order:** Optional framing (`title` → `[summary|tldr]` → `[agenda]`) → (`[section]` → content slides) × N → `[conclusion]` → `[thanks]`.
- **Section titles:** Do not prefix section titles with numbers (`1.`, `01`, `Section 1:`)—`deck.py` auto-numbers section dividers and the agenda.
- **Localization:** For non-English decks, override `title` (and `kicker`, where shown) on `summary`, `tldr`, `agenda`, `section`, `conclusion`, and `thanks` (e.g., `"title": "Obrigado"`, `"kicker": "Seção"`).

Fields (`?` = optional):
- **Top-level theme:** `theme`: `"paper"` (warm editorial, Georgia + Calibri, default) \| `"swiss"` (clean minimalist white, Arial) \| `"forest"` (calm structured off-white, Georgia + Arial); `accent?`: `"#RRGGBB"`.
- **Inline formatting:** `**bold**` and `` `code` `` work inside `bullets`, `lead`, `text`, `statement`, `flow`, `grid`, `table`, `subtitle`, `caption`, and `footnote`.
- **Slide header & emphasis:** `kicker?`, `subtitle?`, `emphasis?`: `"default"` \| `"soft"` \| `"accent"`.
- **Bullets (`bullets`):** Strings or `{text, sub?}` (2nd-level list); slide-level `lead?` intro line.
- **Numbered (`numbered`):** List of strings (also works in `summary`, `tldr`, `conclusion`).
- **Text (`text`):** String, list of paragraphs, or list of `{title, text}` concept blocks.
- **Statement (`statement`):** String or `{text, subtext?, attribution?}`.
- **Compare (`compare`):** List of `{title, subtitle?, bullets}`.
- **Grid (`grid`):** List of `{title, text, tag?}`; layout follows count (`2`→`2x1`, `3`→`3x1`, `4`→`2x2`, `6`→`3x2`).
- **Flow (`flow`):** List of `{title, text, phase?}` (`label` aliases `title`; `phase` adds a top eyebrow, e.g., `"Weeks 1-2"`).
- **Stats (`stats`):** List of `{value, label, delta?}`.
- **Bars (`bars`):** List of `{label, value, display?, highlight?}`.
- **Code (`code`):** One block or list of 2: `{snippet, title?, highlight?, start_line?, tone?}` (`tone`: `"info"` \| `"bug"` \| `"fix"`).
- **Images:** `image`: path string or `{path, caption?}` (works with `bullets`); `images`: list of `{path, caption?}`.
- **Agenda (`agenda`):** Auto-lists `section` slides, or pass `items` (strings or `{title, subtitle?}`).
- **Footer & footnotes:** `source?` in footer; `footnote?` (string or list) above the footer hairline.
- **Thanks (`thanks`):** `title?`, `subtitle?`, `contact?`.
