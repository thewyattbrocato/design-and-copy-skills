Do not launch this prototype as-is. It has **two launch-blocking architectural flaws** (the video scrubbing pipeline and scroll hijacking) and **three high-impact accessibility, resilience, and mobile layout defects**.

Here are the problems ranked worst-first, with concrete fixes for each.

---

### 1. [Critical] 4K H.264 (10s GOP + muxed audio) scrubbed via `video.currentTime` in a raw `scroll` listener
**Why it breaks:**
- **Decoder stalls from the 10-second keyframe interval:** At 24fps, a 10s GOP puts ~240 frames between I-frames. Every seek—especially when scrolling *backward*—forces the browser to jump back to the previous I-frame and decode every intermediate 4K P/B-frame sequentially before rendering one frame.
- **Seek thrashing:** Writing `video.currentTime` directly inside `scroll` fires at 60–120Hz, piling up overlapping seeks faster than the decoder can settle and locking up the main thread.
- **Wasted bandwidth & mobile breakage:** Shipping a single 4K file to all devices stalls on slower connections (seeking into unbuffered ranges triggers network stalls) and hits iOS Safari memory/decoder limits. Leaving the stereo audio track muxed in wastes bytes, adds audio-sync seek overhead, and conflicts with silent/inline mobile playback rules.

**Concrete fixes:**
- **Preferred (most reliable, instant reverse scrub): Canvas image sequence.** Export responsive WebP/AVIF frame sequences (e.g., 1440–1920px desktop, 720–960px mobile). Eagerly load frame 0 (for LCP) and the first few frames, stream the rest in priority order, and draw the nearest loaded frame to `<canvas>` inside a `requestAnimationFrame` loop.
- **If you must keep `<video>`:**
  1. Re-encode as **all-intra (every frame is a keyframe)**, strip audio (`-an`), disable B-frames, move the moov atom to the front, and generate responsive sizes (e.g., 1080p desktop, 720p mobile):
     ```bash
     ffmpeg -i hero.mp4 -an -c:v libx264 -profile:v main -pix_fmt yuv420p \
       -g 1 -keyint_min 1 -bf 0 -crf 24 -vf "scale=1920:-2" \
       -movflags +faststart hero-1080p-scrub.mp4
     ```
  2. Set `muted playsinline preload="auto"` and a `poster` image (frame 0). For short clips, `fetch()` the file into a `Blob` URL so seeking never stalls on HTTP range requests.
  3. Decouple scroll reading from seeking—use a passive scroll listener, schedule one `requestAnimationFrame`, and gate writes on `!video.seeking`:
     ```js
     let targetTime = 0, rafId = 0;

     window.addEventListener('scroll', () => {
       const progress = getHeroProgress(); // 0..1
       targetTime = progress * video.duration;
       if (!rafId) rafId = requestAnimationFrame(syncFrame);
     }, { passive: true });

     function syncFrame() {
       rafId = 0;
       if (!video.seeking && Math.abs(video.currentTime - targetTime) > 1 / 48) {
         video.currentTime = targetTime;
       } else if (video.seeking) {
         rafId = requestAnimationFrame(syncFrame);
       }
     }
     ```

---

### 2. [Critical] Custom `wheel` listener with `preventDefault()` and 900ms lerp
**Why it breaks:**
- **Forces non-passive main-thread scrolling:** Calling `preventDefault()` on `wheel` disables compositor-thread scrolling. Every wheel tick now waits on the main thread—amplifying any jank from the hero.
- **Sluggish, disorienting feel:** A 900ms lerp overrides OS trackpad inertia (creating double-smoothed drift on macOS/Precision Touchpads), causes mouse-wheel overshoot, and is a major trigger for motion sickness.
- **Broken input parity:** Hijacking only `wheel` leaves keyboard navigation (`Space`, `PageDown`, arrows), scrollbar dragging, touch scrolling, middle-click autoscroll, and `Cmd+F`/anchor jumps behaving inconsistently or fighting the lerp state.

**Concrete fixes:**
- **Delete the custom `wheel` listener and scroll-position lerp entirely.** Let the browser own native scrolling.
- Build the pinned hero with native CSS `position: sticky; top: 0;` inside a tall scroll track (e.g., `min-height: 300vh`–`400vh`), making sure no ancestor uses `overflow: hidden` (use `overflow: clip` if needed).
- If you want subtle visual polish on frame transitions, smooth only the *rendered frame index* slightly (e.g., quick catch-up over ~80–120ms), never the page's actual scroll position.

