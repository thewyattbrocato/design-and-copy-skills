Here is the recommended motion driver and technical medium for each of the four Cairn Field Gear sections, along with why each wins and how it should behave on mobile and under `prefers-reduced-motion`.

---

### 1. Long-form expedition story (1,800 words, 6 inline diagrams, ~60% cellular mobile)
* **Recommendation:** **Threshold one-shot reveal** (applied *only* to the 6 inline diagrams/media callouts; keep the 1,800 words of prose static and immediately visible).
* **Why it wins:**
  * **Over CSS scroll-driven `view()`/`scroll()`:** Continuous scroll-linked motion competes with reading comprehension and ties diagram legibility to an exact scroll position. A one-shot reveal completes cleanly when a diagram enters the viewport and stays still while the reader studies it.
  * **Over canvas frame sequence / all-intra scrubbed video:** With ~60% cellular mobile traffic, downloading multi-megabyte frame stacks or all-intra video for 6 diagrams hurts LCP, data usage, and battery. Lightweight SVGs or compressed static images with a one-shot CSS transition add virtually zero bytes.
  * **Over standard play-button video:** Inline diagrams should be scannable alongside the prose without tap-to-play friction.
  * **Over no scroll motion:** Unlike a reference spec table, an editorial narrative benefits from subtle pacing cues as each visual arrives—without gating or delaying the text.
* **Mobile behavior:** Never hide body text behind scroll reveals. Trigger diagram reveals early (`IntersectionObserver` at ~`0.1` threshold), keep transitions short (200–350 ms, compositor-only `opacity` + ≤ 12 px `translateY`), and disconnect the observer after firing. Lazy-load diagram assets with explicit dimensions to prevent CLS and prefer SVG where possible for cellular speed.
* **Reduced-motion behavior:** Skip the observer entirely and render all 6 diagrams in their final state immediately (`opacity: 1`, `transform: none`).

---

### 2. Compact jacket seam-closure showcase (60 angles, pause on exact stitch details)
* **Recommendation:** **Canvas frame sequence** (60 pre-rendered AVIF/WebP stills drawn to `<canvas>`, scrubbed via scroll progress on desktop and/or direct drag/slider control).
* **Why it wins:**
  * **Over all-intra scrubbed video:** At only 60 discrete angles, a frame sequence gives deterministic 1:1 angle-to-frame mapping and sharper still-image compression for fine stitch details when paused. Even all-intra `<video>` seeking on iOS Safari can stutter, lag asynchronously, or stall under Low Power Mode, whereas decoded `ImageBitmap`/image frames draw synchronously to `<canvas>`.
  * **Over CSS scroll-driven `view()`/`scroll()`:** CSS alone cannot swap 60 high-res photographic angles cleanly without either 60 stacked DOM nodes or a massive sprite sheet that risks exceeding mobile GPU max texture limits.
  * **Over standard play-button video / threshold one-shot reveal / no scroll motion:** None of these let a buyer smoothly scrub through 60 exact angles and stop cleanly on a specific stitch detail.
* **Mobile behavior:** Serve resolution-scaled AVIF/WebP frames and load progressively (fetch ~12–15 evenly spaced keyframes first for immediate coarse rotation, then backfill all 60; cap at 30 frames if `navigator.connection.saveData` is enabled). On touchscreens, prefer direct horizontal touch-drag plus an accessible range slider (rather than a long sticky scroll runway) so momentum scrolling doesn't overshoot the stitch detail.
* **Reduced-motion behavior:** Disable scroll-linked rotation so scrolling the page never spins the garment. Display a crisp default angle with explicit, user-initiated controls—clickable detail hotspots/tabs (e.g., outer tape, inner seam, bar-tack) and a step-able slider/prev-next buttons that jump directly to the selected frame without animated interpolation.

---

### 3. 90-second textile engineer video (membrane testing + spoken narration)
* **Recommendation:** **Standard play-button video** (native `<video>` with controls, static poster frame, captions, and adaptive bitrate or progressive H.264/WebM).
* **Why it wins:**
  * **Over scroll-linked mediums (`view()`/`scroll()`, canvas frame sequence, all-intra scrubbed video):** Spoken narration requires steady real-time playback with synchronized audio; tying playback to scroll destroys audio intelligibility. At 90 seconds (~2,200–2,700 frames), a frame sequence or all-intra video would also be tens to hundreds of megabytes, whereas standard inter-frame video compression keeps the file compact.
  * **Over threshold one-shot reveal / no scroll motion:** Time-based educational content requires explicit playback controls (play/pause, seek, volume, speed, fullscreen, captions).
* **Mobile behavior:** Never autoplay with sound. Render a lightweight poster image with a clear play button and duration badge (`1:30`), use `playsinline` and `preload="metadata"` (or `"none"` on Save-Data) so cellular visitors only download video on tap, include closed captions (`<track kind="captions">`) for sound-off mobile viewing, and provide a collapsible transcript underneath.
* **Reduced-motion behavior:** Keep the poster completely static (no muted autoplay loops or animated preview thumbnails). Playback starts only on explicit user click/tap, with captions and transcript immediately accessible.

---

### 4. Product specification table & waterproof-rating comparison matrix
* **Recommendation:** **No scroll motion**.
* **Why it wins:**
  * **Over threshold one-shot reveal:** Buyers looking up exact numbers (hydrostatic head, MVTR breathability, seam width, weight) scan rapidly, jump via anchor links, and use `Cmd/Ctrl+F`. Staggered or scroll-triggered reveals add perceptual lag and temporarily obscure data.
  * **Over CSS scroll-driven `view()`/`scroll()`:** Moving or transforming rows/columns on scroll breaks visual alignment and makes side-by-side numerical comparison harder.
  * **Over canvas frame sequence / scrubbed video / play-button video:** Tabular specs must remain semantic HTML (`<table>`) for accessibility, copy-paste, screen readers, and in-page search.
* **Mobile behavior:** Keep all cells immediately visible with zero entrance animation. Wrap the table in a horizontally scrollable container with a sticky first column (spec label or product name) and subtle edge-fade scroll cues—or offer a 2-model comparison picker—so exact figures stay aligned on narrow viewports.
* **Reduced-motion behavior:** Identical to default (already static). Ensure any in-page jumps or horizontal scroll buttons use `scroll-behavior: auto` rather than smooth scrolling, and keep unit toggles (e.g., metric/imperial) instantaneous with no number-rolling transitions.

---

### Quick Summary

| Section | Motion Driver & Medium | Mobile Priority | Reduced-Motion Rule |
| :--- | :--- | :--- | :--- |
| **1. Expedition story** | Threshold one-shot reveal (diagrams only) | Immediate text; SVG/lazy diagrams; early low-threshold trigger | Diagrams render immediately at `opacity: 1`, no observer |
| **2. Seam showcase** | Canvas frame sequence (60 angles) | Progressive keyframe load; touch-drag / slider over scroll-hijack | No scroll-linked spin; static angle + discrete controls/presets |
| **3. Engineer video** | Standard play-button video | Static poster, `preload="metadata"`, `playsinline`, captions + transcript | No autoplay or animated previews; user-initiated play only |
| **4. Spec matrix** | No scroll motion | Semantic `<table>`, horizontal scroll + sticky first column | Already static; disable smooth scroll and transition delays |
