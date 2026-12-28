Use one shared motion DNA for both surfaces — **bottom-anchored rising bars, left-to-right stagger, crisp ease-out with zero bounce (`cubic-bezier(0.22, 1, 0.36, 1)`)** — then tune the choreography to each surface’s job:

- **2-second video end card:** Staggered full bar rise (`0 → 1`) paired with a masked left-to-right wordmark wipe, then a clean static hold for over half the card.
- **Post-login web app header:** A quiet, bars-only micro-settle (`0.35 → 1`) in ~370 ms while the wordmark stays immediately visible and still.
- **Sound chime:** **No** in the web app. **Optional (and very restrained)** on the video end card — resolving the walkthrough’s music bed works even better than a standalone chime.

---

### Why this fits Voltwatch
Grid-monitoring hardware and analytics sell reliability, precision, and calm control. That rules out two common logo tropes:
- **No bouncy/elastic overshoot** — reads playful and consumer-grade, not industrial and calibrated.
- **No power-flicker, spark, or glitch effects** — in a grid-monitoring brand, a flicker visually mimics a fault or outage.

Think **signal lock-in**: smooth rise, clean settle, steady state.

---

### 1. Video End Card (2,000 ms)

**Approach:** Full staggered bar rise + masked wordmark wipe + static hold.

At full-screen focus with a single viewing per video, you have room for a real brand beat — just avoid spending the whole 2 seconds animating, or the lockup won't stay legible long enough to register.

**Timing (2,000 ms total):**
- **0–320 ms — Bar 1 (short):** `scaleY: 0 → 1` anchored at the bottom baseline (quick `0 → 1` opacity fade in the first ~60 ms to avoid thin subpixel flicker).
- **80–400 ms — Bar 2 (medium):** Same curve, +80 ms stagger.
- **160–480 ms — Bar 3 (tall):** Same curve, +80 ms stagger.
- **260–760 ms — Wordmark:** Overlapping reveal via a horizontal mask/clip wipe moving left-to-right away from the bars, paired with a small `8–12 px` rightward drift and opacity fade. Starting at 260 ms ties the bars and wordmark into one continuous wave instead of two separate beats.
- **600–920 ms — Tagline / URL (if included):** Quiet opacity fade only, no slide.
- **~760–2,000 ms (or 920–2,000 ms) — Hold:** Completely static lockup for ~1.1–1.2 seconds so viewers can read it and video thumbnails/end frames stay crisp.

**Build notes:**
- Deliver as a vector-native master (e.g., After Effects → ProRes 4444 with alpha + baked MP4, or Remotion/SVG if you generate videos programmatically) in both light-background and dark-background lockups.
- Keep the lockup well inside the title-safe area (~80% of frame) and skip looping glows or trailing shine sweeps.

---

### 2. Post-Login Web App Header (~370 ms)

**Approach:** Bars-only telemetry settle; wordmark rendered static from frame 0.

Users see this at 20–32 px in peripheral vision every time they log in to do real work. At small scale, a masked text wipe looks jittery and makes the UI feel slower to boot.

**Timing (370 ms total):**
- **Wordmark:** Static at `100%` opacity and fixed position immediately on paint.
- **0–260 ms — Bar 1:** `scaleY: 0.35 → 1`, `opacity: 0.45 → 1` (starting from 35% height prevents a "broken/missing logo" flash while the app loads and feels like a live signal coming online).
- **55–315 ms — Bar 2:** Same curve, +55 ms stagger.
- **110–370 ms — Bar 3:** Same curve, +55 ms stagger.

**Implementation guardrails:**
- **Format:** Inline SVG + CSS `@keyframes` — zero extra library weight, razor sharp on any display, no waiting for a Lottie/JS runtime.
- **GPU-only properties:** Animate `transform: scaleY()` (`transform-box: fill-box; transform-origin: bottom center;`) and `opacity`, not SVG `height`/`y` attributes, so there’s zero layout shift or pixel jitter.
- **Trigger strictly once per fresh login:** Gate it behind a one-shot post-auth navigation state or session flag — do **not** replay on route changes, tab switches, or page refreshes.
- **Reduced motion:** Disable under `@media (prefers-reduced-motion: reduce)` so the bars render immediately at `scaleY(1)`.
- **Don't animate it as a live status indicator:** In a monitoring dashboard, a pulsing or flickering logo can easily be misread as a loading state or an active alert.

---

### 3. Sound Chime Verdict

- **Web app header — Hard no.**
  In grid-monitoring software, **audio should be reserved for anomalies and alarms.** Playing a chime on every routine login causes alert fatigue, irritates operators in shared control rooms or open offices, and runs into inconsistent browser autoplay blocks.
- **Video end card — Optional, with strict restraint.**
  Product walkthroughs are often embedded muted (LinkedIn, docs, email), so the animation must feel complete in silence.
  - **Best option:** If the walkthrough already has background music, **skip a separate logo chime** and resolve the music track cleanly when the third bar locks in (~480 ms).
  - **If you want a distinct sonic cue:** Use one brief, warm, low-mid tonal cue — e.g., a soft, damped three-note rising interval (400–600 ms total, gentle decay, peaking right as the third bar lands at ~480 ms, mixed **12–18 dB below dialogue**). Avoid bright bells, high-pitched pings (they sound like fault alerts), or bouncy arcade power-up synths.

---

### Quick Handoff Summary

| Spec | Video End Card | Post-Login Web Header |
|---|---|---|
| **Goal** | Brand stamp / closing beat | Quiet arrival cue, zero friction |
| **Bars** | `scaleY: 0 → 1`, 320 ms, +80 ms stagger | `scaleY: 0.35 → 1`, 260 ms, +55 ms stagger |
| **Wordmark** | Masked left-to-right wipe + small drift (260–760 ms) | Static at 100% opacity from frame 0 |
| **Easing** | `cubic-bezier(0.22, 1, 0.36, 1)` (no overshoot) | `cubic-bezier(0.22, 1, 0.36, 1)` (no overshoot) |
| **Total duration** | 2,000 ms (~760 ms motion + ~1.2 s hold) | ~370 ms, plays once per login |
| **Format** | Vector-native AE / Remotion master | Inline SVG + CSS `@keyframes` + reduced-motion guard |
| **Sound** | Optional subtle cue or music resolve; must work muted | None |
