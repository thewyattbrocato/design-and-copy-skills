Here is the pre-launch audit of the Alderwood Cycles scroll-scrubbed hero, ranked from most severe to least severe, with concrete engineering fixes for each.

---

### 1. Critical — Unscrubbable 4K/10s-GOP Video + Muxed Audio + Direct `scroll` Seeking
**Why this is #1:** This breaks the core hero experience for almost every visitor.
- **10-second keyframe interval (GOP ≈ 240 frames at 24fps):** H.264 uses inter-frame compression. Seeking to an arbitrary timestamp forces the decoder to jump back to the last I-frame and decode up to 239 frames to render one frame. Reverse scrolling is even slower. At 4K, this causes multi-hundred-millisecond freezes, dropped frames, and high CPU/battery drain.
- **4K resolution + muxed stereo audio:** Bloats initial download size (hurting LCP/TTFB on mobile) and wastes bandwidth on an audio track that will never play. Muxed audio without proper attributes also triggers mobile autoplay/media pipeline restrictions on iOS Safari.
- **Setting `video.currentTime` directly in `scroll`:** `scroll` fires faster than the video decoder can complete a seek. Issuing a new seek while `video.seeking === true` floods the media pipeline—the video freezes mid-scroll and only snaps to a frame after the user stops scrolling.

**Concrete fixes:**
1. **Re-encode specifically for scrubbing** (all-intra frames, no B-frames, no audio, faststart, responsive dimensions—never 4K):
   ```bash
   # Desktop (~1920px wide); also generate a ~960px mobile variant
   ffmpeg -i hero-master.mov \
     -an \
     -vf "scale=1920:-2" \
     -c:v libx264 -profile:v main -pix_fmt yuv420p \
     -g 1 -keyint_min 1 -bf 0 \
     -crf 24 -preset slow \
     -movflags +faststart \
     hero-scrub-1920.mp4
   ```
   *Note:* For guaranteed zero-stutter scrubbing (especially reverse-scrubbing on iOS Safari), consider an **AVIF/WebP image sequence or WebCodecs frame buffer drawn to `<canvas>`** instead of `<video>` seeking, paired with a static `poster` image for instant LCP.
2. **Fix `<video>` markup:** Always include `muted playsinline preload="auto"` and a lightweight `poster` image. Do not load the video source at all if `prefers-reduced-motion: reduce` is active.
3. **Decouple scroll from seeking via `requestAnimationFrame`:**
   - Read scroll progress inside a `{ passive: true }` listener and store only a `targetTime` number.
   - Run a single `requestAnimationFrame` loop (only while the hero is in view and moving).
   - Gate seeks so you never pile up overlapping requests:
     ```js
     if (video.readyState >= 2 && !video.seeking && Math.abs(video.currentTime - targetTime) > 0.015) {
       video.currentTime = targetTime;
     }
     ```

---

### 2. Critical — Scroll Hijacking (`wheel` + `preventDefault()` + 900ms Lerp)
**Why this is #2:** It degrades the most fundamental browser interaction across the page for every desktop user.
- Calling `preventDefault()` on `wheel` requires a non-passive listener, kicking scrolling off the browser's compositor thread onto the main thread (causing jank whenever JS or video decoding is busy).
- A ~900ms glide feels sluggish, causes users to overshoot content, and destroys OS-native trackpad inertia, mouse wheel detents, and user accessibility scroll-speed settings.
- It desynchronizes or breaks alternative scroll inputs (keyboard `Space`/`PageDown`/arrows, scrollbar dragging, `Ctrl+F` find-in-page, anchor links).

**Concrete fixes:**
1. **Delete the custom `wheel` listener and `preventDefault()` completely.** Let native browser scrolling run on the compositor thread.
2. **Smooth the *playhead*, not the page:** If the agency wants visual momentum on the hero animation, apply frame-rate-independent damping *only* to the scrubbed video/canvas playhead while leaving native `window.scrollY` untouched:
   ```js
   // Short settle (~100–150ms), never 900ms
   const lambda = 12;
   currentProgress += (targetProgress - currentProgress) * (1 - Math.exp(-lambda * dt));
   ```

---

