# Domain Guides (Before & After)

## 1. Chat Replies

- Put the answer or result in the first sentence.
- Do not open with cheerleading (*"Awesome!"*, *"Good catch!"*, *"Crystal clear!"*).
- Don't summarize what you already said in a closing bow.

**Before:**
> Awesome catch! Here's what's actually happening under the hood: it's not a frontend bug — the backend was silently marking empty runs as completed. Fixing this ensures a much cleaner, more trustworthy experience moving forward.

**After:**
> The bug was on the backend. When OpenAI returned 429 on every page, `main.py` still marked the storybook `completed` with 0 pages. I added a check to mark 0-page runs as `error` instead.

---

## 2. Web App UI Copy

- Headings should say what the user is about to do or get, plainly.
- Loading, empty, and error states should give real status and a clear next step, not whimsy.
- Buttons should be 1–3 concrete words (*"Create book"*, *"Download PDF"*, *"Try again"*).

| Surface | Slop | Direct |
| --- | --- | --- |
| **Hero headline** | *Stories starring the child you love most.* | *Custom illustrated books starring your child.* |
| **Loading state** | *We're waving our wands to bring your creation to life.* | *Illustrating page 4 of 10. You can leave this page; we'll save it in My Stories.* |
| **Empty state** | *Your bookshelf is waiting for its first magical adventure!* | *No books yet. Create your first one to read it here or export a PDF.* |
| **Error state** | *Oops! Something went wrong while weaving your story.* | *We couldn't finish this book. Try again, or switch image models in Settings.* |

---

## 3. Docs, READMEs & Plans

- Lead with what the file or system does in one sentence.
- Use concrete paths, commands, and constraints instead of value-prop filler.
- End when the last section finishes. No *"Conclusion"* paragraph restating the intro.

**Before:**
> This thoughtfully designed folder structure empowers teams to seamlessly scale their catalog while maintaining a clean, cohesive separation of concerns across the stack.

**After:**
> Put each book in `config/assets/<asset_id>/` with a `manifest.json` and `story.md`. `services/asset_catalog.py` discovers it automatically on startup.

---

## 4. Creative & Story Prompts

Warmth and rhythm belong in children's stories, so don't sterilize creative writing. Instead, cut **generic AI sentimentality** (*"a tapestry of wonder"*, *"a quiet truth tucked in their heart"*) and keep concrete sensory details (*"splash, splash"*, *"yellow boots"*, *"tapping the dark sky"*).
