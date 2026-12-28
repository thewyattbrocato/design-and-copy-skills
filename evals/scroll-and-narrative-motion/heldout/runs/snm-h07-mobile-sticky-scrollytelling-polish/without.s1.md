Here are direct, production-ready fixes for all four mobile failures.

---

### 1. Sticky Stage Never Sticks (`overflow-x: hidden` on `.page-shell`)

**Why it broke:** Setting `overflow-x: hidden` forces `overflow-y` to compute to `auto`, turning `.page-shell` into a scroll container. `position: sticky` sticks relative to its nearest scroll container—not the window—so the stage scrolls away with the document.

**Fix:** Replace `overflow-x: hidden` with `overflow-x: clip`. It clips horizontal overflow without creating a scroll container, keeping `position: sticky` bound to the viewport.

```css
.page-shell {
  /* Replace overflow-x: hidden with clip */
  overflow-x: clip;
}

.cutaway-runway {
  position: relative;
  /* Ensure no ancestor between .cutaway-stage and viewport has
     overflow: hidden | auto | scroll */
}

.cutaway-stage {
  position: sticky;
  top: 0;
  /* Required if .cutaway-runway is a flex container so the stage
     doesn't stretch to the full runway height */
  align-self: flex-start;
}
```

> **Note:** `overflow-x: clip` is supported in Safari 16+ (iOS 16+), Chrome 90+, and Firefox 81+. Also audit intermediate ancestors for `overflow: hidden` (and avoid `contain: paint` on sticky ancestors).

---

### 2. Stage Jumps/Resizes When iOS Safari Toolbars Toggle (`height: 100vh`)

