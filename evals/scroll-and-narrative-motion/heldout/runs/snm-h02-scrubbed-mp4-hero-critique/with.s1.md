### 1. Missing `prefers-reduced-motion` handling (Critical — WCAG 2.3.3 failure & vestibular risk)
**Why it fails:** Under **WCAG 2.3.3 (Animation from Interactions)**, motion triggered by scrolling is *not* exempt from `prefers-reduced-motion: reduce`. Large scroll-scrubbed movement is a primary trigger for dizziness and nausea.

**Concrete fixes:**
- Gate all scroll-scrubbing and reveal animations behind `@media (prefers-reduced-motion: no-preference)` in CSS and `window.matchMedia('(prefers-reduced-motion: reduce)')` in JS (listening for live changes).
- When `reduce` is active:
  - Disable scrubbing and remove scroll listeners/rAF loops.
  - Collapse the tall pinned runway (`min-block-size: auto`) into a static stacked sequence pairing each of the three feature callouts with a crisp keyframe still (or a stepped view with explicit Previous/Next or chapter buttons) so every beat remains readable and navigable without movement.

---

### 2. Scroll-jacking via `wheel` + `preventDefault()` + ~900ms lerp (Critical — broken native navigation)
**Why it fails:** Intercepting `wheel` and substituting a 900ms synthetic glide fights OS trackpad momentum, makes scrolling feel laggy and untrustworthy, and breaks or desyncs scrollbar dragging, keyboard scrolling (`Space`/`PageDown`), `Ctrl+F` find-in-page jumps, and assistive input devices.

**Concrete fixes:**
- **Delete the custom `wheel` listener and lerp loop completely.** Let native OS scrolling drive the page.
- Never intercept `wheel` or `touchmove` with `preventDefault()`.
- To keep readers oriented across the three beats without hijacking scroll, size desktop runways to roughly `70–120svh` per beat with explicit dwell plateaus, add chapter anchor links, and set `scroll-margin-top` on beat targets so anchor jumps clear any fixed header.

---

### 3. Long-GOP 4K H.264 MP4 with audio scrubbed directly in a `scroll` handler (Critical — severe stutter, CPU/RAM spikes, mobile failures)
**Why it fails:** Four compounding defects break playback:
- **~10s keyframe interval (long-GOP):** Standard H.264 stores differences (P/B-frames) between keyframes (I-frames). Scrubbing backward or to arbitrary positions forces the decoder to jump back up to 10 seconds to the prior I-frame and decode up to ~240 frames just to paint one, causing freezes and heavy CPU spikes.
- **4K resolution:** Massively oversized for a viewport hero, bloating download payload, decode time, and memory.
- **Muxed stereo audio track:** Wastes bandwidth and can cause mobile browsers to block loading or trigger fullscreen takeover when `muted` / `playsinline` are missing.
- **Direct `video.currentTime` writes inside `scroll`:** Fires unthrottled on every scroll tick, queueing overlapping seeks before `readyState >= 2` and choking the main thread.

**Concrete fixes:**
- **Preferred path (crispest bidirectional scrubbing):** Replace the MP4 with a **compressed WebP/JPEG `<canvas>` frame sequence**:
  - Draw frame 0 immediately as a standard `<img>` poster so FCP never waits.
  - Cap at ~30–90 frames sized to the rendered container (not 4K), and budget decoded RGBA memory (`width × height × 4 × frames`).
  - On mobile or `navigator.connection?.saveData`, cap width (`<= 720px`) and `devicePixelRatio` (`<= 1.5–2`), or step down to 3–6 static keyframe stills. Load in priority waves (poster + coarse stride first) or evict bitmaps with `createImageBitmap` + `.close()`.
- **If keeping `<video>` scrubbing:**
  - Re-encode as **all-intra or very short GOP with no B-frames** (e.g., FFmpeg `-g 1 -bf 0` or keyframes every 1–2 frames), **strip audio** (`-an`), and downscale to **720p–1080p** for desktop (smaller or keyframe stills on mobile).
  - Add `muted playsinline preload="auto"` and a `poster` attribute on `<video>`.
- **Fix the scroll driver:**
  - Attach scroll listeners as `{ passive: true }` and cache section offsets via `ResizeObserver` (never call `getBoundingClientRect()` inside `scroll`).
  - Apply frame/timestamp updates inside `requestAnimationFrame` only when the target value actually changed, and guard `<video>` seeks with `video.readyState >= 2 && !video.seeking`.

---

### 4. Feature callouts trapped at `opacity: 0` in base CSS behind `IntersectionObserver` (High — content loss risk)
**Why it fails:** Hiding core product copy at `opacity: 0` in base CSS means a failed/slow script, blocked JS, fast scroll, or print/reader mode leaves the three feature callouts permanently invisible.

**Concrete fixes:**
- Keep all three callouts fully visible in base CSS (`opacity: 1; transform: none;`) so the story works with zero JS.
- Replace the JS `IntersectionObserver` fade-in with progressive-enhancement CSS scroll-driven animations on `transform` and `opacity` only, scoped inside `@supports` and `prefers-reduced-motion: no-preference`:

```css
.feature-callout {
  opacity: 1;
  transform: none;
}

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .feature-callout {
      animation: callout-rise linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
  }
}

@keyframes callout-rise {
  from { opacity: 0.25; transform: translateY(1.25rem); }
  to { opacity: 1; transform: translateY(0); }
}
```

---

### 5. Pinned stage sized with `height: 100vh` (Medium-High — mobile viewport jump & scroll drift)
**Why it fails:** On mobile Safari and Chrome, `100vh` shifts as browser toolbars expand and collapse during scroll, causing the pinned stage to jump vertically and scroll-progress calculations to drift mid-beat.

**Concrete fixes:**
- Lock the pinned stage to the stable small viewport height with a fallback:
  ```css
  .hero-stage {
    position: sticky;
    top: 0;
    height: 100vh;
    height: 100svh;
  }
  ```
- Audit all ancestors of `.hero-stage` to ensure none use `overflow: hidden` (which breaks `position: sticky`); replace with `overflow-x: clip` where horizontal containment is needed.
- On narrow mobile viewports, either reduce the sticky stage to a compact top band (`32–40svh`) with shorter beats (`55–75svh`) or unpin cleanly into stacked beats paired with keyframe stills.

*Assumptions: Evergreen browser targets with progressive enhancement, and a mixed desktop/mobile launch audience.*
