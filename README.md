# Agent Skills

Reusable, implementation-agnostic skill files for coding, visual production, and auditing workflows.

## Skills

- [`creative-matrix/`](./creative-matrix/SKILL.md) — Structured `N×M` parameter-matrix workflow for exploring distinct visual directions in parallel before committing to edits.
- [`surgical-image-edits/`](./surgical-image-edits/SKILL.md) — Zero-drift localized image editing that mandates overlaying numbered, color-coded bounding boxes and comments onto a visual guide image (via [`annotate_guide.py`](./surgical-image-edits/scripts/annotate_guide.py)), paired with upscaled `1:1` local tile fixing.
- [`visual-zoom-audit/`](./visual-zoom-audit/SKILL.md) — Rigorous 400%-zoom visual QA and verification protocol (with [`make_zoom_crops.py`](./visual-zoom-audit/scripts/make_zoom_crops.py)), binary automatic fail triggers, and actionable fix-ticket routing.
- [`threejs-perf-audit.md`](./threejs-perf-audit.md) — Measurement-first performance audit workflow for `three.js` / WebGL apps and games that produces a verified optimization plan with zero visual changes.
- [`no-slop-text/`](./no-slop-text/SKILL.md) — Removes artificial AI-written text patterns (manufactured revelations, symmetric antithesis, punchline padding, prestige adjectives, em-dash overuse) across chat replies, UI copy, docs, and prompts. Includes a compact always-on global rule template in [`global-rule.GEMINI.md`](./no-slop-text/global-rule.GEMINI.md).
