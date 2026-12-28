Here is one committed recommendation for each section, ordered by item:

---

### 1. Long-form expedition story (1,800 words, 6 inline diagrams, ~60% mobile cellular)
* **Recommendation:** **CSS scroll-driven `view()`/`scroll()`** (paired with lightweight inline SVG/DOM diagrams).
* **Why it wins:**
  * **Zero JS payload over cellular:** Unlike a JS **threshold one-shot reveal** (`IntersectionObserver`), CSS `scroll()` (for an optional top reading-progress bar using `transform: scaleX()`) and `view()` (for subtle diagram entrances bounded to `animation-range: entry 0% cover 30%`) ship zero script weight, run off the main thread on the compositor, and never trap content at `opacity: 0` if scripts stall.
  * **Editorial pacing without friction:** Unlike **no scroll motion**, light scroll-linked pacing reinforces a narrative feature without pinning or hijacking scroll. Unlike **canvas sequences** or **video**, inline SVG/DOM diagrams keep cellular transfer tiny and text crisp.
  * **Safe progressive enhancement:** Keep base HTML at `opacity: 1; transform: none;` and guard the animations inside `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)`.
* **Mobile & reduced-motion behavior:**
  * **Mobile / cellular:** Keep normal document flow (no sticky pinning or tall scroll runways), render the 6 diagrams as inline SVG/HTML, and ensure `view()` entrances complete early so thumb-scrolling never feels sluggish.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** All `scroll()` and `view()` animations are bypassed completely; the progress bar and diagram entrance transforms turn off, leaving the full 1,800-word story and all 6 diagrams statically visible.

---

### 2. Compact waterproof jacket seam showcase (60 rotation angles, pause on exact stitch details)
* **Recommendation:** **Canvas frame sequence** (60 compressed WebP/JPEG frames rendered to `<canvas>` inside a compact sticky scroll stage, with frame 0 painted immediately as a poster).
* **Why it wins:**
  * **Instant, crisp frame-exact pausing:** At 60 frames, a compressed WebP/JPEG `<canvas>` sequence gives instant bidirectional seeks and razor-sharp paused frames on individual stitches—avoiding the byte-range seek latency and mobile codec quirks of **all-intra scrubbed video** (and avoiding standard long-GOP MP4s entirely, which stall on reverse/random seeks).
  * **Handles photorealistic 3D detail:** **CSS `view()`/`scroll()`** and **threshold reveals** cannot rotate photorealistic fabric and lighting across 60 angles, while a **play-button video** forces buyers to fight a coarse timeline scrubber instead of directly inspecting angles.
  * **Implementation guardrails:** Budget decoded RGBA RAM (`width × height × 4 × 60`; never use uncompressed PNG), size the sticky stage with `100svh` (plus `100vh` fallback) so mobile address-bar collapse does not cause jumps, and use `overflow-x: clip` (never `overflow: hidden`) on ancestors so `position: sticky` works.
* **Mobile & reduced-motion behavior:**
  * **Mobile / cellular:** Cap canvas backing dimensions (`<= 720px` wide) and `devicePixelRatio` (`<= 1.5–2`), preload the poster + coarse keyframe stride first, and shorten the scroll runway—or step down on constrained/`saveData` connections to 4–6 keyframe stills with tap controls so mobile Safari does not exhaust memory or force endless thumb-scrolling.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** Disable scroll-scrubbed rotation and collapse the pinned runway (`min-block-size: auto`); display the static poster plus discrete angle buttons (or Previous/Next controls) so users can inspect every stitch detail with zero continuous motion (WCAG 2.3.3).

---

### 3. 90-second textile engineer membrane-testing video with spoken narration
* **Recommendation:** **Standard play-button video** (`<video controls playsinline preload="metadata" poster="...">` with WebVTT captions, transcript, and no autoplay).
* **Why it wins:**
  * **Clock-driven speech requires a real player:** Spoken narration and 90 seconds of continuous explanation break if tied to scroll position. **All-intra scrubbed video** or a **canvas frame sequence** (~2,160–2,700 frames) would destroy audio intelligibility and blow up bandwidth and RAM into hundreds of megabytes or gigabytes.
  * **Proper user control:** A native player gives viewers play/pause, timeline seeking, volume, fullscreen, and captions, which **CSS scroll-driven**, **threshold reveals**, or **no scroll motion** cannot replace.
* **Mobile & reduced-motion behavior:**
  * **Mobile / cellular:** Use `preload="metadata"` with a lightweight `poster` image so cellular visitors do not download a 90-second file unless they press Play; include `playsinline` and captions for sound-off mobile viewing.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** No autoplay and no scroll-triggered entrance or playback; playback starts only on explicit user action, with captions and a text transcript available alongside the player.

---

### 4. Product specification table and waterproof-rating comparison matrix
* **Recommendation:** **No scroll motion** (static semantic HTML table/matrix with native scrolling).
* **Why it wins:**
  * **Utility lookup demands zero friction:** Buyers comparing exact waterproof ratings scan rapidly, jump between rows, and use `Ctrl+F`. **Threshold reveals** and **CSS `view()`/`scroll()`** delay legibility, add visual noise, and risk hiding rows until scrolled.
  * **Searchable, accessible DOM data:** **Canvas sequences** and **video** are completely inappropriate for tabular numbers that must remain selectable, searchable, and screen-reader navigable.
* **Mobile & reduced-motion behavior:**
  * **Mobile:** Render immediately with no animation; use a clean responsive horizontal scroll wrapper (`overflow-x: auto` scoped to the table container) or stacked comparison layout, plus `scroll-margin-top` on section headings so anchor jumps clear any fixed header.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** Identical static presentation—zero motion to suppress, full keyboard/`Ctrl+F`/screen-reader parity by default.
