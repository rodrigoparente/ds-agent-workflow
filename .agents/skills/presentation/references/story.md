# Story and slide rules

A deck is a guided explanation—not a stack of disconnected bullet lists. Write in a clear technical-explainer voice that walks the listener or reader through the **what, how, and why**, starting where they are whether you are teaching a concept, reviewing a paper, sharing a project update, or pitching a decision.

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
- **One focal layout per slide:** Pick the single component that conveys the idea best, or pair `text` (preferred for interpretation) or `bullets` with `image`, `code`, `stats`, or `table`.
- **Two ideas means two slides:** Build complex concepts or algorithms across consecutive slides, one step at a time.
- **Short explanatory prose on slides; full narrative in notes:** Favor 2–3 crisp explanatory sentences (`text`, `statement`, `flow`, `grid`, or visual + `text`) that state the *what* and *why* without turning into walls of prose. Reserve `bullets` and `numbered` for genuine lists, takeaways, or ordered enumerations—never make every slide a bullet list. Put the deeper *how*, worked intuition, examples, and transitions into `notes`.

## Choosing the evidence

Which layout fits which idea (JSON syntax is in the quick reference below):

| Evidence | Use for (limit) | Example slide |
|---|---|---|
| `text` | Short explanatory prose (max 4 paragraphs) or labeled concept blocks (max 3) | Definitions, intuition, *why* a design choice was made, conclusion takeaways |
| `statement` | One crisp thesis, definition, or pull-quote | Core intuition, pivotal shift, guiding principle |
| `callout` | Split hero verdict or key number + short `text` or 2–5 `bullets` | `-42% query cost` + prose explanation; core claim + implications |
| `compare` | 2–3 uniform comparison columns (`text` or `bullets`) | Baseline vs. candidate; supervised vs. self-supervised |
| `grid` | 2, 3, 4, or 6 uniform cards | 3 model families (`3x1`), risks & mitigations (`2x2`) |
| `flow` | 3–5 sequential steps, pipelines, algorithms, or milestones | Forward pass steps; data-prep pipeline; staged rollout |
| `stats` | 2–4 headline metrics | Accuracy, p95 latency, sample size with deltas |
| `bars` | Ranked horizontal bars (max 8) | Benchmark comparison across models or cohorts |
| `table` | Exact cross-cuts (max 6 rows, 6 cols) | Complexity comparison, metrics by segment or ablation |
| `image` / `images` | 1 saved chart/diagram, or 2 side by side | Attention map, loss curves, before vs. after comparison |
| `code` | 1 snippet (max 14 lines), or 2 side by side | Minimal PyTorch block, buggy vs. fixed query |
| `bullets` | True lists or recaps only (max 7) | Error patterns, open questions, next steps, study checklists |
| `numbered` | Editorial `01` / `02` / `03` ruled rows for ordered points (max 6) | Top 3 takeaways, ordered principles, ranked findings |
| `+ text` / `+ bullets` | `text` (preferred) or `bullets` paired with `image`, `code`, `stats`, or `table` | Chart + prose interpretation; code + explanation; table + takeaway |

**Visual & pacing guardrails:**
- **Vary visual rhythm:** Avoid back-to-back identical layouts; weave in 1–2 pacing beats (`"emphasis": "soft"` or `"accent"`, `statement`, or split `callout`) without jarring color jumps.
- **Keep sibling items uniform:** Columns in `compare`, cards in `grid`, steps in `flow`, and KPIs in `stats` share one clean palette—signal status with headings, `subtitle`, `phase`, or `tag` labels rather than extra colors (`bars` keeps optional `"highlight": true`; `code` keeps `"tone"`).
- **Explain visuals on the slide:** When showing a chart, table, KPI strip, or code block, pair it with short `text` (or concise `bullets` when listing distinct items) explaining what to notice and why it matters. Aim for 1–2 lines per bullet/card and keep code lines under ~65 chars single (~48 chars split/with companion text).
- **Reuse repo figures:** Prefer saved figures (e.g., `docs/figures/`) whenever they carry the idea better than text or tables.

## Notes (presenter or study)

Use `notes` for the connected **what, how, and why** technical-explainer narrative that slides themselves stay too concise to carry—never repeat the slide verbatim or drop in bullet fragments.

- **Study or async reference deck (default):** Write 1–2 cohesive explanatory paragraphs per slide unpacking the intuition, underlying mechanism, concrete examples, caveats, and bridge to the next slide. Reading the notes straight through should feel like a clear mini-essay paired with the visuals.
- **Live presentation (`spoken script`):** Write **actual spoken words** (4–6 natural sentences, ~30–60s per slide) that explain the reasoning, walk through visuals, surface caveats, and transition cleanly—never meta-directions like *"Explain X"* or *"Walk through the bullets"*.
- **No notes needed:** Set `"notes": false` at the top level of the JSON to skip notes cleanly without warnings.

## Length & pacing

- **Live talk:** Roughly 1 slide per 1–2 minutes of speaking time.
- **Study or async deck:** Size by scope—short (~5–8 slides) for a focused concept, standard (~10–15) for a topic or paper, deeper (~15–25) for a full lecture/module. Fewer, clearer slides always beat crowded ones.

## Building the JSON

For JSON field syntax and working examples, read `references/schema.md` and `assets/example.json` when building the deck.