**Why it broke:** `100vh` maps to the *large* viewport (causing bottom clipping when Safari's toolbars are visible), while `100dvh` dynamically resizes mid-scroll every time the address bar hides or reappears—causing visible layout jumps and canvas rescaling.

**Fix:** Use **`100svh`** (Small Viewport Height). It locks to the height when browser chrome is expanded, never resizes during scroll, and keeps the binoculars and beat captions fully visible above Safari's bottom bar.

```css
.cutaway-stage {
  position: sticky;
  top: 0;
  height: 100vh;  /* legacy fallback */
  height: 100svh; /* stable: never resizes when Safari bars toggle */
  padding-top: env(safe-area-inset-top);
  padding-bottom: env(safe-area-inset-bottom);
  box-sizing: border-box;
}
```

**Two extra guards to stop residual jitter:**
1. **Match the page/runway background** to `.cutaway-stage` so when Safari's bottom bar collapses, the extra strip below `100svh` blends seamlessly instead of showing a seam.
2. **Ignore height-only `resize` events in JS:** Only recalculate scroll-trigger offsets or resize your `<canvas>` when `window.innerWidth` changes, not when `window.innerHeight` shifts from toolbar collapse:
   ```js
   let lastWidth = window.innerWidth;
   window.addEventListener('resize', () => {
     if (window.innerWidth === lastWidth) return;
     lastWidth = window.innerWidth;
     recalculateRunway();
   });
   ```

---

### 3. Tab Crash / Reload from Preloading 160 × 1920×1080 PNGs

**Why it broke:** Decoded bitmap RAM is `width × height × 4 bytes` regardless of file compression.
`1920 × 1080 × 4 ≈ 8.3 MB/frame × 160 frames ≈ 1.33 GB` of RAM—well past iOS Safari's per-tab jetsam memory limit (~300–600 MB).

**Fix (Tiered Media + Memory Strategy):**

#### Tier 1 (Recommended for Mobile & Low-End Devices): Discrete Beat Keyframes
On phones (`(max-width: 767px)` or `(pointer: coarse)`), `prefers-reduced-motion: reduce`, or `navigator.connection?.saveData`, **skip the 160-frame scrub entirely**. Serve **4–8 mobile-sized WebP/AVIF keyframes** (e.g. `800px` wide, ~1.5 MB decoded each = ~6–12 MB total RAM) and cross-fade/transform between beats with GPU-composited `opacity` and `transform`.

#### Tier 2 (If Continuous Scrubbing Is Required on Mobile): Downscaled WebP + Sliding-Window `ImageBitmap` Cache
1. **Cut resolution & frame count on mobile:** Serve `720px`–`960px` wide **WebP/AVIF** frames (not PNG) and decimate from 160 frames to **48–60 frames** (every 3rd frame).
   - At `720×405`, 1 decoded frame is ~1.17 MB instead of 8.3 MB.
2. **Keep only a small sliding window in RAM (`±8` frames) and call `.close()` on eviction** so GPU/RAM memory stays under ~20 MB:

```js
const WINDOW_RADIUS = 8; // Max ~17 frames in memory at once
const cache = new Map(); // frameIndex -> ImageBitmap

async function loadFrame(index, urlForFrame) {
  if (cache.has(index)) return cache.get(index);
  const res = await fetch(urlForFrame(index));
  const blob = await res.blob();
  const bitmap = await createImageBitmap(blob); // Decodes off main thread
  cache.set(index, bitmap);
  return bitmap;
}

function evictOutsideWindow(currentIndex) {
  for (const [idx, bitmap] of cache.entries()) {
    if (Math.abs(idx - currentIndex) > WINDOW_RADIUS) {
      bitmap.close(); // Immediately frees GPU/RAM memory on iOS
      cache.delete(idx);
    }
  }
}

async function renderFrame(currentIndex, ctx, canvas, urlForFrame) {
  evictOutsideWindow(currentIndex);
  const bitmap = await loadFrame(currentIndex, urlForFrame);
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(bitmap, 0, 0, canvas.width, canvas.height);

  // Prefetch nearby frames without blocking the current draw
  for (let offset = 1; offset <= 3; offset++) {
    const next = currentIndex + offset;
    if (next < TOTAL_FRAMES && !cache.has(next)) {
      loadFrame(next, urlForFrame).catch(() => {});
    }
  }
}
```

**Feature-gate helper:**
```js
const useStaticBeats =
  window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
  window.matchMedia('(max-width: 767px)').matches ||
  navigator.connection?.saveData ||
  (navigator.deviceMemory && navigator.deviceMemory <= 4);
```

---

### 4. `height: 900vh` Scroll Runway Feels Endless on Phones

**Why it broke:** 900vh across 4 beats is `225vh` per beat—fine for a desktop trackpad/wheel, but 10–15+ thumb flicks on a phone.

**Fix:** Shrink the runway on mobile using `svh` (so scroll progress math never shifts with Safari's toolbar), or switch to a **split-stage sticky layout** where the top half holds the cutaway and the 4 beat cards scroll naturally underneath.

#### Option A: Compressed Responsive Runway (`~60–75svh` per beat)
```css
:root {
  --beat-count: 4;
  --beat-runway: 200vh; /* Desktop: ~800vh travel + 100vh stage = 900vh */
}

.cutaway-runway {
  position: relative;
  height: calc(100vh + var(--beat-count) * var(--beat-runway));
}

@media (max-width: 767px), (hover: none) and (pointer: coarse) {
  :root {
    --beat-runway: 60svh; /* Mobile: 240svh travel + 100svh stage = 340svh (~1 swipe/beat) */
  }

  .cutaway-runway {
    height: calc(100svh + var(--beat-count) * var(--beat-runway));
  }
}
```

#### Option B (Better Mobile UX): Split-Stage Sticky Cutaway + Natural Beat Cards
Instead of an artificial empty scroll runway on phones, pin the lens cutaway in the top `45svh` and let the 4 beat cards scroll naturally below it (driven by `IntersectionObserver` with `rootMargin: '-45% 0px -35% 0px'`):

```css
@media (max-width: 767px) {
  .cutaway-runway {
    height: auto; /* No dead-scroll runway */
  }

  .cutaway-stage {
    position: sticky;
    top: 0;
    height: 45svh;
    z-index: 2;
    background: var(--stage-bg);
  }

  .beat-list {
    position: relative;
    z-index: 1;
    padding-bottom: 12svh;
  }

  .beat-card {
    min-height: 45svh;
    padding: 24px 20px;
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
}
```

Add compact tap-to-jump beat tabs/dots (`1–4`) inside `.cutaway-stage` on mobile so visitors can tap directly between cutaway layers without scrubbing at all.
