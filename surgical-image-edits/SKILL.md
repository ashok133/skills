---
name: surgical-image-edits
description: >-
  Zero-drift localized image editing that mandates overlaying numbered,
  color-coded bounding boxes and edit comments directly onto a visual guide image
  sent alongside the clean base image, paired with upscaled 1:1 local tile fixing
  for small details. Use whenever applying user comments, QA fix tickets, or
  targeted visual edits to an existing image without drifting locked areas.
---

# Surgical Image Edits (Annotated Guide + Local Tiles)

> **MANDATORY WORKFLOW RULE:** Never send raw text-only edit comments + a plain
> base image alone when requesting surgical edits from an image-editing API.
> **Always** render an **Annotated Visual Guide** (translucent color-coded bounding
> boxes + numbered comment labels overlaid directly onto a copy of the base image)
> and pass **both** `[clean_base_image, annotated_guide_image]` to the API.

Text-only location hints ("fix the left foot", "shift the upper-right label")
cause image models to mislocate edits or subtly drift already-approved pixels.
Overlaying exact boxes and concise comments directly onto a companion guide image
gives the model unambiguous spatial grounding.

## Choose the Right Mode

- **Mode A — Annotated Multi-Zone Edit:** Use when edits span multiple zones,
  medium/large areas (`>= 35%` of canvas), or layout/pose adjustments across the frame.
- **Mode B — Upscaled `1:1` Local Tile + Annotated Tile Guide:** Use when fixing
  small defects (`< 35%` of canvas) such as hands/fingers, feet/toes, faces/mouths,
  small logos, props, or tiny text where full-canvas resolution is too coarse.

## Mode A — Annotated Multi-Zone Edit (Full Canvas)

1. **Map Every Comment to Exact Pixel Coordinates:**
   - Translate every user annotation, review comment, or QA fix ticket into a
     numbered JSON spec: `{"id": 1, "box": [x1, y1, x2, y2], "label": "Short actionable edit"}`.
2. **Generate the Annotated Visual Guide Overlay:**
   - Run the bundled pure-Pillow helper script (never paint opaque blocks over faces or text):
     ```bash
     python3 scripts/annotate_guide.py \
       --base /path/to/clean_base.png \
       --spec /path/to/edits.json \
       --out /path/to/scratch/annotated_guide.png
     ```
   - The script draws thin (`3–4px`) color-coded outlines with subtle translucent
     tints (`~12%` alpha) and crisp numbered comment pills (`#1: ...`) anchored just
     outside each box so underlying details remain 100% visible.
3. **Inspect the Guide Image Before Calling the API:**
   - Open `annotated_guide.png` via `read_file` to verify every box tightly encloses
     its target region and no label obscures another edit zone.
4. **Call the Image-Edit API with BOTH Images + Guardrail Prompt:**
   - Pass `clean_base.png` as the primary base image and `annotated_guide.png` as an
     attached reference image (plus any exact visual references needed for the fix).
   - Include this explicit contract in the prompt:
     - *"Image 1 is the CLEAN BASE image. Image 2 is an INVISIBLE SPATIAL ANNOTATION GUIDE with numbered colored boxes and short comments marking the exact edit regions."*
     - *"Apply ONLY the numbered edits inside their corresponding boxes onto Image 1. Keep every pixel outside the boxes 100% identical to Image 1."*
     - *"CRITICAL: NEVER render any colored boxes, outlines, tints, arrows, numbers, or comment labels from Image 2 into the final image."*
   - List the full detailed instructions keyed by `[#1]`, `[#2]`, etc. matching the
     exact numbers and colors drawn on Image 2.

## Mode B — Upscaled `1:1` Local Tile + Annotated Tile Guide (Micro-Details)

1. **Crop & Upscale a Square Tile (`120px–560px` → `1024×1024`):**
   - Center a square crop on the defect with at least `15%–20%` untouched border
     context on all 4 sides (used for alignment and seamless feathering).
   - Upscale the square tile to `1024×1024` using `Image.Resampling.LANCZOS`.
2. **Annotate the Upscaled Tile Too:**
   - Run `scripts/annotate_guide.py` on the `1024×1024` tile to box the exact
     sub-feature (e.g., `#1: flip big toe to inner side`, `#2: remove extra line`),
     inspect it via `read_file`, and send **both** `[clean_tile_1024, annotated_tile_guide]`
     to the `1:1` edit API with the same invisible-guide guardrail.
3. **Inspect the Edited Tile at 100% Before Compositing:**
   - Open the `1024×1024` output via `read_file` and confirm the micro-defect is
     completely fixed and surrounding pixels match the original tile.
4. **Zero-Drift `(dx, dy)` Alignment & Feathered Mask Composite:**
   - Downscale the edited tile back to the exact original crop size (`LANCZOS`).
   - Search integer shifts `dx, dy in [-3..3]` minimizing `ImageChops.difference`
     mean RGB error along the untouched outer perimeter strips (`8–12%` border).
   - Build a Gaussian-feathered shape/polygon mask covering **100% of BOTH the old
     silhouette AND the new silhouette** (prevents ghost slivers) while fading to
     `0` well inside the tile edge and explicitly carving out adjacent foreground
     elements (fingers, hair, overlapping edges) that must remain untouched.

## Validation

- Inspect a tight 400%-zoom crop covering every edited box and composite boundary
  via `read_file` (or hand off to `visual-zoom-audit`).
- Confirm: `0` leaked colored box outlines/tints/labels, `0` visible tile seams,
  `0` ghost slivers of erased shapes, and `0` unintended drift outside edited zones.
