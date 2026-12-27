Here is the audit of the Alderwood Cycles scroll-scrubbed hero, ranked from most severe (launch-blocking) to least severe, with concrete fixes for each.

---

### 1. Unscrubbable 4K H.264 video (10s GOP, muxed audio) scrubbed directly in `scroll`
**Severity: Critical (core mechanic will stutter, freeze, or fail on mobile)**

**Why it fails:**
- **~10-second keyframe interval (GOP ~240 frames at 24fps):** H.264 uses inter-frame compression. Seeking to an arbitrary frame forces the decoder to jump back to the previous keyframe (I-frame) and sequentially decode up to ~240 4K frames just to render one frame. Scrubbing *backward* is even worse because the decoder cannot reuse the prior frame buffer and restarts from the previous keyframe on every tick.
- **4K payload + muxed stereo audio:** Shipping 4K wastes tens of megabytes for a hero that renders at 1080p or mobile widths, hurting LCP and mobile data. Keeping an unused audio track wastes bandwidth, keeps the audio decode pipeline warm during seeks, and can trigger autoplay/media restrictions.
- **Direct `video.currentTime` inside `window.addEventListener('scroll', ...)`:** Scroll events fire faster than the video decoder can finish a seek, constantly canceling in-flight seeks so the video freezes until scrolling stops. On iOS Safari, unprimed `<video>` elements also refuse to decode scrubbed frames reliably.

**Concrete fix:**
- **Best option (smoothest cross-browser & iOS scrubbing):** Replace `<video>` scrubbing with a **WebP/AVIF frame sequence rendered to `<canvas>`**. Render frame 0 as a normal `<img fetchpriority="high">` for instant LCP, decode frames with `createImageBitmap()`, and draw the frame matching scroll progress. Forward and backward scrubbing are instantaneous with zero keyframe penalty.
- **If you must keep `<video>`:**
  1. Re-encode as **all-intra (`-g 1`) or dense keyframes (`-g 2`) with no B-frames (`-bf 0`)**, downscaled to responsive sizes (e.g., 1920px desktop, 720p–1080p mobile), **audio stripped (`-an`)**, and `faststart` enabled:
     ```bash
     ffmpeg -i hero-4k.mp4 -an \
       -vf "scale=1920:-2" \
       -c:v libx264 -profile:v main -pix_fmt yuv420p \
       -g 1 -keyint_min 1 -bf 0 -crf 23 -preset slow \
       -movflags +faststart \
       hero-1080p-scrub.mp4
     ```
     *(Note: `-g 1` increases file size; keep the clip short—~4–6s—or switch to the `<canvas>` image sequence.)*
  2. Set `muted playsinline preload="auto"` and a lightweight `poster` image on `<video>`.
  3. **Decouple scroll from seeking:** Use a `{ passive: true }` scroll listener only to record target progress; update `video.currentTime` inside `requestAnimationFrame`, gated so you never stack seeks:
     ```js
     let targetTime = 0;
     let rafId = null;

     function syncVideo() {
       rafId = null;
       if (video.readyState >= 2 && !video.seeking) {
         if (Math.abs(targetTime - video.currentTime) > 1 / 48) {
           video.currentTime = targetTime;
         }
       } else {
         rafId = requestAnimationFrame(syncVideo);
       }
     }

     window.addEventListener('scroll', () => {
       targetTime = getScrollProgress() * video.duration;
       if (!rafId) rafId = requestAnimationFrame(syncVideo);
     }, { passive: true });
     ```

---

### 2. Custom `wheel` listener with `preventDefault()` and 900ms lerp scroll hijacking
**Severity: Critical (breaks native input, hurts performance, feels sluggish)**

**Why it fails:**
- **Non-passive `wheel` blocks the compositor thread:** Calling `preventDefault()` forces `{ passive: false }`, preventing browser-thread scrolling and making every wheel tick wait on the main thread—right while the page is also decoding video.
- **900ms glide lag breaks user control:** Trackpad momentum (macOS), stepped mouse wheels, keyboard scrolling (`Space`/`PageDown`), scrollbar dragging, and touch all behave inconsistently. Users overshoot targets and feel like the page is fighting them.
- **Breaks browser ergonomics:** Interferes with `Cmd/Ctrl+F` jump-to-match, middle-click autoscroll, and assistive technologies.

**Concrete fix:**
- **Delete the `wheel` listener and `preventDefault()` entirely.** Let the browser own native scrolling.
- If the design wants a subtle "cinematic settle" on the bike rotation, **lerp only the hero's animation progress**—never the document's scroll position—and keep the damping tight (e.g., settles within ~100–150ms, or use 1:1 scroll progress with CSS Scroll-Driven Animations `animation-timeline: view()` / `scroll()`).

---

