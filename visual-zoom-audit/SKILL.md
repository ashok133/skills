---
name: visual-zoom-audit
description: >-
  Rigorous 400%-zoom visual QA and verification protocol for AI-generated images,
  style transfers, and edited artwork. Use before locking, approving, or delivering
  any generated visual, or as the runbook for a dedicated QA verifier agent.
---

# 400%-Zoom Visual Audit Protocol

Never approve or mark an AI-generated image complete from a full-frame overview
alone. Print-breaking anatomy, typography, mask seams, and leaked guide marks
consistently hide until inspected in tight zoomed crops.

## Step 1 — Integrity Check & 400%-Zoom Crop Generation

Run the bundled pure-Pillow helper script (always save crops to a scratch
directory, never inside final deliverable folders):

```bash
python3 scripts/make_zoom_crops.py \
  --image /path/to/candidate.png \
  --out-dir /path/to/scratch/audit_crops \
  --regions /path/to/regions.json
```

*(If `--regions` is omitted, the script automatically validates dimensions/mode,
detects unintended white outer borders, and crops standard quadrants + center fold.)*

Always crop every high-risk zone tightly (upscaling zones `< 140px` by `2×–4×` so
details read clearly):
- Every foreground and secondary face (eyes, noses, mouths, ears)
- Every visible human hand and foot (and complex animal paws/limbs)
- Every text block plus outer bleed and center fold/gutter margins
- Every recently edited or composited mask seam boundary

Open **BOTH the full image AND every generated zoom crop via `read_file`** before
issuing a verdict.

## Step 2 — Binary Automatic Fail Triggers (Zero Exceptions)

Fail the image immediately if **any** of these appear at 400% zoom:

1. **Anatomy & Count Defects:**
   - Wrong human digit count (every visible hand must have 4 fingers + 1 thumb = 5 digits)
   - Inverted/flipped feet or swapped big-toe/pinky-toe order
   - Extra ears, tails, wings, or limbs; missing hind legs; detached floating paws
   - Double mouths (including a nose-attached philtrum split sitting above a second mouth)
2. **Style Hijack & Continuity Drift:**
   - Output copied an identity/older reference's linework or shading instead of adopting the target style
   - Leaked reference text, watermarks, or unrequested reference props
   - Broken wardrobe, hair, palette, or relative scale continuity across paired assets
3. **Mask & Edit Artifacts:**
   - Visible rectangular brightness seams or edge halos around edited patches
   - Ghost slivers of erased letters, limbs, or objects outside a too-tight mask
   - Cloned background speckles/stars or edit masks clipping adjacent foreground edges
4. **Guide & Typography Failures:**
   - Any leaked colored bounding box, tint, number, or comment badge from an annotation guide
   - Misspelled/drifted text, inconsistent line font sizes, or broken alignment
   - Text or key faces intruding into unsafe trim/gutter zones (e.g., outer `10%` bleed or `46%–54%` book fold)

## Step 3 — Actionable Annotated Fix Tickets (Max 1 Retry per Asset)

Never emit vague feedback like "regenerate and make it cleaner." For every failed
asset, output exact JSON edit tickets (`id`, pixel `box`, concise `label`) ready
to feed straight into `surgical-image-edits` (`scripts/annotate_guide.py`):

- **Micro-defect (`< 35%` of canvas):** Route to `surgical-image-edits` **Mode B**
  (upscaled `1:1` local tile + annotated tile guide + feathered composite).
- **Multi-zone or larger edit:** Route to `surgical-image-edits` **Mode A**
  (annotated full-canvas visual guide sent alongside the clean base image).
- **Budget guard:** Cap batch or multi-agent verification loops at **max 1 surgical
  retry per flagged asset**, then re-run Step 1 & Step 2 on every fixed zone before
  issuing `PASS`.
