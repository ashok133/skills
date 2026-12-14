# no-slop-text

Skill and global rule for stripping artificial AI-written patterns from chat replies, web app UI copy, docs, and prompts.

## Files

- [SKILL.md](./SKILL.md): Core rules and 5-step editing pass.
- [references/patterns.md](./references/patterns.md): Structural, rhythmic, and lexical pattern taxonomy with replacements.
- [references/domain-guides.md](./references/domain-guides.md): Before/after examples for chat, UI copy, docs, and creative prompts.
- [global-rule.GEMINI.md](./global-rule.GEMINI.md): Compact always-on rule for `~/.gemini/config/GEMINI.md`.

## Real-World Example: Repo README Rewrite

### Before

```markdown
# Agent Skills

Reusable, implementation-agnostic skill files for coding, visual production, and auditing workflows.

## Skills

- [`creative-matrix/`](./creative-matrix/SKILL.md) — Structured `N×M` parameter-matrix workflow for exploring distinct visual directions in parallel before committing to edits.
- [`surgical-image-edits/`](./surgical-image-edits/SKILL.md) — Zero-drift localized image editing that mandates overlaying numbered, color-coded bounding boxes and comments onto a visual guide image (via [`annotate_guide.py`](./surgical-image-edits/scripts/annotate_guide.py)), paired with upscaled `1:1` local tile fixing.
- [`visual-zoom-audit/`](./visual-zoom-audit/SKILL.md) — Rigorous 400%-zoom visual QA and verification protocol (with [`make_zoom_crops.py`](./visual-zoom-audit/scripts/make_zoom_crops.py)), binary automatic fail triggers, and actionable fix-ticket routing.
- [`threejs-perf-audit.md`](./threejs-perf-audit.md) — Measurement-first performance audit workflow for `three.js` / WebGL apps and games that produces a verified optimization plan with zero visual changes.
- [`no-slop-text/`](./no-slop-text/SKILL.md) — Removes artificial AI-written text patterns (manufactured revelations, symmetric antithesis, punchline padding, prestige adjectives, em-dash overuse) across chat replies, UI copy, docs, and prompts. Includes a compact always-on global rule template in [`global-rule.GEMINI.md`](./no-slop-text/global-rule.GEMINI.md).
```

### After

```markdown
# Agent Skills

Personal skill files for coding, image editing, visual QA, performance audits, and writing.

## Skills

| Skill | What it does |
| --- | --- |
| [`creative-matrix/`](./creative-matrix/SKILL.md) | Explores an `N×M` grid of visual directions in parallel before committing to edits. |
| [`surgical-image-edits/`](./surgical-image-edits/SKILL.md) | Edits localized regions of an image without drifting the rest, using numbered boxes via [`annotate_guide.py`](./surgical-image-edits/scripts/annotate_guide.py) and `1:1` tile fixes. |
| [`visual-zoom-audit/`](./visual-zoom-audit/SKILL.md) | Checks rendered output at 400% zoom using [`make_zoom_crops.py`](./visual-zoom-audit/scripts/make_zoom_crops.py), flags hard failures, and outputs fix tickets. |
| [`threejs-perf-audit.md`](./threejs-perf-audit.md) | Profiles Three.js / WebGL scenes and produces a measured optimization plan that keeps visuals unchanged. |
| [`no-slop-text/`](./no-slop-text/SKILL.md) | Strips AI-written patterns from chat replies, UI copy, docs, and prompts. Includes a short always-on rule in [`global-rule.GEMINI.md`](./no-slop-text/global-rule.GEMINI.md). |
```

### What Changed

- Replaced 5 repeated em-dashes with a scannable table.
- Cut inflated phrasing (*implementation-agnostic*, *Rigorous ... verification protocol*, *actionable fix-ticket routing*, *Measurement-first*).
- Shortened each description to what the skill actually does.
