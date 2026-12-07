---
name: threejs-perf-audit
description: >-
  Runs a measurement-first performance audit of a three.js / WebGL web app or
  game and produces an optimization plan with concrete numbers. Use when the
  user asks to audit, profile, or speed up a three.js app (frame rate, load
  time, stalls, memory, bundle size), especially when the look of the app must
  not change.
---

# three.js performance audit

An audit that ends in a plan, not in code changes. Every claim in the plan is
labelled as measured, verified pixel-identical, or estimated.

## Ground rules

1. **Read-only.** Do not edit source, assets, or config during the audit.
   Probe scripts, throwaway browser profiles, and outputs go in a scratch
   directory outside the repository. Check `git status` is clean at the end.
2. **Measure before reading.** A runtime baseline changes which code is worth
   reading. Static review alone ranks findings wrongly.
3. **Find what is reachable first.** Trace imports from the entry point and
   list which scenes and builders the shipped app can actually reach. Ignore
   dead code except as bundle weight.
4. **Label every number.** Measured (how, on what hardware), verified (pixel
   diff), or estimated (and why). Never present an estimate as a measurement.
5. **"No visual change" is a test, not a promise.** Treat it as: the default
   framebuffer is byte-identical for the same paused frame. Prove it for the
   large items; classify everything else (see "Classifying fixes").
6. **Report latent bugs separately.** If the audit finds something broken
   whose fix would change the image, remove only its cost and list the bug for
   the user to decide.

## Workflow

### 1. Static payload and bundle

- List every shipped asset with byte size and pixel dimensions. Compare each
  image's source size with the size it is displayed at.
- Build the production bundle into the scratch directory with a small plugin
  that dumps per-module rendered size; group by package and directory; report
  raw, gzip, and brotli.
- To price a dependency, alias it to a stub and rebuild. The size difference
  is its real cost.
- Trace the import graph for modules needed only after a user action. Those
  are code-splitting candidates. Confirm with a build experiment, not a guess.
- Check how the host serves files (compression, cache headers) before
  recommending either.

### 2. Headless scene census and build profile

Run the real scene builders in Node (for example `vite-node`, or an in-memory
bundle piped to `node`), with stubs for audio and DOM where needed.

- Time construction, and run once under `node --cpu-prof`. Aggregate the
  profile by file, by function, and inclusively per top-level builder.
- Traverse the result and count: objects, meshes, instanced meshes and
  instances, skinned meshes and bones, lights (and shadow-casting lights),
  triangles, shadow casters, `frustumCulled === false`, transparent draws.
- Count unique geometries and materials, then count exact duplicates by
  signature (geometry: type plus parameters; material: type, colors, maps,
  flags). List the largest draws by triangle count.
- Time per-frame functions in a loop: each update function, and
  `scene.updateMatrixWorld()` over the whole graph.

Textures and GPU cost are not visible here. Say so.

### 3. Runtime baseline in a real browser

Use the user's installed Chrome, headless, with a throwaway profile, driven
over the DevTools protocol from a Node script (Node 22 has `fetch` and
`WebSocket` built in). This works when a browser automation tool cannot
evaluate page JavaScript.

```
chrome --headless=new --remote-debugging-port=PORT --user-data-dir=SCRATCH/profile
       --window-size=1440,900 --force-device-scale-factor=2
       --disable-background-timer-throttling --disable-renderer-backgrounding
```

Connect to the page target from `http://127.0.0.1:PORT/json/list`, then use
`Page.navigate` and `Runtime.evaluate` with `awaitPromise` and `returnByValue`.

Getting hold of the renderer and scene, in order of preference:

1. A debug handle the app already exposes.
2. three.js announces every `WebGLRenderer` and `Scene` it constructs to
   `__THREE_DEVTOOLS__`. Install a listener before the app loads
   (`Page.addScriptToEvaluateOnNewDocument`):

   ```js
   window.__THREE_DEVTOOLS__ = new EventTarget();
   window.__seen = { renderers: [], scenes: [] };
   __THREE_DEVTOOLS__.addEventListener('observe', (e) => {
     const o = e.detail;
     if (o.isScene) __seen.scenes.push(o);
     else if (o.render && o.info) __seen.renderers.push(o);
   });
   ```
