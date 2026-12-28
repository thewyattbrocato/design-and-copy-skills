### 1. Long-Form Expedition Story (1,800 words, 6 inline diagrams, ~60% mobile/cellular)
- **Recommendation:** **CSS scroll-driven `view()`/`scroll()`** (with inline diagrams as lightweight SVG/DOM or static stills).
- **Why it wins:** With 60% of readers on phones over cellular connections, a zero-JS, compositor-thread CSS timeline gives subtle editorial pacing—bounded `view()` reveals on the 6 inline diagrams (`animation-range: entry 0% cover 30%`, animating `transform` and `opacity` only) and an optional `scroll()` reading progress bar—without shipping a JS scroll runtime or heavy media. It beats **threshold one-shot reveals** (if JS-driven via `IntersectionObserver`) by eliminating script overhead, beats **canvas/video scrubbing** by avoiding huge cellular payloads and tedious pinned runways around 1,800 words of prose, and beats **no scroll motion** when gentle visual orientation helps readers track a long editorial piece. Body prose stays static and native scroll stays untouched.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Keep all text and diagrams visible in base HTML/CSS (`opacity: 1; transform: none;`) and guard animations with `@supports (animation-timeline: view())` / `@supports (animation-timeline: scroll())` so slow connections, no-JS loads, and older browsers render immediately with no blank gaps. Keep diagrams in normal stacked document flow (no pinned stages) and set `scroll-margin-top` on section headings for anchor jumps.
  - **Reduced motion:** Scope both `view()` and `scroll()` rules inside `@media (prefers-reduced-motion: no-preference)`. Under `prefers-reduced-motion: reduce`, all scroll-linked reveals and progress animations turn off and every diagram renders statically in place.

---

### 2. Waterproof Jacket Seam Closure Showcase (60-angle rotation, pause on exact stitch details)
- **Recommendation:** **`<canvas>` frame sequence** (60 compressed WebP/JPEG frames, poster-first, driven by scroll or drag on a compact stage).
- **Why it wins:** Photorealistic 60-angle lighting and crisp stitch inspection cannot be achieved with **CSS `view()`/`scroll()`**, **threshold reveals**, or **no scroll motion**, and a **standard play-button video** forces readers to hunt with a media scrubber instead of smoothly inspecting angles. It beats **all-intra scrubbed video** at 60 frames because `<canvas>` delivers instant, frame-exact bidirectional seeks and razor-sharp paused frames across Safari and mobile without video codec quirks, CDN byte-range seek latency, or seek-in-flight stalls (normal long-GOP MP4s stall outright on reverse/random seeks). At 60 frames, right-sized container dimensions keep decoded RGBA memory (`width × height × 4 × 60`) safely within budget.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Paint frame 0 immediately as a standard `<img>` poster so FCP never waits for the sequence. Use WebP/JPEG (never uncompressed PNG), cap canvas backing DPR (`1.5–2` max) and dimensions (`≤ 720px` wide), and load in priority waves (poster + coarse keyframe stride first, then fill in-between frames)—stepping down to 4–6 keyframe stills on constrained/cellular (`saveData`) connections. If pinned on scroll, size the stage with `100svh` (with `100vh` fallback), keep `overflow-x: clip` (never `overflow: hidden`) on ancestors, and shorten or unpin the runway on narrow viewports.
  - **Reduced motion:** Under `@media (prefers-reduced-motion: reduce)` (WCAG 2.3.3 applies to scroll-triggered motion), disable scroll-scrubbed rotation completely, collapse any tall pinned runway (`min-block-size: auto`), and provide static keyframe stills or explicit Previous/Next angle buttons so readers can inspect every stitch detail without motion.

---

### 3. 90-Second Membrane Testing Explainer (lead textile engineer with spoken narration)
- **Recommendation:** **Standard play-button video** (`<video controls>` with poster frame, captions, and transcript).
- **Why it wins:** Spoken narration and 90 seconds of continuous, timed explanation require a clock-driven player with play/pause, volume, timeline scrubbing, and synchronized captions. It beats **all-intra scrubbed video** and **canvas frame sequences** decisively—scrubbing requires stripping audio and 90 seconds of individual frames would create an enormous, tab-crashing payload—and beats **CSS `view()`/`scroll()`**, **threshold reveals**, and **no scroll motion** because the content is a narrated film rather than a scroll-linked visual state.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Use native `<video controls playsinline preload="metadata">` with a lightweight `poster` image so cellular readers do not download video bytes until they tap play. Include `<track kind="captions">` and a text transcript below.
  - **Reduced motion:** Never autoplay or auto-loop; playback starts only on explicit user action, with the static poster, captions, and transcript immediately usable.

---

### 4. Product Specification Table & Waterproof-Rating Comparison Matrix
- **Recommendation:** **No scroll motion**.
- **Why it wins:** Comparison matrices and spec tables are utility reference surfaces where buyers scan quickly, compare exact figures across rows, jump via anchors, and use `Ctrl+F`. Any **threshold reveal**, **CSS `view()`/`scroll()`**, pinning, or scrubbed media adds visual friction, delays data legibility, and risks obscuring numbers during fast scrolling. Instant, static rendering with clean typography and native scroll speed wins outright.
- **Mobile & reduced-motion behavior:**
  - **Mobile:** Fully static, immediately visible HTML (`opacity: 1`) with native scrolling (e.g., an accessible horizontal scroll wrapper or responsive stacked rows) and `scroll-margin-top` on section anchors so jump links clear sticky headers.
  - **Reduced motion:** Identical static experience—zero motion to suppress, with full parity for keyboard navigation, screen readers, and find-in-page.

---

*Assumption: Evergreen browser support with progressive enhancement and native OS scrolling (no scroll-jacking).*
