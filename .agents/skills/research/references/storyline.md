# Storyline guide

Write like a clear technical explainer or engineering essay—never a bullet-point fact dump. Start from where the reader is, build intuition first, and walk them step by step through the **what, how, and why** of what they asked about.

## Structure

Use the outline below as a starting pattern and adapt sections to the user's goal (e.g., foundations → mechanics → trade-offs → open questions for a concept deep-dive; criteria → how the options differ → trade-offs → recommendation for a comparison; or 3–4 tight sections for a `quick` explainer). Always move from broad context to specifics.

```
# Title
> Mode: quick|deep · Date · N sources

## TL;DR
One short paragraph (4–6 sentences): the core answer, how it works or why it matters, and the main takeaway—written as connected prose.

## The map
One short paragraph orienting the reader on how the piece unfolds from broad context to their specific question.

## 1. Context & Foundations
Why the topic matters, what problem it solves, and the core concepts the reader needs first.

## 2. How It Works / Core Comparison
Walk from intuition to mechanics: what the approach does, how it works step by step, and why it is designed that way over alternatives.

## 3. Specific Question & Trade-offs
Answer what the user specifically asked, grounded in the mechanics above—explaining why one choice wins or fails in practice.

## 4. State of the Art & Open Questions (optional / deep)
Where practice stands, where and why sources disagree, and what remains unresolved.

## 5. Where to Go Next & Glossary (optional)
Key reading path (a compact annotated list fits naturally here) and search vocabulary (or a compact glossary table).

## References
```

## Writing rules

- **Prose first, bullets sparingly:** Write explanations, intuition, mechanisms, and synthesis in connected paragraphs. Use bullet lists only for genuine enumerations, checklists, reading paths, or a compact recap after explaining the idea—never turn body sections into chains of bold-label bullets (`- **X:** ...`).
- **Explain the what, how, and why:** Never catalog facts, features, or papers in isolation. For each key concept, method, or finding, unpack *what* it is, *how* it works (using concrete examples, small numbers, or analogies to build intuition), and *why* it matters or why it was designed that way over alternatives.
- **Synthesize across sources:** Weave sources into a single narrative showing how ideas build on, contrast with, or challenge one another rather than summarizing one source per bullet.
- **Lead with intuition, then detail:** Define terms on first use, open each section by framing the question it answers, and write smooth transitions between paragraphs and sections.
- **Anchor visuals in prose:** Use a compact table or small diagram when comparing options or tracing a pipeline (not as decoration), and always frame or follow it with prose explaining what the reader should take away.
- **Keep attribution and uncertainty explicit:** Separate what the sources say (cited) from your own interpretation or synthesis (say so). If you state something from your own knowledge without a source, say so. Be candid where sources disagree or evidence is thin.
- **Match depth without padding:** Aim for roughly 800–1,500 words for `quick` (concise ~5-minute read; merge or drop optional sections) and 4,000–8,000 for `deep`. Give ideas room to be understood cleanly, without filler.

## References

- Cite inline with numbers: `[1]`, `[2]`, `[1, 3]`.
- The final list contains only sources you actually opened.
- Format: `[n] Authors. Title. Venue or site, Year. URL or arXiv:ID`
- Add `(abstract only)` to papers you didn't read in full.
- Never invent or reconstruct a reference from memory.