3. No three.js access at all: wrap `drawArrays`, `drawElements`, and their
   instanced variants on `WebGL2RenderingContext.prototype` to count draws
   and primitives per animation frame.

Record for each view or level the user can reach:

- Frames delivered per second and main-thread work per frame.
- Draw calls and triangles per frame.
- Compiled program count, geometry and texture counts, JS heap.
- Dynamic-resolution or quality-scaler state, if the app has one.

Record for load and transitions:

- Long tasks (`PerformanceObserver` type `longtask`, `buffered: true`), first
  paint, resource timings, bytes and requests before first interaction.
- Long tasks during each scene change and on the first visit to each view
  (shader compiles and buffer uploads show up here).

Measure boot against the **production build** with a fresh profile, then a
reload, then a browser restart. Dev-server boot times are not representative.

### 4. Split the frame

Wrap, in the page, and accumulate per frame:

- `renderer.shadowMap.render` (shadow passes: time, draws, triangles),
- `renderer.render` (classify by scene: main pass versus full-screen passes;
  subtract nested shadow time),
- the main scene's `updateMatrixWorld`,
- the post-processing composer's `render`, if present.

Divide pass time by draw calls to get this machine's cost per draw. Use that
figure, not a rule of thumb, to price draw-call reductions.

Then run A/B toggles at runtime and re-sample: hide one class of objects,
skip the shadow pass, freeze matrix updates. A toggle that barely moves the
frame time is not worth a plan item, however bad the code looks.

### 5. Prove what is invisible

For each candidate set (objects suspected of contributing no pixels):

1. Pause the app's clock so nothing animates.
2. Render and `readPixels` the default framebuffer (A).
3. Hide the set, render, read (B). Restore, render, read (C).
4. Report pixels differing between A and B, the maximum channel delta, and
   A versus C as a determinism control. If the control is not zero, the test
   proves nothing; fix the capture first.

Run it in every view, since visibility depends on camera position. Typical
candidates: content behind terrain or below a horizon, objects whose shader
discards every fragment, geometry collapsed to degenerate triangles, anything
under an opaque UI overlay.

### 6. Measure the projection

Apply only the sets verified in step 5, at runtime, and re-run the baseline.
This gives a measured before and after for the first phase of the plan. If the
app re-shows hidden objects each frame, re-assert the hidden set inside a
wrapper around the app's render call.

### 7. Read the code, by domain

Split the code review by domain so each reader goes deep. If parallel
read-only agents are available, give each one domain, the constraint, the
facts already measured, and a required output format: file and line, what
happens today with counts, the fix, the saving as a number, and a risk class.
Tell them to report only what they verified and to list what is already good.

Typical domains: render pipeline and post-processing; world or level
construction and streaming; vegetation, particles, and instancing; characters
and animation; asset builders (geometry, materials, textures, lights);
loading, bundle, DOM and CSS, audio, lifecycle.

Cross-check their findings against the runtime numbers. Drop or demote
anything the measurements do not support.

### 8. Write the plan

See "Plan contents". Stop there and get approval before changing code.

## What to look for

Work that never reaches the screen:

- Full-cost rendering while an opaque DOM overlay, menu, or loading screen
  covers the canvas.
- Visibility decided by distance alone, with no occlusion or horizon test.
- Instanced batches with one bounding sphere spanning the whole world, or
  `frustumCulled = false`, so every instance is submitted in every pass.
- Blanket code that forces `castShadow` on everything, undoing per-asset
  choices and doubling draw submissions.
- Shaders that discard every fragment or collapse every vertex because of a
  coordinate-space mismatch (for example local-space input compared with
  world-space positions after a subtree was re-parented or transformed).
- Hidden objects still paying for matrix updates, simulation, or buffer
  uploads.

Draw calls and scene graph:

- Assets assembled from hundreds of separate meshes that share a few
  materials. Each is a draw in the main pass and again in each shadow pass.
- No geometry or material reuse: identical parametric geometries and
  materials created per call.
- Non-indexed geometry where an indexed version is identical (some helper
  geometries are non-indexed by construction).
- Every node left at `matrixAutoUpdate = true`; per-frame
  `updateMatrixWorld(true)` on large subtrees just to read one matrix.
