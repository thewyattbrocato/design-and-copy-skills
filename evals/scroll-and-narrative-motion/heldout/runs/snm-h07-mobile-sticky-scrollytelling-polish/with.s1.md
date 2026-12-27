Here are direct fixes for all four failures, followed by the combined CSS and media-loading strategy.

---

### 1. Sticky stage never sticks (`overflow-x: hidden` on `.page-shell`)

**Why it broke:** `overflow-x: hidden` forces `overflow-y` to compute to `auto`, turning `.page-shell` into a scroll container and disabling `position: sticky` on descendants.

**Fix:** Switch `.page-shell` to `overflow-x: clip`, which blocks horizontal overflow without creating a scroll container. Also verify that no intermediate wrapper sets `overflow: hidden | auto | scroll`, and if the stage lives in a CSS Grid row beside the narrative track, set `align-items: start` on the grid so the stage doesn't stretch to the full track height.

```css
.page-shell {
  overflow-x: clip; /* replaces overflow-x: hidden */
}

.cutaway-section {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  align-items: start; /* prevents sticky stage from stretching to track height */
}
```

---

### 2. Sticky stage jumps when iOS Safari address bars retract (`height: 100vh`)

**Why it broke:** `100vh` (and `100dvh`) changes or mismatches the visible viewport as mobile browser toolbars collapse and expand, resizing the pinned stage mid-beat and shifting scroll-progress calculations.

**Fix:** Lock the pinned stage to the stable small viewport height (`100svh`), keeping `100vh` only as a fallback declaration above it. Do **not** use `100dvh` on a pinned stage—its live resizing is what causes the jump.

```css
.cutaway-stage {
  position: sticky;
  top: var(--header-h, 0px);
  height: 100vh;  /* legacy fallback */
  height: 100svh; /* stable height; ignores toolbar hide/show */
  max-block-size: calc(100svh - var(--header-h, 0px));
}
```

If JS computes section offsets for scrubbing, cache geometry in a debounced `ResizeObserver` instead of calling `getBoundingClientRect()` on every `scroll` event.

---

### 3. 160 desktop PNG frames crashing iOS Safari

**Why it broke:** Browsers decode every loaded `Image` into uncompressed RGBA bitmaps in RAM (`width × height × 4 × frames`). Your current array allocates:

`1920 × 1080 × 4 × 160 ≈ 1.33 GB` of RAM

That exceeds iOS Safari's per-tab memory ceiling and triggers an instant reload/crash.

**Fix — Media & fallback strategy:**

1. **Unpin & drop to 4 keyframe stills on phones (recommended):** Below `768px`, on coarse pointers (`(pointer: coarse)`), when `navigator.connection?.saveData` is true, or when `prefers-reduced-motion: reduce` matches, **do not preload the sequence at all**. Render 4 WebP/JPEG beat stills (`<= 720px` wide) directly in document flow—roughly **4–8 MB** decoded instead of 1.33 GB.
2. **Right-size the desktop sequence:**
   - Render frame 0 immediately as a normal `<img>` poster so FCP never waits on JS.
   - Replace PNGs with lossy **WebP** (or JPEG; use WebP with alpha only if transparency is strictly required).
   - Cap desktop frame count to **48–72 frames** sized to the actual rendered stage (e.g., `1280×720` or `960×540`, not `1920×1080`), and cap `<canvas>` backing scale to `Math.min(window.devicePixelRatio, 2)` (or `1.5` on mobile if you ever keep canvas there).
3. **Avoid holding all decoded bitmaps in RAM at once:** Load in priority waves (poster + every 8th keyframe first, then fill in-betweens) or decode on demand with `createImageBitmap()` in a small LRU window and call `bitmap.close()` when evicting frames.

```js
const shouldScrubCanvas = () =>
  window.matchMedia('(min-width: 769px) and (prefers-reduced-motion: no-preference)').matches &&
  !navigator.connection?.saveData &&
  (navigator.deviceMemory ?? 4) >= 4;

// Only initialize the WebP canvas loader when shouldScrubCanvas() is true.
// Otherwise, the 4 static <img> beat stills already in the HTML remain visible as-is.
```

*(Note: If you later consider `<video>` instead of `<canvas>`, do not scrub a normal long-GOP H.264 MP4—it will stutter on reverse seeks. Scrubbed video requires all-intra/short-GOP encoding with audio stripped (`-an`) and `muted playsinline`.)*

---

### 4. `height: 900vh` 4-beat runway feels endless on mobile

**Why it broke:** `900vh` across 4 beats is `225vh` per beat—excessive even on desktop, and exhausting under thumb scrolling on a phone.

**Fix:**
- **On mobile (`<= 768px`) — Recommended:** Unpin the stage (`position: static`), remove the fixed runway height (`height: auto`), and stack the 4 beats cleanly with each beat's keyframe still paired directly with its copy. Keep base HTML visible (`opacity: 1`) so content is never trapped waiting on JS.
- **On mobile (alternative if stakeholders insist on a sticky visual):** Compact the sticky stage into a `36svh` top band (`32–40svh`), shrink each beat to `60–75svh` (~`240–300svh` total), and give scrolling cards opaque, `>= 4.5:1` contrast surfaces.
- **On desktop:** Trim the 4-beat runway from `900vh` down to **`320–440svh`** (`80–110svh` per beat), mapping each beat's progress to **entry (`0–20%`) → dwell (`20–80%`) → exit (`80–100%`)** so the cutaway holds steady while the reader reads. Add chapter anchor links with `scroll-margin-top` so readers can jump straight to any beat.
- **Reduced motion:** Reuse the unpinned stacked mobile layout under `@media (prefers-reduced-motion: reduce)` so WCAG 2.3.3 is satisfied with zero empty scroll spacers.

---

### Complete drop-in CSS

```css
.page-shell {
  overflow-x: clip;
}

.cutaway-section {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  align-items: start;
  gap: 2rem;
}

.cutaway-stage {
  position: sticky;
  top: var(--header-h, 0px);
  height: 100vh;
  height: 100svh;
  max-block-size: calc(100svh - var(--header-h, 0px));
}

.cutaway-beat {
  min-block-size: 95svh; /* ~380svh total for 4 beats on desktop, down from 900vh */
  scroll-margin-top: calc(var(--header-h, 0px) + 1rem);
  opacity: 1; /* never hide beats waiting on JS */
}

/* Keyframe stills inside each beat are hidden only when desktop canvas scrubbing is active */
.cutaway-section[data-scrub-active="true"] .beat-still {
  display: none;
}

/* Mobile & reduced-motion: unpin into a clean 4-beat stacked story */
@media (max-width: 768px), (prefers-reduced-motion: reduce) {
  .cutaway-section {
    display: block;
  }

  .cutaway-stage {
    display: none; /* replaced by the 4 per-beat keyframe stills */
  }

  .cutaway-beat {
    min-block-size: auto;
    margin-block-end: 2.5rem;
  }

  .cutaway-section[data-scrub-active="true"] .beat-still,
  .beat-still {
    display: block;
    width: 100%;
    height: auto;
    margin-block-end: 1rem;
  }
}
```

**Assumptions:**
- Each of the 4 beats can be represented by a clear keyframe still on phones and under reduced motion.
- Your HTML renders all 4 beats and their `<img class="beat-still">` images in document order by default, with JS setting `data-scrub-active="true"` only when `shouldScrubCanvas()` passes and frame 0 is ready.
