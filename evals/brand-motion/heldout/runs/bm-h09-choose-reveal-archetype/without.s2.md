Treat the three rising signal bars as a **signal-lock / power-up meter**: anchored to a shared bottom baseline, sweeping left-to-right, and stopping dead with **zero bounce, overshoot, glow, or electric-arc gimmicks**. For grid-monitoring hardware, stability and precision convey trust; playful or theatrical motion undermines it.

Use **two distinct reveals**—do not shrink the video end card down for the app header.

---

### Side-by-Side Recommendation

| Dimension | 2s Video End Card | Post-Login Web App Header |
| :--- | :--- | :--- |
| **Approach** | **Choreographed “Signal Lock” build + static hold** | **Bars-only “Status Check” sweep** |
| **Total duration** | **2.00 s** (0.80 s motion + **1.20 s static hold**) | **~0.33 s** (played once, then static) |
| **Bars motion** | Staggered baseline rise, `0% → 100%` | Fast staggered rise/sweep from ~25% height / 0.35 opacity → 100% |
| **Wordmark motion** | Unmasks horizontally flush off Bar 3 | **None** — static at 100% from frame 0 |
| **Easing** | Taut ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`), dead stop | Crisp ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`), dead stop |
| **Trigger / repeat** | End of walkthrough timeline (once per video) | **Once per login session** (not on route changes or mid-session reloads) |
| **Format** | Rendered video master (60fps preferred; alpha if overlaid) | **Inline SVG + pure CSS `@keyframes`** (no Lottie/JS runtime) |
| **Sound** | Optional restrained sonic lock (see below) | **Hard no** |

---

### 1. Video End Card (2.0 s) — Choreographed “Signal Lock”

A walkthrough viewer is leaning back with full attention, so the logo can introduce itself in two overlapping beats and then **hold completely still** long enough to register before the cut or player end-screen overlay takes over.

* **0.00–0.08 s** — Clean cut/settle onto the brand canvas (never burn 300–400 ms on an empty frame).
* **0.08–0.44 s** — Bar 1 (shortest) rises from baseline (`0% → 100%`, 360 ms).
* **0.17–0.53 s** — Bar 2 (medium) rises (+90 ms stagger, 360 ms).
* **0.26–0.64 s** — Bar 3 (tallest) rises (+90 ms stagger, 380 ms so perceived speed stays matched).
* **0.38–0.80 s** — Wordmark translates `~10–12 px` right (`opacity: 0 → 1`) out of a hard vertical mask aligned flush to Bar 3's right edge. Starting mid-rise links the wordmark directly to the bars instead of feeling stop-start.
* **0.80–2.00 s** — **1.20 s dead-still hold** at full contrast (60% of the card). Fade in any URL or tagline during the `0.50–0.80 s` window so everything locks together; avoid adding a late spark or pulsing glow after the lock.

---

### 2. Web App Header (Post-Login) — Bars-Only “Status Check”

Operators open monitoring apps to read live status fast. A 2-second animation (or even 800 ms) inside persistent chrome turns annoying by login #3 and competes with dashboard data painting in.

* **Keep the wordmark completely static at frame 0.** Zero movement, zero fade, zero layout shift (`CLS = 0`).
* **Animate only the bars, ~330 ms total:** stagger **55 ms** apart, **200–220 ms** per bar (`Bar 1: 0–200 ms`, `Bar 2: 55–265 ms`, `Bar 3: 110–330 ms`). Start bars from **~25% height / 0.35 opacity** (with a static fallback when idle) so the logo never looks blank or broken if the login redirect resolves quickly.
* **Never loop it.** In a grid-monitoring dashboard, moving signal bars read as *live connectivity, loading, or telemetry*. Reserve ongoing motion strictly for real status indicators.
* **Guardrails:**
  * Gate with a one-shot post-login flag in session state so it **does not replay** on client-side navigation, refreshes, or back/forward.
  * Under `prefers-reduced-motion: reduce`, skip the keyframes entirely and render the static mark.
  * Never block focus, hydration, or dashboard rendering on completion.

---

### Implementation Note (Bar Corner Caps)

* **If the bar tops are sharp/square:** use `transform: scaleY(...)` with `transform-origin: bottom` and **`transform-box: fill-box`** (in inline SVG, omitting `fill-box` pivots against the outer SVG viewBox instead of each bar's own bottom edge).
* **If the bar tops are rounded:** animate **`transform: translateY(...)` inside a clipped `<clipPath>`** box matching the final bars. `scaleY()` noticeably squashes corner radii during the rise, especially on a 20–24 px header mark and on 4K video renders.

---

### Should You Add a Sound Chime?

* **Web app header: No.** Grid-monitoring tools run in control rooms, shared offices, and on calls. Unprompted UI audio is intrusive, triggers **alarm fatigue** in an app where sound should mean a real fault or alert, and is blocked/flaky after SSO/auth redirects due to browser autoplay policies. Reserve web-app sound strictly for opt-in operational alerts.
* **Video end card: Skip a melodic chime; only add a dry sonic lock if videos already have narration/music.**
  * If walkthroughs are mostly silent screen captures (docs, LinkedIn autoplay, help centers), **leave it silent**—the visual reveal should stand on its own muted.
  * If walkthroughs already have a voiceover/music bed **and** you will reuse the sound consistently across videos, add a subtle, non-melodic **precision-instrument lock** instead of a bright “ta-da” jingle or synthetic zap: three very soft, damped tactile ticks or a restrained ascending muted fifth/triad landing tightly with the bars (`0.44 / 0.53 / 0.64 s`), fading dry within ~250–300 ms (done well before the 2.00 s cut), mixed around **-18 to -24 dB** beneath VO. Think *relay clicking into nominal state*, not consumer app chime.

---

**Next logical step if you'd like to build these:** confirm whether the bar tops are rounded or sharp and share your primary header height and hex colors, and I can hand over the exact CSS/SVG snippet for the header plus frame-accurate keyframes for the 2s video card (After Effects or Remotion).