- Skinned meshes with culling disabled.

Lights and shaders:

- Lights whose count changes as content is shown or hidden. A change in
  light count makes every lit material select a different program, and
  compiles it the first time.
- Lights evaluated for every lit pixel in view, far outside their range.
- Zero-intensity lights still counted.
- No pre-compilation (`compileAsync`) before content is first shown.
- Program count growing through a session.

Passes:

- List every pass per quality tier with target size, format, and taps per
  pixel. Look for unused depth buffers, redundant clears, passes that could
  merge, and targets reallocated on every resolution step.
- Dynamic resolution or frame pacing that reacts to CPU time, or that treats
  its own pacing interval as a stall. A scaler stuck at its floor is a sign.
- Shadow maps re-rendered every frame with whole-world casters.

Construction and lifecycle:

- Everything built synchronously at boot when only the first view is needed.
- Whole scenes disposed and rebuilt on every round trip between views.
- Procedural textures generated on the main thread, or regenerated per
  mount instead of cached.
- The same expensive function evaluated several times per vertex or per
  placed object.

Loading and UI:

- One bundle with no splitting; libraries loaded at boot but used after a
  click.
- Images on the critical path that are not visible yet; visible images
  discovered late.
- Invisible elements that still composite (`backdrop-filter` or infinite
  animations on elements hidden by opacity).
- Forced layouts in per-frame code (reading a layout property between style
  writes).

## Classifying fixes

- **Exact.** Zero changed pixels, and you can say why (the removed work
  contributed nothing). Gate at exactly zero.
- **Rounding.** Same triangles, different float rounding. Baking a transform
  into vertices when merging meshes is the common case; an isolated edge pixel
  can change by one step. Needs a tolerance the user agrees to.
- **Visible.** Changes the image, resolution, or frame cadence, even for the
  better. This includes fixing rendering bugs. Exclude from a
  no-visual-change plan and list separately.

Constraints that keep merges and culling exact or near-exact:

- Group merges by material instance, shadow flags, render order, and
  visibility. Do not merge transparent, picked, fading, or animated meshes.
- Preserve instance order or carry an index map when splitting or reordering
  instanced batches; tints and per-instance effects often key on the index.
- Cull lights only where their contribution is exactly zero.
- Keep "is simulated" separate from "is drawn" so culling does not change
  simulation state.

## Plan contents

- How the numbers were obtained, hardware included, and what was not measured.
- Baseline tables: per-view frame cost; load and transitions; scene census.
- The few findings that explain most of the cost.
- Measured projection from step 6.
- Targets per aspect: today, target, percentage change, and the basis
  (measured or estimated).
- What the user will notice (for example smoother motion, or resolution
  recovering once a scaler leaves its floor).
- Latent bugs found and deliberately not fixed.
- Open questions that need a decision, each with a recommendation.
- Phased changes, dependencies first, each item with files and risk class.
  Start with a measurement harness, then exact removals, then structural work.
- Explicit exclusions: items that would change the image.
- Verification: golden-frame comparison per view and quality tier (paused
  clock, byte diff), fixed-seed replays for motion, performance budgets per
  phase, and the existing test and build commands.

## Pitfalls

- `renderer.info.render` resets on every `render()` call by default. With
  shadow and post passes, app-reported draw counts show only the last
  full-screen pass. Set `info.autoReset = false` and reset once per frame.
- State that leaks between scenes (post-processing parameters left changed)
  makes before-and-after captures disagree. Capture each view from a fresh
  load, or note the order.
- Expect about a quarter of run-to-run variance in frame timings. Do not
  report differences smaller than that as findings.
- Headless measurements use the real GPU, but window size and background
  load differ from the user's session. Re-measure in their browser before
  committing to targets.
- First-visit stalls disappear on a second visit in the same session. Measure
  them on a fresh load.
- A build-time cost measured in Node excludes canvas rasterization, GPU
  upload, and shader compilation. Treat it as a lower bound.
- Shell globs: quote patterns such as `--include='*.ts'` under zsh.
- Clean up: stop preview servers and headless browsers, delete throwaway
  profiles, and confirm the repository is unchanged.