### 3. No `prefers-reduced-motion` handling ("motion is user-driven by scroll")
**Severity: High (accessibility & vestibular safety violation — WCAG 2.3.3)**

**Why it fails:**
- **The agency's premise is wrong:** Vestibular disorders (dizziness, nausea, migraines) are triggered by large-area visual motion, zooming, and camera pans *even when initiated by scrolling*—and WCAG 2.3.3 (*Animation from Interactions*) explicitly covers scroll-triggered motion. Users cannot avoid triggering it just to read the page.
- Combined with the 900ms wheel drift, this creates a high risk of motion discomfort.

**Concrete fix:**
- Respect `@media (prefers-reduced-motion: reduce)` in CSS and `window.matchMedia('(prefers-reduced-motion: reduce)')` in JS (including listening for live OS setting changes):
  1. **Disable scroll-scrubbing and remove the tall pinned scroll runway** so users don't scroll through empty height.
  2. **Show a static high-res hero image** (or optional clickable/tabbed frame selector if multiple angles carry product info).
  3. **Display all three feature callouts immediately at `opacity: 1`** with no transform/slide transitions.

```css
@media (prefers-reduced-motion: reduce) {
  .hero-runway {
    height: auto;
  }
  .hero-stage {
    position: relative;
    height: auto;
  }
  .callout {
    opacity: 1 !important;
    transform: none !important;
    transition: none !important;
  }
}
```

---

### 4. Feature callouts default to `opacity: 0` in CSS, gated solely on JS `IntersectionObserver`
**Severity: High (invisible core copy on JS failure, slow loads, print, or sticky-container quirks)**

**Why it fails:**
- **Fragile default:** If JS fails to load, throws an error, is blocked, or a user prints the page / opens Reader Mode, all three product callouts remain permanently invisible.
- **`IntersectionObserver` + pinned `sticky` stage mismatch:** Callouts inside a pinned stage don't scroll through the viewport normally unless backed by separate sentinel triggers; misconfigured thresholds or short landscape viewports frequently cause callbacks never to fire.
- **Bad UX for fast scrollers and deep links:** Jumping past or into the hero leaves blank holes while waiting for observers.

**Concrete fix:**
- **Make callouts `opacity: 1` by default in CSS** (progressive enhancement).
- Only hide them prior to reveal if an inline script in `<head>` confirms JS is active *and* reduced motion is off:
  ```html
  <script>
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      document.documentElement.classList.add('js-motion');
    }
  </script>
  ```
  ```css
  .callout { opacity: 1; }
  .js-motion .callout { opacity: 0; transition: opacity 250ms ease; }
  .js-motion .callout.is-visible { opacity: 1; }
  @media print { .callout { opacity: 1 !important; } }
  ```
- **Tie callout visibility to the hero's scroll progress range** (e.g., `0.15–0.40`, `0.45–0.70`, `0.75–1.0`) rather than observing pinned elements directly, and include a fallback so callouts never stay stuck at `opacity: 0`.

---

### 5. Pinned stage uses `height: 100vh`
**Severity: Medium–High (mobile clipping and layout issues)**

**Why it fails:**
- On iOS Safari and Android Chrome, `100vh` resolves to the **large viewport height** (as if browser toolbars were hidden). On initial load with the URL bar visible, the bottom of the pinned hero—including CTAs or callouts—gets clipped behind browser chrome.
- Naively switching to `100dvh` fixes initial clipping but causes the pinned stage to **resize mid-scroll** whenever the mobile toolbar expands/collapses, creating visual jank and shifting scroll-progress math.
- On short landscape viewports (e.g., 1366×768 laptops or landscape phones), a rigid `100vh` stage with absolute overlays can collide or clip text.

**Concrete fix:**
- Use **`100svh`** (small viewport height) with a `100vh` fallback so the pinned stage always fits inside visible browser chrome and never resizes mid-scroll:
  ```css
  .hero-stage {
    position: sticky;
    top: 0;
    height: 100vh;      /* legacy fallback */
    height: 100svh;     /* stable fit inside mobile browser chrome */
    min-height: 540px;  /* prevents crushing callouts on short viewports */
    padding-bottom: env(safe-area-inset-bottom);
  }
  ```
- On very small or short viewports (e.g., `@media (max-height: 540px)`), unpin the stage and stack the hero + callouts normally.

---

### Quick pre-launch verification checklist
1. **Reverse-scrub test on a real iPhone (Safari):** Scrub down and back up rapidly; frames must track smoothly with no freezing.
2. **4× CPU throttle + Fast 3G in DevTools:** Verify frame 0 paints immediately (LCP) and scrolling never drops below 60fps.
3. **OS "Reduce Motion" enabled:** Confirm no pinning, no scroll-scrubbing, static hero visible, and all three callouts readable.
4. **JavaScript disabled:** Confirm the poster/frame 0 and all three callouts are visible and legible.
