# AI-Written Text Patterns & Fixes

## 1. Structural & Narrative Tells

| Pattern | Why it feels artificial | Slop example | Direct rewrite |
| --- | --- | --- | --- |
| **Manufactured revelations** | Ordinary facts get a dramatic buildup. | *Here's the real reason the build failed: Next.js fetches Google Fonts at build time.* | *The build failed because Next.js fetches Google Fonts at build time.* |
| **Perfectly balanced sentences** | Two opposing thoughts fit together too neatly. | *It's not just a form — it's a guided editorial experience.* | *The form walks you through one input per screen.* |
| **Constant punchlines** | Every paragraph closes with a tidy mic-drop. | *...and caches the result for 60 seconds. Small detail, big difference in speed.* | *...and caches the result for 60 seconds.* |
| **Cinematic narration** | Everyday actions carry theatrical weight. | *We're weaving your memories into a keepsake worth cherishing.* | *Generating your book (page 4 of 10).* |
| **Retrospective wisdom** | Every note ends with a forced lesson. | *Ultimately, keeping prompts in one folder pays dividends as the app scales.* | *Keeping each book's prompts in one folder makes new books easier to add.* |
| **Excessive thematic coherence** | Every label strains to echo one metaphor. | *Opening your chapter... Binding the pages... Returning to the bookshelf.* | *Loading... Generating PDF (4/10)... Back to My Stories.* |

## 2. Rhythm & Formatting Tells

- **Em-dash addiction**: Stacking `—` clauses in consecutive sentences creates a breathy, performative rhythm. Split into two sentences or use parentheses.
- **Metronome cadence**: Five medium-length sentences in a row feel generated even if every word is fine. Follow a long explanation with a 5-word sentence.
- **Rule-of-three padding**: Three adjectives in a row (*"fast, reliable, and intuitive"*) signal that none of them is specific. Pick the one that is actually true.
- **Bold-lead bullet soup**: Formatting casual prose as `- **Clarity:** ...` / `- **Speed:** ...` makes chat replies read like slide decks. Use bullets only for real lists, diffs, or steps.

## 3. Phrase & Word Watchlist

| Avoid | Use instead |
| --- | --- |
| *Awesome! / Great question! / Love this!* | Start directly with the answer. |
| *It's worth noting that... / Importantly...* | Delete the lead-in and state the point. |
| *At its core / Essentially / Ultimately* | Delete. |
| *In order to* | *To* |
| *Seamless / effortless / frictionless* | Say what step was removed (*"one click"*, *"no login needed"*). |
| *Robust / comprehensive / thorough* | State what it actually covers (*"handles 429s and timeouts"*). |
| *Delightful / magical / unmistakably personal* | Delete or describe the concrete behavior. |
| *Elevate / unlock / supercharge / craft* | *Improve, enable, speed up, write/build*. |
| *Cohesive / crisp / polished / curated* | Describe the actual visual or structural property. |
