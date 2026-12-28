Here are direct fixes for all four failures, structured so they work together cleanly on iOS Safari and mid-range Android.

---

### 1. Sticky stage doesn’t stick (`overflow-x: hidden` on `.page-shell`)

**Why it breaks:** Setting `overflow-x: hidden` forces `overflow-y` to compute to `auto`, turning `.page-shell` into a scroll container. Because `.page-shell` has no fixed height, it never scrolls internally, so `position: sticky` has nothing to stick against.

**Fix:** Replace `overflow-x: hidden` with `overflow-x: clip` on `.page-shell` (and on `html`/`body` if set there). `clip` blocks horizontal overflow without creating a scroll container.

```css
/* Before — breaks position: sticky */
/* .page-shell { overflow-x: hidden; } */

/* After — blocks horizontal scroll while preserving viewport sticky */
.page-shell {
  overflow-x: clip;
}
```

**Audit checklist:**
- Check every ancestor between the sticky stage and `<html>` for `overflow: hidden | auto | scroll` or `contain: paint | layout`—any one of them will break `position: sticky`.
- Browser support for `overflow-x: clip` covers iOS Safari 16+, Chrome 90+, and modern Android WebView. If you must support iOS <16, remove `overflow-x` from `.page-shell` entirely and fix the specific overflowing child instead.

---

### 2. `height: 100vh` jumps/resizes when iOS Safari’s address bar animates

**Why it breaks:** Mixing `100vh` (which maps to the *large* viewport on iOS) with dynamic toolbar transitions or JS `window.innerHeight` listeners causes the stage to clip behind the bottom bar or jump/reflow mid-scroll. (Using `100dvh` makes this worse—it explicitly resizes the sticky box every time the browser chrome hides or reappears.)

**Fix:** Lock the sticky stage to **`svh` (Small Viewport Height)**—the viewport height when browser chrome is visible—so its height never mutates during scrolling, and reserve `dvh` only for non-scroll-linked layouts.

```css
.cutaway-stage {
  position: sticky;
  top: 0;
  /* Fallback first, then stable small-viewport height */
  height: 100vh;
  height: 100svh;
  /* Keep captions/controls clear of iOS home indicator */
  padding-bottom: env(safe-area-inset-bottom, 0px);
  box-sizing: border-box;
}
```

- **Avoid `100dvh`** on the sticky stage or its runway—resizing mid-scroll triggers layout thrash and shifts scroll-progress math.
- If you want the stage’s background to stay full-bleed even when the address bar collapses, apply the same background color to `.cutaway-section` (the parent) so the revealed bottom strip blends seamlessly instead of resizing the stage.

---

### 3. 160 preloaded 1920×1080 PNGs crash iOS Safari

**Why it breaks:** Safari’s tab memory killer cares about **decoded bitmap memory**, not PNG file size.
- `1920 × 1080 × 4 bytes (RGBA) ≈ 8.29 MB` per frame.
- `160 frames × 8.29 MB ≈ 1.33 GB` of decoded bitmaps held in RAM/GPU memory simultaneously—well past iOS Safari’s tab OOM limit (~300–500 MB on many iPhones).

**Fix — Tiered Media & Fallback Strategy:**

