---
name: creative-matrix
description: >-
  Structured N×M parameter-matrix workflow for exploring visual directions with
  image generation models before committing to edits. Use whenever starting a new
  visual asset, concept, campaign, cover, layout, or scene where framing, density,
  mood, or camera POV is not yet locked.
---

# Creative Matrix Visual Exploration

Avoid single-shot literal prompts or vague "give me 3 variations" requests, which
collapse into nearly identical eye-level tripod defaults. Explore deliberately
across an orthogonal parameter matrix in one parallel fan-out, then lock 1 winner
before spending budget on surgical edits.

## Workflow

1. **Build the Exploration Matrix (Default: `3×4` or `3×5`):**
   - **Columns (3 genuinely distinct concepts):** Span a clear creative axis — e.g.,
     *Grounded / Balanced / Dreamy-Minimal*, *Intimate Macro / Mid / Wide Vista*,
     or *3 Distinct Camera Angles or Subject Poses*.
   - **Rows (4–5 orthogonal levers):** Intentionally vary concrete parameters across
     columns rather than leaving them to model defaults:
     1. *Spatial Grounding* (anchored setting vs. blended wash vs. minimal negative space)
     2. *Element Density* (rich context vs. selective cues vs. sparse breathing room)
     3. *Camera POV & Scale Hierarchy* (eye-level 3/4, high drone, worm's-eye, top-down 90°, macro over-the-shoulder)
     4. *Action & Expression Variability* (give each subject a distinct action, gaze, and facial expression; forbid cloned poses or uniform smiles)
     5. *Negative Space & Copy Zones* (reserve calm, uncluttered pockets inside safe outer/fold margins when text is required)
2. **Enforce Style & Identity Reference Separation:**
   - Keep pure style references separate from subject/identity references.
   - Explicitly declare every attached image's role in the prompt header (e.g.,
     *"Image 1 = ART STYLE ONLY; Image 2 = SUBJECT IDENTITY ONLY"*) so an older
     identity sheet cannot hijack the target art style and style refs cannot leak
     unwanted objects or text.
3. **Compile Tailored Prompts & Fan Out in Parallel:**
   - Translate each column's exact row values into its own self-contained prompt.
   - Generate all 3 variants in parallel (`1` call per variant, `0` blind retries).
4. **Inspect & Present Side-by-Side Comparison:**
   - Open every generated image directly via `read_file` (never review unviewed files).
   - Present a concise matrix comparison table highlighting how each variant scored on
     the key axes and recommend a clear winner (or specific hybrid) for user lock-in.

## Validation

- Confirm all 3 outputs differ meaningfully across at least 2 matrix rows (not just
  seed/palette shifts of the exact same composition).
- Confirm zero reference-content leakage (no stray text, borders, watermarks, or
  unrequested props copied from reference images).
- Do not start iterative polish until a base winner is explicitly selected.