---

### 3. [High] No `prefers-reduced-motion` handling
**Why it breaks:**
- The agency's claim that "user-driven scroll motion is exempt" is false. **WCAG 2.3.3 (Animation from Interactions)** explicitly covers scroll-triggered and scroll-scrubbed motion. Large-viewport pinned scrubbing (where the visual field moves differently from vertical scroll) is one of the strongest triggers of vestibular nausea and headaches.

**Concrete fixes:**
- Gate the entire pinned-scrub experience behind `prefers-reduced-motion: no-preference` in both CSS and JS:
  ```css
  @media (prefers-reduced-motion: reduce) {
    .hero-track { height: auto; }
    .hero-stage { position: static; height: auto; }
    .callout { opacity: 1; transform: none; transition: none; }
  }
  ```
- In JS, check `const reduced = window.matchMedia('(prefers-reduced-motion: reduce)')` (and subscribe to `reduced.addEventListener('change', ...)`) to skip scrubbing, show the static hero poster/keyframe (optionally with standard play/pause controls if the video conveys essential info), and render the three callouts statically in normal document flow.

---

### 4. [High] Callout blocks default to `opacity: 0` in CSS and rely solely on `IntersectionObserver`
**Why it breaks:**
- **Invisible content on failure:** If JS fails to load, errors out, is blocked, or is slow on mobile, all three feature callouts stay permanently invisible. Print views and some crawlers/reader modes also capture blank blocks.
- **Broken inside a pinned stage:** If the callouts sit inside a `position: sticky` stage, their viewport intersection doesn't change as the user scrolls through the track—so a naive `IntersectionObserver` on the callouts themselves either fires immediately on load or never fires at the intended scrub points.

**Concrete fixes:**
- **Make callouts visible by default (`opacity: 1`)** in base CSS. Only hide/animate them via progressive enhancement once animation support is confirmed:
  - **Best:** Use CSS Scroll-Driven Animations wrapped in `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)` so unsupported browsers and no-JS states show content immediately.
  - **If using JS/`IntersectionObserver`:** Add a `.js-hero-anim` class on `<html>` only after your script initializes, scope the initial `opacity: 0` strictly under `.js-hero-anim` + `prefers-reduced-motion: no-preference`, and observe **dedicated sentinel divs placed along the scroll track** (not the sticky callouts themselves) with a low threshold (`0.1`).
- Always include `@media print { .callout { opacity: 1 !important; transform: none !important; } }`.

---

### 5. [Medium–High] Pinned stage uses `height: 100vh`
**Why it breaks:**
- On iOS Safari and mobile Chrome, `100vh` equals the **large** viewport height (with browser toolbars collapsed). On initial load when toolbars are visible, a `100vh` sticky stage overflows the screen, clipping lower callouts, bike details, or CTAs.
- On short viewports (landscape phones, split-screen laptops, or 200% zoom), a rigid `100vh` container can clip or overlap text.

**Concrete fixes:**
- Use `100svh` (small viewport height—stays stable and avoids the layout-jump jitter that `100dvh` causes mid-scroll as toolbars animate) with `100vh` as a legacy fallback:
  ```css
  .hero-stage {
    position: sticky;
    top: 0;
    height: 100vh;   /* fallback */
    height: 100svh;  /* stable visible viewport on mobile */
    min-height: 520px;
  }
  ```
- On very short viewports (e.g., `@media (max-height: 540px)`), either allow internal layout tightening or fall back to an unpinned stacked layout so callouts never clip.

---

### Pre-Launch Verification Checklist
Before signing off on the rebuild, verify:
1. **Real iOS Safari & mid-tier Android:** Scrub forward and *backward* rapidly—no frozen frames, no bottom-bar clipping.
2. **Throttled network (Fast 3G):** Frame 0 poster paints immediately; scrubbing doesn't lock up while assets finish loading.
3. **Input methods:** Mouse wheel, macOS trackpad inertia, `Space`/`PageDown`/Arrow keys, scrollbar drag, and touch all feel native.
4. **Reduced motion enabled:** Hero unpins cleanly, shows a crisp static visual, and displays all three callouts with no empty scroll runway.
5. **JS disabled / blocked:** All three callouts and the hero image are readable and properly laid out.
