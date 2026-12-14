---
name: no-slop-text
description: >-
  Removes artificial AI-written text patterns from any prose: chat replies,
  web app UI copy, documentation, READMEs, PR descriptions, emails, and
  creative prompts. Use whenever drafting, editing, or auditing human-facing
  text so it reads directly and naturally instead of sounding machine-generated.
---

# No-Slop Text

Write like a direct, capable human writing to one specific reader. Plain, concrete language beats clever framing.

## Core Rules

1. **Skip manufactured revelations.** State facts plainly. Cut setups like *"Here's the quiet truth:"*, *"Here's the catch:"*, *"What most people miss is..."*, or *"The real issue is..."*.
2. **Break symmetric antithesis.** Avoid balanced opposites (`Not X, it's Y`, `Less about A, more about B`, `Simple enough for X, powerful enough for Y`). Say what the thing actually is.
3. **Drop mandatory paragraph punchlines.** Stop when the point is made. Do not tack on a tidy summary sentence or aphorism at the end of every paragraph.
4. **Keep ordinary actions ordinary.** Describe UI states, features, and code changes plainly. Avoid theatrical weight (*"weaving your story"*, *"bringing your vision to life"*, *"a keepsake worth remembering"*).
5. **Cut retrospective wisdom.** Do not end explanations, docs, or commits with a moral or reflective takeaway (*"Ultimately, this ensures..."*, *"In the end, it's about..."*).
6. **Don't over-extend a central metaphor.** If a product has a theme (e.g., books), use it lightly in titles if it fits, never jammed into buttons, errors, or loading labels.
7. **Limit em-dashes (`—`).** At most one per ~150 words. Use periods, commas, colons, or parentheses instead.
8. **Break rule-of-three padding.** One or two concrete details beat three vague adjectives (*"clean, crisp, and cohesive"*).
9. **Vary sentence length.** Mix blunt short sentences with longer ones. Avoid back-to-back 16-word metronome sentences.
10. **No sycophantic openers or filler.** Skip *"Awesome!"*, *"Great question!"*, *"Crystal clear!"*, *"It's worth noting that..."*, *"Importantly..."*, and *"At its core..."*.
11. **Delete vague prestige adjectives.** Cut *seamless, cohesive, crisp, polished, elevated, thoughtful, intentional, delightful, effortless, robust, curated, tailored, unmistakable, unlock, elevate, game-changer*. Replace with what the thing actually does, or delete the word.
12. **Prefer plain prose over bold-lead bullet soup.** Do not turn two ordinary sentences into a `- **Label:** explanation` list unless the reader genuinely needs a scannable lookup table.

## 5-Step De-Slop Pass

Run this check before finalizing any UI copy, doc, email, or long reply:

1. **Cut the opener** if the first sentence is cheerleading or throat-clearing.
2. **Trim paragraph endings** that only restate the paragraph as a neat bow.
3. **Scan for crutches**: find every `—`, `Not X`, and 3-adjective stack; rewrite at least two-thirds plainly.
4. **Replace abstract praise with concrete facts**: swap *"seamless PDF export"* for *"downloads as an A4 PDF"*.
5. **Read aloud test**: if a line sounds like a LinkedIn post, SaaS landing page template, or brand deck, flatten it.

## References

- Detailed taxonomy and replacement watchlist: [references/patterns.md](./references/patterns.md)
- Surface-specific before/after examples (chat, UI copy, docs, prompts): [references/domain-guides.md](./references/domain-guides.md)
