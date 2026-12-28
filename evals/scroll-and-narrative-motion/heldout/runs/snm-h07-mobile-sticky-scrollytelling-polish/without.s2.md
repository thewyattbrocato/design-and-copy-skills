Here are the root causes and concrete fixes for all four mobile failures.

---

### 1. Sticky stage never sticks (`overflow-x: hidden` on `.page-shell`)

**Why it breaks:** Setting `overflow-x: hidden` forces the computed `overflow-y` to `auto`, turning `.page-shell` into a scroll container. `position: sticky` attaches to its nearest scroll container—not the viewport—so the stage scrolls right past.

**Fix:**
- Replace `overflow-x: hidden` with `overflow-x: clip` on `.page-shell` (and make sure `html` and `body` don't set `overflow-x: hidden` either). `clip` masks horizontal overflow without creating a scroll container.
- Fix the actual horizontal overflow offenders (commonly `width: 100vw` instead of `100%`, or wide transforms/SVGs) so you aren't relying on a global clip as a band-aid.

```css
html,
body,
.page-shell {
  /* Never use overflow-x: hidden on any ancestor of position: sticky */
  overflow-x: clip;
}
```

---

### 2. Sticky stage jumps when iOS Safari's address bar hides/reappears

**Why it breaks:**
- `100vh` on mobile is locked to the **large** viewport (bars hidden), so when Safari's top/bottom bars are visible, content centered in `100vh` gets pushed behind the bottom bar and appears to shift as chrome retracts.
- Switching to `100dvh` makes it **worse** for sticky stages: `dvh` recalculates dynamically *while* you scroll, causing visible layout jumps and canvas resizes every time the toolbar animates.

**Fix:**
- Lock the sticky stage to **`100svh`** (Small Viewport Height—the stable height when browser bars are fully visible). It never resizes during scroll, and all copy/controls stay above Safari's bottom bar.
- Give the outer `.cutaway-runway` the **same background color** as `.cutaway-stage` so when the bars collapse and reveal extra space below the `100svh` stage, it blends seamlessly with zero jump.
- In JS, **ignore height-only `resize` events** when recalculating scroll runway bounds; only remeasure when `window.innerWidth` changes (e.g., orientation change).

```js
let lastWidth = window.innerWidth;

function measureRunway() {
  // Recalculate runway top/height and canvas backing store
}

window.addEventListener('resize', () => {
  if (window.innerWidth !== lastWidth) {
    lastWidth = window.innerWidth;
    measureRunway();
  }
}, { passive: true });
```

---

### 3. 160 desktop PNGs (`1920×1080`) crash iOS Safari

**Why it crashes:** PNG compression only reduces download size, not RAM. Decoded in memory as RGBA bitmaps:
- `1920 × 1080 × 4 bytes ≈ 8.3 MB` per frame
- `160 frames × 8.3 MB ≈ 1.33 GB` held simultaneously in `Image[]`

iOS Safari's per-tab memory limit (~300–500 MB) immediately triggers a Jetsam kill and reloads the tab.

**Fix — Tiered Media & Bounded-Memory Strategy:**

| Tier | Detection | Asset Strategy | Peak Memory |
| :--- | :--- | :--- | :--- |
| **Desktop** | `>= 1024px`, fine pointer, no reduced motion | 90–120 **WebP/AVIF** frames @ `1440×810` (or `1920×1080`) with sliding-window `ImageBitmap` cache | ~100–130 MB |
| **Mobile (capable)** | `< 1024px` or `(pointer: coarse)` | **48–60 WebP/AVIF frames** @ `720×480` (or `720×720` square crop for portrait) + **12-frame sliding window** with explicit `.close()` | **~18–25 MB** |
| **Low-memory / Save-Data / Reduced Motion** | `prefers-reduced-motion: reduce`, `navigator.connection?.saveData`, or `navigator.deviceMemory <= 4` | **4–5 keyframe WebP stills** (1 per beat) with GPU `opacity`/`transform` crossfade—no frame sequence at all | **~5–8 MB** |

**Key implementation rules for the frame player:**
1. **Switch PNG → WebP/AVIF** and serve mobile-sized dimensions (don't ship 1080p frames to a 390px screen).
2. **Eagerly load only frame 0** (as the LCP poster image), then start fetching frames only when the section is within `200%` of the viewport (`IntersectionObserver`).
3. **Never retain all decoded bitmaps.** Keep a small sliding window (e.g., `currentFrame - 4` to `currentFrame + 8`) decoded via `createImageBitmap(blob)` and **explicitly call `bitmap.close()`** when evicting frames outside the window so GPU/RAM memory frees immediately instead of waiting for GC:

```js
const WINDOW_BEHIND = 4;
const WINDOW_AHEAD = 8;
const bitmaps = new Map(); // frameIndex -> ImageBitmap

async function ensureWindow(centerIdx, totalFrames, getFrameUrl) {
  const min = Math.max(0, centerIdx - WINDOW_BEHIND);
  const max = Math.min(totalFrames - 1, centerIdx + WINDOW_AHEAD);

  // 1. Evict and immediately free GPU/bitmap memory outside the window
  for (const [idx, bmp] of bitmaps.entries()) {
    if (idx < min || idx > max) {
      bmp.close();
      bitmaps.delete(idx);
    }
  }

  // 2. Fetch + decode only missing frames in the active window
  for (let i = min; i <= max; i++) {
    if (bitmaps.has(i)) continue;
    bitmaps.set(i, null); // in-flight sentinel
    fetch(getFrameUrl(i))
      .then((r) => r.blob())
      .then((blob) => createImageBitmap(blob))
      .then((bmp) => {
        // Guard in case user scrolled past while decoding
        if (i < min || i > max) {
          bmp.close();
          bitmaps.delete(i);
        } else {
          bitmaps.set(i, bmp);
        }
      })
      .catch(() => bitmaps.delete(i));
  }
}
```

*(Note: If you want an even simpler, zero-jank mobile fallback for mid-range Android, skip frame scrubbing below `768px` altogether and use the 4-beat keyframe crossfade—most users prefer it over scrubbing on a small touchscreen anyway.)*

---

### 4. `height: 900vh` scroll runway feels endless on mobile

**Why it breaks:** On a 750px phone viewport, `900vh` is ~6,750px of vertical scrolling (~15–20 thumb swipes) for 4 beats.

**Fix:**
- **Trim the mobile runway to `300svh`–`340svh`** (~`55–60svh` of travel per beat, or ~1–1.5 thumb flicks per beat). That keeps the scrub responsive without feeling like a marathon.
- **Add a tappable 4-beat progress rail** (e.g., *Objective · Prism · Coating · Eyepiece*) pinned inside the sticky stage so users see how many beats remain and can tap to jump directly.
- **Stack cleanly for `prefers-reduced-motion: reduce`** (or optionally `< 640px` if you choose the non-scrubbed card fallback) with `height: auto` and `position: static`.

---

### Combined CSS (Fixes #1, #2, and #4 together)

```css
html,
body,
.page-shell {
  overflow-x: clip;
}

.cutaway-runway {
  position: relative;
  /* Desktop: comfortable 4-beat runway (~125vh per beat) */
  height: 550vh;
  height: 550svh;
  /* Match stage background so collapsing mobile bars never reveal a seam */
  background: #0b0d10;
}

.cutaway-stage {
  position: sticky;
  top: 0;
  /* Static small viewport height: never jumps when iOS Safari bars animate */
  height: 100vh;
  height: 100svh;
  width: 100%;
  display: grid;
  grid-template-rows: 1fr auto;
  padding:
    max(16px, env(safe-area-inset-top))
    16px
    max(20px, env(safe-area-inset-bottom));
  background: #0b0d10;
  /* Prevent canvas/text repaints from leaking layout work */
  contain: layout style;
}

.cutaway-canvas {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}

/* Mobile: shorten runway from 900vh -> 320svh (~55svh travel per beat) */
@media (max-width: 1023px), (pointer: coarse) {
  .cutaway-runway {
    height: 320vh;
    height: 320svh;
  }
}

/* Reduced motion (or low-power fallback class .cutaway-static): no sticky scrub */
@media (prefers-reduced-motion: reduce) {
  .cutaway-runway {
    height: auto;
  }

  .cutaway-stage {
    position: static;
    height: auto;
    display: flex;
    flex-direction: column;
    gap: 32px;
  }
}
```

### Quick QA Checklist After Applying
- **iOS Safari:** Scroll down and back up across the cutaway; verify the stage sticks immediately, doesn't resize when the URL bar collapses/expands, and stays under ~100 MB in Safari Web Inspector's Memory timeline.
- **Mid-range Android (Chrome):** Throttle CPU 4× and network to Slow 4G; verify frame 0 renders immediately, scrolling through all 4 beats takes ~4–6 thumb flicks, and low-memory devices fall back cleanly to the 4 keyframe stills.
