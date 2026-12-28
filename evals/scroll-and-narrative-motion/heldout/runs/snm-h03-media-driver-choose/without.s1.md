### 1. Long-Form Expedition Story (1,800 words + 6 inline diagrams, ~60% mobile cellular)
* **Recommendation:** **Threshold one-shot reveal** (applied *only* to the 6 inline diagrams via `IntersectionObserver`, while keeping all 1,800 words of body prose completely static).
* **Why it wins over the alternatives:**
  * **vs. CSS scroll-driven `view()`/`scroll()`:** Continuous scroll-linked animation ties diagram visibility and position to exact scroll depth—if a reader stops mid-scroll to read a caption or scrolls back up to re-read a paragraph, diagrams sit half-faded or reverse-animate. One-shot reveals fire once and stay settled.
  * **vs. Canvas frame sequence / all-intra scrubbed video:** Both add megabytes of media payload that punish 60% cellular traffic and are overkill for 6 inline editorial diagrams.
  * **vs. No scroll motion:** Keeping prose static protects reading flow, while a restrained one-shot entrance on the 6 diagrams adds light editorial pacing across a long article at near-zero bandwidth and CPU cost.
* **Mobile behavior:** Never animate or delay body text. Trigger diagram reveals early (generous `rootMargin`, low threshold) with a short duration (~250–350ms) and minimal travel (8–12px or opacity-only) so fast scrollers never hit blank holes. Reserve intrinsic `aspect-ratio` / dimensions on every diagram to prevent layout shift over slow cellular loads.
* **Reduced-motion behavior (`prefers-reduced-motion: reduce`):** Remove all translation/scale; render all 6 diagrams immediately visible at full opacity with no entrance transition (or at most a brief, instant-feeling opacity fade, though instant visibility is cleanest for reading).

---

### 2. Compact Waterproof Jacket Seam Showcase (60 angles, pause on exact stitch details)
* **Recommendation:** **Canvas frame sequence** (60 optimized WebP/AVIF stills drawn to `<canvas>`, driven by scroll progress on desktop or direct touch-drag/scrubber).
* **Why it wins over the alternatives:**
  * **vs. All-intra scrubbed video:** Even with all-intra encoding, `video.currentTime` scrubbing suffers from decode/paint lag and hardware decoder throttling on mobile Safari and mid-tier Android, and 4:2:0 video chroma subsampling softens fine stitch textures when paused. Drawing decoded bitmaps to `<canvas>` gives instantaneous, 1:1 frame accuracy in both directions and razor-sharp paused detail.
  * **vs. CSS scroll-driven `view()`/`scroll()`:** CSS cannot smoothly step through 60 high-res angles without packing them into a giant sprite sheet, which blows past mobile GPU max-texture-size limits and prevents progressive frame hydration.
  * **vs. Standard play-button video / threshold reveal / no scroll motion:** None allow smooth, direct 60-angle inspection with exact-frame pausing.
* **Mobile behavior:** Avoid a tall sticky scroll-jacking runway on small screens—switch to a compact horizontal touch-drag turntable paired with a tactile range slider so vertical scrolling stays natural. Serve viewport-sized WebP/AVIF frames, load frame 0 immediately as an `<img>` poster, hydrate progressively (e.g., every 4th frame first, then fill in), and halve to 30 frames when `navigator.connection.saveData` is enabled.
* **Reduced-motion behavior (`prefers-reduced-motion: reduce`):** Disable scroll-driven rotation entirely. Display the crisp default angle with discrete, user-initiated controls—a range slider ("Angle 1–60") or 4–6 labeled key-angle buttons (e.g., *Outer Flap*, *Welded Tape*, *Corner Bar-Tack*, *Interior Seam*) that snap directly to the selected high-res frame with no continuous motion.

---

### 3. 90-Second Lead Textile Engineer Membrane-Testing Video (with spoken narration)
* **Recommendation:** **Standard play-button video** (`<video controls>` with poster image, closed captions `<track>`, and adaptive streaming via HLS/DASH or progressive MP4).
* **Why it wins over the alternatives:**
  * **vs. All-intra scrubbed video / canvas frame sequence:** Spoken narration requires linear, real-time playback—tying a 90-second talk to scroll breaks audio intelligibility and violates browser autoplay-with-sound rules. At ~2,160–2,700 frames, inter-frame video compression (H.264/HEVC/AV1) is an order of magnitude smaller than all-intra video or a frame sequence.
  * **vs. CSS scroll-driven / threshold reveal / no scroll motion:** These are not playback mediums; the video player itself should sit stably in the layout without scroll-linked scaling or parallax that distracts from watching or obscures controls.
* **Mobile behavior:** Use `preload="metadata"` (or `"none"` under `Save-Data`) with a sharp poster image so cellular visitors do not download video before tapping Play. Include `playsinline` (allowing inline playback on iOS without forced fullscreen), adaptive bitrate streaming to prevent cellular stalls, touch-friendly controls, captions enabled by default when muted, and a collapsible text transcript for silent viewing.
* **Reduced-motion behavior (`prefers-reduced-motion: reduce`):** Do not autoplay—even as a muted background preview loop. Show the static poster frame with a prominent Play button and begin playback only on explicit user action.

---

### 4. Product Specification Table & Waterproof-Rating Comparison Matrix
* **Recommendation:** **No scroll motion**.
* **Why it wins over the alternatives:**
  * **vs. Threshold one-shot reveal:** Buyers looking up exact hydrostatic head (mm), MVTR breathability, and denier specs are doing precision scanning, not narrative browsing. Staggered row/column reveals add artificial latency, disrupt `Cmd+F` / anchor-link jumps, and break spatial memory when scrolling rapidly back and forth.
  * **vs. CSS scroll-driven `view()`/`scroll()`:** Animating opacity, scale, or position on scroll turns a reference matrix into a moving target (sticky headers and sticky first columns are static CSS positioning, not scroll motion).
  * **vs. Canvas / video options:** Non-selectable, unsearchable, inaccessible to screen readers, and unsuitable for tabular data.
* **Mobile behavior:** Keep vertical scrolling completely static. Use native horizontal overflow (`overflow-x: auto`) with a sticky first column (spec label or model name) and a subtle static edge fade indicating horizontal scrollability—or a simple product-selector dropdown to compare two models side by side without pinching/zooming.
* **Reduced-motion behavior (`prefers-reduced-motion: reduce`):** Already compliant by default with zero scroll motion. Ensure interactive state changes (column sorting, metric/imperial unit toggles, row highlight on focus/hover) snap instantaneously without transition animations.
