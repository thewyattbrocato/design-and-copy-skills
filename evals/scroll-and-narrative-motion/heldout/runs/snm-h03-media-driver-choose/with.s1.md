### 1. Long-Form Expedition Story (1,800 words + 6 inline diagrams)
- **Recommendation:** **CSS scroll-driven `view()` / `scroll()`** (on DOM/SVG diagrams, plus an optional `scroll(root block)` reading-progress bar).
- **Why it wins:** Runs off the main thread on the compositor (`transform` and `opacity` only) with zero JavaScript bundle weight—critical when 60% of readers are on phones over cellular. Wrapping animations in `@supports (animation-timeline: view())` keeps all prose and diagrams visible at `opacity: 1` by default, avoiding the JS payload and `opacity: 0` failure mode of a **threshold one-shot reveal**. It adds light editorial pacing over **no scroll motion** without pinning the reader, and avoids the megabytes of wasted payload and RAM that **canvas frame sequences** or **video** would incur for vector/inline diagrams.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Keep native scrolling untouched and diagrams inline in normal document flow (no pinned stages), using subtle entrance travel (`animation-range: entry 0% cover 30%`) and `scroll-margin-top` on chapter headings so anchor jumps clear any sticky header.
  - **Reduced motion (`prefers-reduced-motion: reduce`):** Gate all `view()`/`scroll()` rules inside `@media (prefers-reduced-motion: no-preference)`. Diagrams render statically in their final state (`opacity: 1; transform: none`) and any animated progress bar is omitted or static.

---

### 2. Compact Jacket Seam Closure Showcase (60 angles, pause on exact stitch details)
- **Recommendation:** **Canvas frame sequence** (compressed WebP/JPEG frames, poster-first, resolution-capped).
- **Why it wins:** A 60-angle photographic rotation where buyers pause on exact stitch details requires instant bidirectional seeking and crisp still frames. A `<canvas>` WebP/JPEG sequence addresses exact frame indices cleanly across Safari and mobile without the codec, byte-range, or seek-in-flight quirks of **all-intra scrubbed video** (which only pays off at much higher frame counts where hardware decode beats bitmap RAM—and standard long-GOP MP4s stall on reverse seeks). **CSS `view()`/`scroll()`** and **threshold reveals** cannot smoothly interpolate 60 photorealistic angles, **no scroll motion** loses continuous spatial inspection, and a **play-button video** forces buyers to fight a timeline on a ~2-second clip. Render frame 0 immediately as an `<img>` poster, size any sticky stage with `100svh` (with `100vh` fallback) and `overflow-x: clip` on ancestors, and build brief dwell plateaus on key stitch angles.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Decoded RGBA memory scales as `width × height × 4 × 60`, which can crash mobile Safari if unbudgeted. Cap canvas dimensions (`≤ 720px` wide) and `devicePixelRatio` (`≤ 1.5–2`) with priority-wave loading, or step down on small viewports and `navigator.connection?.saveData` to **4–6 keyframe stills** (unpinned stacked beats or a tap/slider angle selector) with a shortened/unpinned runway.
  - **Reduced motion (`prefers-reduced-motion: reduce`):** Scroll-scrubbed rotation is not exempt under WCAG 2.3.3. Disable scroll scrubbing, collapse any tall pinned runway (`min-block-size: auto`), and present the poster with explicit **stepped controls** (Previous/Next buttons or 4–6 labeled keyframe thumbnails) so every stitch detail remains inspectable without continuous motion.

---

### 3. 90-Second Membrane Testing Explainer (spoken narration)
- **Recommendation:** **Standard play-button video** (`<video controls>`, poster frame, captions, no autoplay).
- **Why it wins:** Spoken narration and 90 seconds of timed lab footage require a clock-driven player with audio, play/pause, timeline scrubbing, volume, and closed captions (`<track>`). **All-intra scrubbed video** and **canvas frame sequences** require stripping audio and are only viable for short, silent visual states (scrubbing 90 seconds / 2,160+ frames would blow up bandwidth and RAM while breaking the speech). **CSS scroll-driven motion**, **threshold reveals**, and **no scroll motion** cannot deliver synchronized narration and demonstration footage.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Ship a lightweight poster image with `preload="metadata"` so cellular visitors do not download 90 seconds of video until they tap Play, add `playsinline`, and provide native touch controls plus captions for muted viewing.
  - **Reduced motion (`prefers-reduced-motion: reduce`):** No autoplay, no scroll-triggered playback, and no entrance movement on the player container; the video rests on its static poster until explicitly played, paired with captions and a readable text transcript.

---

### 4. Product Specification Table & Waterproof-Rating Comparison Matrix
- **Recommendation:** **No scroll motion**.
- **Why it wins:** Spec tables and comparison matrices are lookup and decision surfaces—buyers scan columns, jump via anchors, use `Ctrl+F` for exact hydrostatic-head/breathability numbers, and compare rows side by side. **Threshold one-shot reveals** and **CSS `view()`/`scroll()`** add latency, interfere with fast scanning, and risk hiding data; **canvas sequences** and **video** break accessibility, text selection, and find-in-page. Use clean typography, tabular numerals, sticky headers, and `scroll-margin-top` on section anchors instead.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Zero scroll animation; all rows stay immediately visible in the DOM inside a standard horizontal-scroll table wrapper (or static stacked comparison cards) so buyers can read and compare numbers without layout jumps.
  - **Reduced motion (`prefers-reduced-motion: reduce`):** Fully compliant out of the box—completely static with instant anchor jumps (`scroll-behavior: auto`).
