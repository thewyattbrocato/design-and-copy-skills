Here are the concrete fixes for all four mobile QA failures, including exact CSS and the mobile media/fallback strategy.

---

### 1. Sticky stage never sticks (`overflow-x: hidden` on `.page-shell`)

**Why it broke:** Setting `overflow-x: hidden` on any ancestor of a `position: sticky` element forces `overflow-y: auto` per the CSS Overflow spec, turning `.page-shell` into a scroll container that traps the sticky stage.

**Fix:** Switch `.page-shell` to `overflow-x: clip`, which blocks horizontal overflow without creating a scroll container. Also verify no intermediate wrapper uses `overflow: hidden | auto | scroll`, and set `align-items: start` on any CSS Grid holding the sticky stage so it doesn't stretch to the full track height (a stretched element has no room to stick).

```css
.page-shell {
  overflow-x: clip; /* replaces overflow-x: hidden */
}

.cutaway-band {
  display: grid;
  align-items: start; /* prevents the sticky stage from stretching full height */
}
```

---

### 2. Sticky stage jumps when iOS Safari toolbars hide/reappear (`100vh`)

**Why it broke:** `100vh` (and `100dvh`) changes or mismatches as iOS Safari collapses and expands its top/bottom bars mid-scroll, resizing the pinned stage and shifting scroll-progress math.

**Fix:** Size the pinned stage with `100svh` (small viewport height, locked to the chrome-visible height) with a `100vh` fallback directly above it. Do **not** use `100dvh` on a pinned stage—it recalculates on every toolbar toggle and reproduces the jump.

```css
.cutaway-stage {
  position: sticky;
  top: var(--header-h, 0px);
  height: 100vh; /* fallback for older browsers */
  height: calc(100svh - var(--header-h, 0px));
}
```

In JS, cache section offsets on load and via a debounced `ResizeObserver` instead of calling `getBoundingClientRect()` on every `scroll` event, and never reset `scrollY` when viewport chrome resizes.

---

### 3. Safari tab crash from preloading 160 × `1920×1080` PNGs

**Why it broke:** Browsers decode every loaded `Image` into uncompressed RGBA pixels in RAM regardless of compressed PNG file size:

`1920 × 1080 × 4 bytes × 160 frames ≈ 1.33 GB` of decoded bitmap memory—well past iOS Safari's per-tab memory limit.

**Fix — layered media and memory strategy:**

1. **Render frame 0 as a normal `<img>` poster immediately** so first paint never blocks on the sequence and the stage degrades cleanly without JS.
2. **Replace PNG with WebP or JPEG** (use lossy WebP with alpha only if transparency is strictly required).
3. **Branch by device capability and data saver (`saveData`):**
   - **Mobile / coarse pointer / `navigator.connection?.saveData` / `prefers-reduced-motion: reduce` (recommended default):** Skip the 160-frame sequence entirely and serve **4 keyframe stills** (one WebP/JPEG per beat, `<= 720px` wide) paired directly with each beat.
   - **If you keep `<canvas>` scrubbing on mobile:** Cap frame dimensions to `<= 720px` wide (e.g., `720×405`), cap frame count to **40–60 frames**, cap backing scale to `Math.min(window.devicePixelRatio, 1.5)` (max `2`), and **do not hold all decoded bitmaps in RAM**:
     - Preload in waves: poster first, then a coarse stride (every 4th–8th frame), then in-between frames.
     - Decode on demand into a small sliding window (e.g., ±12 frames around current scroll index) using `createImageBitmap(blob)` and explicitly call `bitmap.close()` on evicted frames to free GPU/RAM immediately.
   - **Desktop (`>= 768px`):** Trim to **60–90 WebP frames** sized to the rendered stage (e.g., `1280×720` instead of `1920×1080`), or use a sliding `ImageBitmap` cache.
   - **Optional video alternative (desktop only, if frame count must stay high):** Re-encode as an **all-intra or very short-GOP MP4** (every frame an I-frame, no B-frames, audio stripped with `-an`, `muted playsinline preload="auto"`), still falling back to the 4 keyframe stills on constrained mobile devices.

```js
const shouldUseStills =
  window.matchMedia('(max-width: 767px), (prefers-reduced-motion: reduce)').matches ||
  navigator.connection?.saveData === true;
```

---

### 4. Endless `900vh` scroll runway for 4 beats

**Why it broke:** `900vh` is `225vh` per beat—too long even on desktop, and exhausting under thumb scrolling on a phone.

**Fix:**
- **Desktop (`>= 768px`):** Cut the 4-beat runway to **`320–440svh`** (`80–110svh` per beat). Carve each beat's normalized progress (`0.0–1.0`) into **entry (`0.00–0.20`)**, **dwell (`0.20–0.80`)** so the cutaway holds still while the reader reads, and **exit (`0.80–1.00`)**. Add chapter jump links (`<a href="#beat-2">`) with `scroll-margin-top` so readers can skip or jump directly to any beat.
- **Mobile (`< 768px`):** Either **unpin into stacked beats** (recommended—pairs cleanly with the 4 keyframe stills and eliminates dead scroll) or use a **compact top stage** (`32–40svh`) with short beats (`55–75svh`, ~`240–300svh` total).
- **Reduced motion (`prefers-reduced-motion: reduce`):** Always unpin and collapse tall runways (`height: auto; min-block-size: auto`) so every beat and its keyframe still are readable with zero scroll-linked motion. Keep all beat copy at `opacity: 1` in base CSS so nothing is trapped invisible.

```css
/* Desktop: 4 beats at ~90svh each (~360svh total) */
.cutaway-band {
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: 2rem;
}

.cutaway-beat {
  min-block-size: 90svh;
  scroll-margin-top: calc(var(--header-h, 0px) + 1rem);
  opacity: 1; /* never trap beat copy invisible waiting on JS */
}

/* Mobile Option A (Recommended): unpin into stacked beats with per-beat stills */
@media (max-width: 767px) {
  .cutaway-band {
    grid-template-columns: 1fr;
    gap: 2.5rem;
  }

  .cutaway-stage {
    position: static;
    height: auto;
    display: none; /* hide scrubbed canvas; show each beat's inline still */
  }

  .cutaway-beat {
    min-block-size: auto;
  }

  .beat-still {
    display: block;
    width: 100%;
    height: auto;
  }
}

/* Mobile Option B (If you keep a pinned stage on phones):
   compact 36svh top stage + ~65svh beats (~260svh total)
@media (max-width: 767px) {
  .cutaway-band {
    grid-template-columns: 1fr;
  }
  .cutaway-stage {
    top: var(--header-h, 0px);
    height: 36svh;
    z-index: 2;
  }
  .cutaway-beat {
    min-block-size: 65svh;
  }
}
*/

/* WCAG 2.3.3: collapse pinned runway and disable scrubbing */
@media (prefers-reduced-motion: reduce) {
  .cutaway-band {
    grid-template-columns: 1fr;
  }
  .cutaway-stage {
    position: static;
    height: auto;
    display: none;
  }
  .cutaway-beat {
    min-block-size: auto;
  }
  .beat-still {
    display: block;
  }
}
```

**Assumption:** You can keep the desktop `<canvas>` scrubber while serving 4 per-beat keyframe stills on `< 768px` viewports and under `prefers-reduced-motion: reduce`; if mobile must scrub continuously, use Option B plus the `<= 720px` / 40–60 frame sliding `ImageBitmap` window from Fix 3.
