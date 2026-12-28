Here is one committed recommendation per section, why it beats the other options, and how it should behave on mobile and under reduced motion.

---

### 1. Long-Form Expedition Story (1,800 words, 6 inline diagrams, ~60% mobile cellular)
* **Recommendation:** **Threshold one-shot reveal** (applied *only* to the 6 inline diagrams; keep all 1,800 words of narrative prose static).
* **Why it wins:**
  * **Zero extra media payload:** Triggering a single CSS transition via `IntersectionObserver` adds almost no JS/network weight over cellular connections, unlike a **canvas frame sequence** or **all-intra scrubbed video**, which would blow the mobile data budget for static illustrations.
  * **Respects reading flow:** Unlike **CSS scroll-driven `view()`/`scroll()`**, a one-shot reveal runs once as a diagram enters the viewport and gets out of the way. Continuous scroll-linked motion competes with reading focus, re-triggers when scrolling back up to re-read a paragraph, and can jitter when mobile browser chrome resizes the viewport.
  * **Why not no scroll motion:** A gentle, single-pass reveal on the 6 diagrams adds light editorial pacing and separates technical figures from dense text without delaying comprehension—provided the prose itself is never gated or faded in.
* **Mobile & reduced-motion behavior:**
  * **Mobile:** Reserve exact `width`/`height` (or `aspect-ratio`) on every diagram container to prevent layout shift, lazy-load below-the-fold diagrams (`loading="lazy"`), and animate only compositor-friendly properties (`opacity`, tiny `translateY` of 8–12px). Ensure diagrams default to visible if JS fails.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** Remove all translation/movement; render diagrams immediately visible (or use a brief, sub-200ms opacity-only fade if desired, with immediate visibility preferred).

---

### 2. Compact 60-Angle Waterproof Jacket Seam Showcase
* **Recommendation:** **Canvas frame sequence** (60 still frames in AVIF/WebP drawn onto `<canvas>`, driven by pointer/drag or bounded scroll progress).
* **Why it wins:**
  * **Exact frame accuracy and crisp stitch detail:** Pausing on specific stitch details requires deterministic, instantaneous random access to frame `N`. **All-intra scrubbed video** suffers from `<video>` `currentTime` seek latency, reverse-scrub stutter, iOS autoplay/decode quirks, and `4:2:0` chroma subsampling that softens fine thread and seam-tape edges. Modern still formats (AVIF/WebP) keep crisp micro-detail at smaller total byte size for just 60 frames.
  * **Progressive loading:** You can render frame 0 immediately, load a coarse pass (e.g., every 4th frame) so rotation works right away, and backfill the remaining frames—something a single video stream handles poorly.
  * **Why not CSS `view()`/`scroll()`:** Pure CSS cannot swap 60 high-resolution frames cleanly without a giant sprite sheet that easily exceeds mobile GPU max texture sizes (often 4096×4096px) and spikes memory.
  * **Why not standard play-button video:** A play/pause timeline makes it clumsy to inspect exact angles back and forth.
* **Mobile & reduced-motion behavior:**
  * **Mobile:** Serve viewport-sized frame renditions (cap canvas DPR to ~1.5x–2x as needed), prioritize frame 0 + coarse steps (or step down to 24–30 angles when `Save-Data` is enabled), and make horizontal touch-drag / an accessible range slider the primary control rather than vertical scroll-jacking so users can hold an exact stitch angle without fighting page scroll.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** Disable any scroll-tied or automatic rotation. Display frame 0 as a crisp static image paired with a manual angle slider and/or 3–4 discrete "key angle" buttons (e.g., *Outer Flap*, *Seam Tape*, *Stitch Line*, *Interior*) that switch frames cleanly on user interaction.

---

### 3. 90-Second Membrane Testing Video with Spoken Narration
* **Recommendation:** **Standard play-button video** (`<video controls preload="metadata" poster="...">` with captions and a transcript).
* **Why it wins:**
  * **Spoken audio demands real-time playback:** **All-intra scrubbed video**, **canvas frame sequences**, and **CSS scroll-driven** motion tie playback to scroll position, which destroys speech intelligibility, breaks audio sync, and forces readers to scroll steadily for 90 seconds just to listen.
  * **Compression efficiency:** Standard inter-frame compression (H.264/AV1 via adaptive HLS or MP4) is vastly smaller than 90 seconds of all-intra video or ~2,700 canvas frames.
  * **Essential user controls:** Technical explanations require play/pause, timeline scrubbing, volume, playback speed, fullscreen, and closed captions (`<track kind="captions">`), all of which come native with a standard player.
* **Mobile & reduced-motion behavior:**
  * **Mobile:** Use `preload="metadata"` (or `"none"`) with an optimized static poster image so cellular visitors download zero video bytes until they tap play. Include `playsinline`, adaptive bitrate streaming (or a mobile-sized MP4), and easily toggleable captions for sound-off viewing.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** Never autoplay (even muted). Remain paused on the static poster until the user explicitly initiates playback, and provide captions plus a readable text transcript directly below or via a disclosure toggle.

---

### 4. Product Specification Table & Waterproof-Rating Comparison Matrix
* **Recommendation:** **No scroll motion**.
* **Why it wins:**
  * **Immediate lookup beats choreography:** Buyers comparing hydrostatic head, breathability, denier, and weight scan rapidly across rows and columns, jump via anchor links, and use Find-in-Page (`Cmd/Ctrl+F`). Even a **threshold one-shot reveal** can leave rows momentarily hidden or faded during fast scrolling or anchor jumps, hurting usability.
  * **Zero distraction or reflow:** **CSS scroll-driven** effects add visual noise while comparing numbers, and **canvas/video** media would break text selection, copy-paste, browser search, and screen-reader table semantics.
  * Keep interactivity strictly functional and non-scroll-driven (sticky headers, subtle row hover highlight, instant column sorting/filtering).
* **Mobile & reduced-motion behavior:**
  * **Mobile:** Render all cells immediately with no entrance animation. Place the table in a clean horizontal scroll container with a sticky first column (metric/product name) and subtle edge-fade cues—or offer a compact product-selector comparison view—so exact numbers remain legible without pinch-zooming.
  * **Reduced motion (`prefers-reduced-motion: reduce`):** Identical behavior—already completely static and instant. Ensure any in-page anchor jumps or sort/filter updates happen immediately (`scroll-behavior: auto`) with no animated row shuffling.