### 3. High — No `prefers-reduced-motion` Handling
**Why this is #3:** The agency's rationale ("it's user-driven by scroll") is factually incorrect and fails accessibility standards.
- **WCAG 2.3.3 (Animation from Interactions)** explicitly covers motion triggered by user interaction—including scroll-driven animation.
- Full-viewport, pinned scroll-scrubbed motion (where vertical scroll drives non-vertical camera/object movement) is a primary trigger for vestibular symptoms (dizziness, nausea, migraines).

**Concrete fixes:**
1. **Check `prefers-reduced-motion: reduce` in both CSS and JS** (including a `change` listener on `window.matchMedia('(prefers-reduced-motion: reduce)')`).
2. **Provide a static, unpinned fallback when reduced motion is enabled:**
   - Unpin the hero (`position: static; height: auto`), disable scroll-scrubbing, and skip fetching the scrub video so users don't pay the bandwidth cost.
   - Render a sharp static hero image (or keyframe poster) and display all three feature callouts immediately in normal document flow.
   - Keep any remaining transitions to short, non-positional opacity fades (or none).

---

### 4. High — Callouts Default to `opacity: 0` in Base CSS (Fragile `IntersectionObserver` Gate)
**Why this is #4:** Starting content invisible in base CSS breaks progressive enhancement and risks hiding core product copy.
- If JS fails to load, throws an error, is blocked, or takes time to hydrate on slow connections, all three feature callouts stay permanently invisible.
- Users printing the page, using Reader Mode, or scrolling quickly past the trigger can see blank space. Inside a pinned/sticky stage, `IntersectionObserver` thresholds can also misfire or fail to fire on short viewports (e.g., if `threshold` is too high for a tall block).

**Concrete fixes:**
1. **Make callouts visible (`opacity: 1`) by default in base CSS.**
2. **Gate the hidden pre-reveal state progressively:**
   - Either use CSS Scroll-Driven Animations wrapped in `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)`,
   - Or add a class (e.g., `js-reveal-enabled`) synchronously in `<head>` *only* when `IntersectionObserver` is supported and `prefers-reduced-motion` is not `reduce`, and scope `opacity: 0` strictly to `.js-reveal-enabled .callout:not(.is-visible)`.
3. **Harden the observer & fallbacks:** Use a low `threshold` (e.g., `0.05–0.1`), call `observer.unobserve(el)` once revealed, and add `@media print { .callout { opacity: 1 !important; transform: none !important; } }` plus a `<noscript>` override.

---

### 5. Medium-High — Pinned Stage Uses `height: 100vh`
**Why this is #5:** Breaks mobile framing and can clip CTAs or callouts.
- On iOS Safari and Android Chrome, `100vh` maps to the *large* viewport height (browser chrome hidden). On initial load with the URL/toolbar visible, the bottom of the pinned hero overflows below the fold.
- **Avoid `100dvh` here as well:** Because `dvh` resizes dynamically as the mobile address bar retracts during scroll, using it on a pinned scrub stage causes layout jumps and shifts your scroll-progress math mid-scrub.

**Concrete fixes:**
1. **Use `100svh` (small viewport height) with a `100vh` fallback:**
   ```css
   .hero-stage {
     position: sticky;
     top: 0;
     height: 100vh;
     height: 100svh;
   }
   ```
   This guarantees the entire stage fits inside the initial mobile viewport and stays a fixed height as browser toolbars animate.
2. **Audit sticky ancestors:** Ensure no parent container uses `overflow: hidden` (which breaks `position: sticky`); use `overflow-x: clip` instead.

---

### Pre-Launch Verification Checklist
Before signing off on the revised build, test on:
- **Real iOS Safari** (including Low Power Mode, where `<video>` autoplay/decoding behaves differently) to verify smooth forward/backward scrubbing and `100svh` framing.
- **OS "Reduce Motion" enabled** to confirm zero pinning, zero scroll-scrubbing, no video download, and all 3 callouts immediately visible.
- **JS disabled & slow 3G/4G throttling** to confirm the hero poster and all 3 callouts render cleanly with no blank `opacity: 0` voids.
- **Keyboard-only (`Space`, `PageDown`, arrows) and trackpad scrolling** to confirm native scroll physics and zero main-thread stutter.