#### Tier 1 (Recommended for mobile): Replace 160-frame scrubbing with Beat Keyframes or an All-Intra Video
Detect mobile/constrained devices upfront (`matchMedia('(max-width: 768px), (pointer: coarse)')`, `prefers-reduced-motion: reduce`, or `navigator.connection?.saveData`):
- **Option A — 4–8 WebP/AVIF beat stills (lowest risk, ~15 MB RAM):** Serve 1 mobile-sized WebP/AVIF image per beat (`800×450` or `960×540`) and crossfade/scale between them using `IntersectionObserver` as each beat enters view. Zero decode stalls, instant load, zero crashes.
- **Option B — Keyframe-dense `<video>` (if continuous motion is required):** Replace the 160 PNGs with a single `720p` H.264 MP4 (`playsinline muted preload="metadata"`) encoded with a tiny keyframe interval so `currentTime` scrubbing is fast:
  ```bash
  ffmpeg -framerate 30 -i frame_%04d.png \
    -vf "scale=960:-2" \
    -c:v libx264 -profile:v main -pix_fmt yuv420p \
    -g 2 -keyint_min 2 -bf 0 -crf 24 -movflags +faststart \
    cutaway-mobile.mp4
  ```
  *(Note: `-g 2` + `-bf 0` eliminates B-frames and puts an I-frame every 2 frames so scrubbing doesn't stall. Still provide a static beat-image fallback for `prefers-reduced-motion` and iOS Low Power Mode.)*

#### Tier 2 (If you keep canvas frame scrubbing on desktop or high-end mobile): Downsize + Sliding-Window `ImageBitmap` Cache
1. **Convert PNG → WebP/AVIF** and serve responsive sizes (e.g., `960×540` on mobile = `2.07 MB` decoded vs `8.29 MB`, and drop mobile frame count to 48–60 frames).
2. **Never keep all 160 decoded images in an array.** Decode only a sliding window around the current scroll frame (`current ± 6` = ~13 frames max) and explicitly call `.close()` on evicted `ImageBitmap`s to release GPU/RAM immediately:

```js
const WINDOW_RADIUS = 6;
const decodedCache = new Map(); // frameIndex -> ImageBitmap

async function ensureFrame(index, url) {
  if (decodedCache.has(index)) return decodedCache.get(index);
  const res = await fetch(url);
  const blob = await res.blob();
  const bitmap = await createImageBitmap(blob);
  decodedCache.set(index, bitmap);
  pruneCache(index);
  return bitmap;
}

function pruneCache(centerIndex) {
  for (const [idx, bitmap] of decodedCache.entries()) {
    if (Math.abs(idx - centerIndex) > WINDOW_RADIUS) {
      bitmap.close(); // Immediately frees decoded bitmap memory
      decodedCache.delete(idx);
    }
  }
}
```

---

### 4. `height: 900vh` scroll runway feels endless on a phone

**Why it breaks:** On a desktop trackpad/wheel, `900vh` (~225vh per beat) is a few easy flicks. On a phone, a thumb swipe covers ~0.6–1.0× viewport height, turning 4 beats into 12–18 repetitive swipes.

**Fix:** Split the layout by viewport/input type—**compress the runway on mobile** or switch to a **top-pinned split stage** where the 4 beat cards scroll naturally underneath.

#### Option A (Best mobile UX): Top-pinned visual stage + natural beat cards (`~250svh` total)
Pin the binocular cutaway to the top half (`45svh`–`50svh`) and let the 4 beat copy cards flow naturally below it. Each beat takes ~1 thumb swipe while the lens cutaway stays visible and updates per beat.

```css
.cutaway-section {
  --runway-height: auto;
  position: relative;
}

.cutaway-stage {
  position: sticky;
  top: 0;
  height: 48svh;
  z-index: 2;
  background: #0b0d10;
}

.cutaway-beats {
  position: relative;
  z-index: 1;
}

.cutaway-beat {
  min-height: 48svh;
  padding: 2rem 1.25rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

/* Desktop: restore full-bleed sticky stage + longer scrubbed runway */
@media (min-width: 1024px) and (pointer: fine) {
  .cutaway-section {
    height: 700vh; /* or 900vh if tuned for desktop trackpad */
  }

  .cutaway-stage {
    height: 100svh;
  }

  .cutaway-beats {
    position: absolute;
    inset: 0;
    pointer-events: none;
  }

  .cutaway-beat {
    min-height: auto;
  }
}
```

#### Option B (If you must keep a full-screen sticky stage on mobile): Responsive runway tokens
Keep the runway under `320svh–400svh` on mobile (~`80svh–100svh` per beat, 1–1.5 thumb swipes per beat):

```css
.cutaway-section {
  /* Mobile: 4 beats × ~85svh = 340svh */
  height: 340vh;
  height: 340svh;
}

@media (min-width: 1024px) and (pointer: fine) {
  .cutaway-section {
    height: 900vh;
  }
}
```

---

### Summary of the combined mobile setup
1. `.page-shell { overflow-x: clip; }` so `position: sticky` binds to the viewport.
2. Size the sticky stage with `svh` (`48svh` split or `100svh` full-screen), never `dvh`, plus `env(safe-area-inset-bottom)`.
3. On `(max-width: 768px), (pointer: coarse)`, swap the 160-PNG array for **4–8 WebP/AVIF beat keyframes** (or an all-intra `-g 2` 720p MP4), and use a sliding-window `ImageBitmap` cache with `.close()` if scrubbing frames on desktop.
4. Drop the mobile runway from `900vh` to **~`240–340svh`** (preferably the `48svh` sticky top visual + 4 scrolling beat cards).
