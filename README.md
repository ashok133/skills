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

## Install (Antigravity)

Copy any skill directory into `~/.gemini/config/skills/`:

```bash
git clone https://github.com/ashok133/skills.git /tmp/skills
mkdir -p ~/.gemini/config/skills
cp -R /tmp/skills/no-slop-text ~/.gemini/config/skills/no-slop-text
```

To apply the `no-slop-text` writing rules globally on every turn, also copy the global rule:

```bash
cp /tmp/skills/no-slop-text/global-rule.GEMINI.md ~/.gemini/config/GEMINI.md
rm -rf /tmp/skills
```
