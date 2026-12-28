Here are the prototype issues ranked **worst-first**, with concrete fixes for each.

---

### 1. Scrubbing a 4K long-GOP H.264 MP4 (with muxed audio) directly inside a `scroll` listener
**Why it fails:**
- **Severe scrub stutter and freezes:** Default web H.264 encoding with a ~10-second keyframe interval relies on inter-frame compression (P/B-frames). Every reverse or arbitrary seek via `video.currentTime` forces the decoder to jump back to the last I-frame and decode up to ~240 4K frames before painting one.
- **Excessive payload and memory:** 4K is oversized for a viewport-sized stage and saturates bandwidth and mobile hardware decoders.
- **Muxed audio track:** Leaving stereo audio in the container wastes bytes, triggers browser autoplay/media-policy restrictions, and—without `muted playsinline`—risks mobile fullscreen takeover.
- **Main-thread seek flooding:** Setting `video.currentTime` on every raw `scroll` event queues overlapping seeks faster than the decoder can resolve them (and any `getBoundingClientRect()` read inside that listener causes layout thrashing).

**Concrete fixes:**
- **Preferred approach — `<canvas>` WebP/JPEG frame sequence:** For frame-exact bidirectional product rotation across Safari and mobile, export 30–90 compressed WebP/JPEG frames sized to the rendered container (not 4K). Render frame 0 immediately as a standard `<img>` poster for instant first paint, cap mobile width (`<= 720px`) and canvas `devicePixelRatio` (`<= 1.5–2`) to stay within decoded RGBA RAM limits (`width × height × 4 × frames`), and step down to 4–6 static keyframe stills on small phones or `navigator.connection?.saveData`.
- **If keeping `<video>`:**
  - Re-encode as **all-intra** (every frame a keyframe, no B-frames), strip audio, and downscale to 720p–1080p for desktop (with a smaller asset or stills for mobile):
    ```bash
    ffmpeg -i hero-4k.mp4 -vf "scale=1920:-2" -c:v libx264 -g 1 -bf 0 -an -movflags +faststart hero-scrub.mp4
    ```
  - Add `muted playsinline preload="auto"` and a `poster` image to the `<video>` element.
- **Fix the scroll driver:** Attach the scroll listener with `{ passive: true }`, cache section geometry via a debounced `ResizeObserver` instead of reading layout on scroll, and only update `video.currentTime` inside `requestAnimationFrame` when the target timestamp actually changed, `video.readyState >= 2`, and `!video.seeking`.

---

### 2. Scroll-jacking (`wheel` + `preventDefault()` with ~900ms lerp glide)
**Why it fails:**
- Hijacking `wheel` with `preventDefault()` and a ~900ms lag fights native OS trackpad inertia, mouse wheels, scrollbar thumb dragging, keyboard scrolling (`Space`/`PageDown`), assistive switches, and `Ctrl+F` find-in-page jumps. Readers feel disconnected from the page and routinely overshoot the hero beats.

**Concrete fixes:**
- **Remove the custom `wheel` listener and virtual scroll loop entirely.** Keep 100% native OS scrolling.
- Control pacing through the **sticky runway height** (start around 70–120 `svh` per beat with clear entry, dwell, and exit ranges) rather than slowing the user's scroll input. If you want subtle smoothing on the bike frame itself, lightly interpolate only the *rendered frame index* inside `requestAnimationFrame` while the page scroll stays strictly native.

---

### 3. Missing `prefers-reduced-motion` support (invalid "user-driven" exemption)
**Why it fails:**
- Under **WCAG 2.3.3 (Animation from Interactions)**, motion triggered by scrolling is **not** exempt. Large scroll-scrubbed camera travel, rotations, and zooms are primary triggers for vestibular discomfort and motion sickness.

**Concrete fixes:**
- Gate all scrubbed playback and scroll-linked CSS animations inside `@media (prefers-reduced-motion: no-preference)` and a matching JS `window.matchMedia('(prefers-reduced-motion: reduce)')` check (tearing down scroll listeners if the setting toggles on).
- Under `@media (prefers-reduced-motion: reduce)`, disable scrubbing and collapse the tall pinned runway (`min-block-size: auto`) into either stacked static beats or a stepped keyframe gallery with explicit Previous/Next or chapter buttons so readers get the full story with zero motion.

---

### 4. Feature callout blocks trapped at `opacity: 0` in base CSS waiting for `IntersectionObserver`
**Why it fails:**
- Hiding core copy in base CSS leaves blank space if JavaScript fails, loads slowly, or is blocked, and breaks anchor links, `Ctrl+F`, and edge-case observer thresholds on short viewports.

**Concrete fixes:**
- Keep all three callout blocks **visible by default in base CSS** (`opacity: 1; transform: none;`).
- Replace the JS `IntersectionObserver` fade-in with compositor-only CSS scroll-driven animations scoped inside `@supports` and reduced-motion guards, finishing the reveal before mid-screen:
  ```css
  .feature-callout {
    opacity: 1;
    transform: none;
  }

  @supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
      .feature-callout {
        animation: callout-reveal linear both;
        animation-timeline: view();
        animation-range: entry 0% cover 30%;
      }
    }
  }

  @keyframes callout-reveal {
    from { opacity: 0.25; transform: translateY(1.25rem); }
    to { opacity: 1; transform: translateY(0); }
  }
  ```

---

### 5. Pinned stage sized with `height: 100vh`
**Why it fails:**
- On mobile Safari and Chrome, `100vh` clips bottom content when browser toolbars are visible and causes height jumps and scroll-progress drift when toolbars retract mid-scroll.

**Concrete fixes:**
- Lock the pinned stage to the stable small viewport height with a `100vh` fallback:
  ```css
  .hero-stage {
    position: sticky;
    top: 0;
    height: 100vh;
    height: 100svh;
  }
  ```
- Verify that no ancestor of `.hero-stage` uses `overflow: hidden` or `overflow-x: hidden` (which breaks `position: sticky`); use `overflow-x: clip` instead. On narrow mobile viewports, shorten the scroll runway or unpin into stacked beats so readers aren't trapped in an endless scroll.

---

*Assumption: Target audience includes both desktop and mobile browsers on evergreen engines with progressive enhancement.*
