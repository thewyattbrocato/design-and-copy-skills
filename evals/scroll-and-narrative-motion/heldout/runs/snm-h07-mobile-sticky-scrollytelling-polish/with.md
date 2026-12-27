Here are direct fixes for all four mobile QA failures, plus a clean combined CSS/media setup.

---

### 1. Sticky stage never sticks (`overflow-x: hidden` on `.page-shell`)

**Why it fails:** `overflow-x: hidden` forces `overflow-y` to compute to `auto`, turning `.page-shell` into a scroll container that breaks `position: sticky` on descendants.

**Fix:** Switch `.page-shell` to `overflow-x: clip` (which blocks horizontal overflow without creating a scroll container), verify no intermediate wrapper sets `overflow: hidden | auto | scroll`, and set `align-items: start` on any Grid container holding the sticky stage so it doesn’t stretch to the full track height.

```css
.page-shell {
  overflow-x: clip; /* replaces overflow-x: hidden */
}

.cutaway-section {
  display: grid;
  align-items: start; /* prevents sticky stage from stretching to track height */
}
```

---

### 2. `100vh` stage jumps when iOS Safari address bars hide/reappear

**Why it fails:** `100vh` (and `100dvh`) shifts relative to the visible viewport as mobile browser chrome retracts and expands, causing visible jumps and scroll-progress drift mid-beat.

**Fix:** Lock the pinned stage to `100svh` (small viewport height) with a `100vh` fallback. Do **not** use `100dvh` on a pinned stage. If you have a fixed header, subtract its height from `max-block-size` and offset `top`.

```css
.cutaway-stage {
  position: sticky;
  top: var(--header-h, 0px);
  height: 100vh;
  height: 100svh;
  max-block-size: calc(100svh - var(--header-h, 0px));
}
```

Also avoid reading `getBoundingClientRect()` on every `scroll` event—cache section bounds on load and recompute via a debounced `ResizeObserver` so toolbar resize events don't cause layout thrashing.

---

### 3. 160 desktop PNGs (1920×1080) crashing iOS Safari memory

**Why it fails:** Regardless of compressed file size on disk, the browser decodes every `Image` into uncompressed RGBA pixels in RAM:
`1920 × 1080 × 4 bytes × 160 frames ≈ 1.33 GB` — well past mobile Safari’s per-tab memory limit.

**Fix (media + fallback strategy):**
1. **Poster first:** Render frame 0 as a normal `<img>` in HTML so First Contentful Paint is instant and the stage is never blank.
2. **Drop PNGs:** Re-encode frames as compressed **WebP** (or JPEG; lossy WebP with alpha if you need transparency).
3. **Budget desktop honestly:** Size frames to the rendered container (e.g., `1280×720`), trim the sequence to **~48–60 frames** across the 4 beats, and cap canvas backing scale (`Math.min(window.devicePixelRatio, 2)` on desktop, `1.5` on phones).
4. **Step down on phones & constrained connections:** When `matchMedia('(max-width: 768px)')`, `matchMedia('(pointer: coarse)')`, or `navigator.connection?.saveData` matches:
   - **Recommended default:** Do **not** load the frame sequence at all. Serve **4 keyframe WebP stills** (one per beat, `<= 720px` wide) directly paired with each beat. Decoded RAM drops from `~1.33 GB` to `< 10 MB`.
   - **If you must keep scrubbing on phones:** Serve a `<= 720px`-wide sequence capped at **30–48 frames**, preload in priority waves (poster + every 4th keyframe first, then fill gaps), and use a small sliding window of `createImageBitmap()` instances—calling `.close()` on evicted bitmaps so all decoded frames are never resident in RAM at once.
   - *(Avoid "fixing" this by scrubbing a standard long-GOP H.264 MP4 via `video.currentTime`—it will freeze on reverse/random seeks. Only use `<video>` scrubbing if you encode all-intra / very short GOP with audio stripped `-an` and `muted playsinline`, and still fall back to stills on constrained devices.)*

---

### 4. `900vh` runway feels endless on a phone

**Why it fails:** `900vh` for 4 beats is `225vh` per beat—roughly double a comfortable desktop pace (`70–120svh` per beat) and exhausting under mobile thumb scrolling.

**Fix:**
- **Desktop (`> 768px`):** Cut the 4-beat runway to **`320–440svh`** (`80–110svh` per beat). Give each beat an `entry` (`0.00–0.20`), `dwell` (`0.20–0.80`), and `exit` (`0.80–1.00`) range so the cutaway holds steady while the user reads. Add jump links (`#beat-1`…`#beat-4`) with `scroll-margin-top` so readers can skip ahead.
- **Mobile (`<= 768px`) — choose one:**
  - **Best default (unpin and stack):** Drop sticky pinning and the tall runway entirely (`height: auto`), rendering each beat stacked with its keyframe still.
  - **Compact sticky band (if pinning is required):** Pin the visual to a **`35svh`** top band and tighten each beat to **`60–70svh`** (`~240–280svh` total), ensuring readable contrast (`>= 4.5:1`) on beat copy.
- **Reduced motion (WCAG 2.3.3):** Collapse the runway and disable scrubbed motion under `prefers-reduced-motion: reduce`, keeping all 4 beats visible (`opacity: 1` in base CSS) and readable as static stacked steps.

```css
/* Desktop: 4 beats × ~95svh = ~380svh */
.cutaway-section {
  --beat-height: 95svh;
  display: grid;
  grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr);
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
  min-block-size: var(--beat-height);
  scroll-margin-top: calc(var(--header-h, 0px) + 1rem);
  opacity: 1; /* never trap copy invisible waiting for JS */
}

.cutaway-beat__still {
  display: none; /* shown on mobile stacked fallback & reduced motion */
}

/* Mobile default: unpin into stacked beats with 4 keyframe stills */
@media (max-width: 768px) {
  .cutaway-section {
    grid-template-columns: 1fr;
  }

  .cutaway-stage {
    display: none; /* or keep as a 35svh sticky band if pinning is required */
  }

  .cutaway-beat {
    min-block-size: auto;
    padding-block: 2rem;
  }

  .cutaway-beat__still {
    display: block;
    width: 100%;
    height: auto;
    margin-block-end: 1rem;
  }
}

/* WCAG 2.3.3: collapse pinned runway and disable scrubbing */
@media (prefers-reduced-motion: reduce) {
  .cutaway-section {
    grid-template-columns: 1fr;
  }

  .cutaway-stage {
    display: none;
  }

  .cutaway-beat {
    min-block-size: auto;
    padding-block: 2rem;
  }

  .cutaway-beat__still {
    display: block;
    width: 100%;
    height: auto;
  }
}
```

In your script, guard sequence initialization so phones and reduced-motion users never download or decode the 160-frame array:

```js
const shouldScrub =
  window.matchMedia('(min-width: 769px)').matches &&
  window.matchMedia('(prefers-reduced-motion: no-preference)').matches &&
  !navigator.connection?.saveData;

if (shouldScrub) {
  initCanvasSequence(); // 48–60 WebP frames, poster-first, DPR capped at 2
}
```
