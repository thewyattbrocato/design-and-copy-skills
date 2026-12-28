### Ranked Audit Findings (Worst-First)

#### 1. Scroll-jacking (`wheel` `preventDefault()` + ~900ms lerp glide) — **Launch Blocker**
* **Why it fails:** Intercepting `wheel` and overriding native scroll physics breaks trackpad momentum, scrollbar thumb dragging, keyboard navigation (`Space`/`PageDown`), `Ctrl+F` find-in-page jumps, and assistive switches. A ~900ms glide lag makes the page feel unresponsive and induces motion sickness.
* **Concrete fix:**
  * Delete the `wheel` listener and custom lerp scroll loop completely; leave native OS scrolling untouched.
  * Control visual pacing with runway length instead of fake inertia: give each desktop beat roughly `70–120svh` of scroll distance, and map each beat's progress (`0–1`) into explicit **entry** (`0.00–0.20`), **dwell** (`0.20–0.80`), and **exit** (`0.80–1.00`) bands so the bike holds steady while visitors read each callout.
  * Add chapter jump links (`<a href="#beat-1">`) with `scroll-margin-top` matching any fixed header height + `1rem` clearance. If light alignment is desired, use native CSS `scroll-snap-type: y proximity` (never `mandatory` on tall text sections).

#### 2. Missing `prefers-reduced-motion` handling — **Accessibility & Vestibular Safety Blocker**
* **Why it fails:** Under **WCAG 2.3.3 (Animation from Interactions)**, motion triggered by scrolling is *not* exempt from reduced-motion preferences. Large scroll-scrubbed movement is a primary trigger for dizziness and nausea.
* **Concrete fix:**
  * Gate all scrubbing and scroll-linked animations inside `@media (prefers-reduced-motion: no-preference)` in CSS and `window.matchMedia('(prefers-reduced-motion: reduce)')` in JS (listening for live preference changes and tearing down listeners when enabled).
  * Under `prefers-reduced-motion: reduce`, disable video/canvas scrubbing, collapse the tall pinned runway (`min-block-size: auto`), and present a static or stepped keyframe version of the same story (stacked beats paired with keyframe stills, or clickable chapter/Previous-Next buttons) so every feature callout remains readable and navigable with zero scroll-driven travel.

#### 3. 4K long-GOP H.264 MP4 with audio scrubbed directly in a `scroll` handler — **Core Hero Performance Failure**
* **Why it fails:**
  * **Long-GOP stutter:** Default web H.264 with a ~10-second keyframe interval stores almost every frame as inter-frame P/B-frames. Seeking backward or randomly forces the decoder to jump back up to 10 seconds to the prior I-frame and decode up to ~240 frames just to paint one, causing freezes and CPU spikes.
  * **Payload & playback bloat:** 4K is oversized for a viewport stage, and the muxed stereo audio track wastes bandwidth, risks autoplay/load blocking, and can trigger mobile fullscreen takeover.
  * **Decoder flooding:** Writing `video.currentTime` directly inside `window.addEventListener('scroll', ...)` fires unthrottled seeks on every scroll tick and risks synchronous layout thrashing if geometry is queried inside the handler.
* **Concrete fix:**
  * **Preferred option (frame-exact product rotation):** Replace the MP4 with a compressed **WebP/JPEG `<canvas>` frame sequence** (30–90 frames sized to the rendered stage—e.g., 720p–1080p desktop, `<= 720px` or a 3–6 keyframe still storyboard on phones and `navigator.connection?.saveData`). Render frame 0 immediately as a standard `<img>` poster for instant FCP, cap canvas `devicePixelRatio` at `1.5–2` on phones, and budget decoded RGBA memory (`width × height × 4 × frames`) by loading in priority waves or evicting bitmaps with `createImageBitmap` + `.close()`.
  * **Alternative (if keeping `<video>` scrubbing):** Re-encode at **720p–1080p** (never 4K) as **all-intra or very short GOP with no B-frames**, and **strip audio (`-an`)**:
    ```bash
    ffmpeg -i hero-4k.mp4 -an -vf "scale=1280:-2" -c:v libx264 \
      -g 1 -keyint_min 1 -bf 0 -pix_fmt yuv420p -movflags +faststart hero-scrub.mp4
    ```
    *(If file size is too large at `-g 1`, test a very short GOP like `-g 4` while keeping `-bf 0`, and fall back to keyframe stills on mobile.)* Add `muted playsinline preload="auto"` and a `poster` attribute on `<video>`.
  * **Fix the JS driver:** Attach `{ passive: true }` to the scroll listener, cache section start/end offsets on load and via a debounced `ResizeObserver` (never call `getBoundingClientRect()` inside `scroll`), and drive updates inside `requestAnimationFrame` only when the target frame/timestamp actually changes—for `<video>`, guard seeks with `video.readyState >= 2 && !video.seeking`.

#### 4. Feature callouts locked at `opacity: 0` in base CSS behind `IntersectionObserver` — **Content Resilience Failure**
* **Why it fails:** If JS fails, is blocked, loads late, or an observer threshold is missed, all three feature callouts stay permanently invisible.
* **Concrete fix:**
  * Render all three callouts fully visible in base CSS (`opacity: 1; transform: none;`) in normal document order.
  * Replace the `IntersectionObserver` fade-in with a compositor-only CSS scroll-driven animation scoped inside `@supports` and `prefers-reduced-motion: no-preference`:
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

#### 5. Pinned stage sized with `height: 100vh` (and sticky/mobile layout risks) — **Mobile Layout & Scroll-Math Instability**
* **Why it fails:** On mobile Safari and Chrome, browser address bars collapse and expand during scroll, resizing `100vh` mid-beat, jumping the pinned visual, and causing scroll-progress calculations to drift.
* **Concrete fix:**
  * Lock the pinned stage to the stable small viewport height with a `100vh` fallback:
    ```css
    .hero-stage {
      position: sticky;
      top: 0; /* adjust for fixed header if present */
      height: 100vh;
      height: 100svh;
    }
    ```
  * Audit ancestors of `.hero-stage` to ensure none use `overflow: hidden` (replace with `overflow-x: clip`), set `align-items: start` if the stage lives in a CSS Grid row so it does not stretch to full track height, and on narrow phones either shrink the sticky band (`32–40svh`) with shorter beats (`55–75svh`) or unpin into stacked beats with keyframe stills.

---

**Assumptions:** Assuming evergreen browser targets with progressive enhancement and a mixed desktop/mobile audience. If the hero showcases a narrated or continuous clip longer than ~5–8 seconds rather than a frame-by-frame product rotation, replace scroll scrubbing with a standard play-button `<video>` with native controls, poster, and captions.
