*Assumptions: flat vector mark, light and dark UI/video grounds needed, sound-off readability required, web SVG/CSS for the header, and standard video export for the end card.*

### Movement thesis & trade-off

**Calibrated instrument detent:** Every bar rises strictly along the vertical axis from a shared bottom baseline and locks cleanly into place with zero bounce (`cubic-bezier(0.16, 1, 0.3, 1)`), followed by clean orthogonal masking on the wordmark. No glow, no flicker, no elastic overshoot, no spinning.
- **Trade-off accepted:** Dependable and calm in grid-monitoring hardware and analytics, but understated on loud social feeds.
- **Polarity split:** The video end card is an **expressive** brand moment (rare, staged mark-then-wordmark beat, 2.0 s). The web app header is a **productive** micro-accent (frequent utility surface, non-blocking, 300 ms mark-only settle, zero splash screen).

---

### Side-by-side decision

| Surface | Reveal approach | Total timing | Sound chime |
|---|---|---|---|
| **Walkthrough video end card** | **Modular build-on** (bars) + **geometric mask lockup** (wordmark on a separate beat) | **2.0 s** (1.0 s build, 1.0 s hold) | **Optional, single restrained cue** at `500 ms` — must read muted |
| **Web app header (post-login)** | **Single-beat masked baseline rise** on the bars only; **wordmark static at `0 ms`** | **300 ms**, once per login, non-blocking | **No** — silent |

---

### 1. Product walkthrough end card (2.0 s, expressive)

- **Why this archetype:** Solid vertical signal bars are a multi-part assembly, so a **modular build-on** matches their structure directly. Pair it with a **geometric horizontal mask wipe** on the wordmark—do not reveal mark and wordmark at the same instant, and do not trace filled bars as outlines.
- **Beat sheet (ms / frames at 30 fps):**
  - `0–300 ms` (f0–f9): **Bar 1** (shortest) rises from the shared bottom baseline to full height; ease-out settle, zero overshoot.
  - `67–400 ms` (f2–f12): **Bar 2** (middle) rises on a `67 ms` stagger; slightly longer duration keeps edge speed balanced.
  - `133–500 ms` (f4–f15): **Bar 3** (tallest) rises on a `67 ms` stagger and locks cleanly at `500 ms`.
  - `500–567 ms` (f15–f17): Brief breath so the completed bar mark registers as the anchor.
  - `567–1000 ms` (f17–f30): **Wordmark** wipes cleanly from left to right via a horizontal mask from the bar side (no scale pop, no fade-blur).
  - `1000–2000 ms` (f30–f60): **Readable hold** on the complete, sharp lockup—no fade-out or blank final frame.
- **Geometry & delivery prep:**
  - Group vector artwork into four separate layers: `bar-1`, `bar-2`, `bar-3`, and `wordmark`.
  - Animate vertical travel with `translateY` inside a clipped container (or a bottom-up `clip-path` / `<clipPath>` wipe) rather than stretching `scaleY`, so rounded caps and corner radii stay intact if present.
  - Ship **light-ground, dark-ground, and flat one-color masters** (no baked drop shadows or gradients), transparent alpha (ProRes 4444 / WebM) or an exact matte matching the preceding scene so cuts do not flash white, and a **static poster frame** captured from the complete `2000 ms` frame.

---

### 2. Web app header after login (300 ms, productive)

- **Why not shrink the 2-second reveal:** Operators logging into grid monitoring need immediate access to live alerts and telemetry. Multi-beat mark-then-wordmark choreography or any blocking splash slows entry on a frequent tool and feels busy at 20–28 px.
- **Scaling down the same identity:** Keep the **wordmark static and legible at `t = 0`** with zero layout shift. Run only a single tight, non-blocking baseline rise on the three bars (`cubic-bezier(0.16, 1, 0.3, 1)`):
  - `0–220 ms`: Bar 1
  - `40–260 ms`: Bar 2 (`40 ms` stagger)
  - `80–300 ms`: Bar 3 (`40 ms` stagger)
- **Trigger discipline:** Fire **once per login session** (gated on fresh auth redirect / session state). Keep the lockup static on internal route changes, re-renders, and tab switches—no idle loops.
- **Engineering guards:**
  - Separate SVG groups for the three bars and the wordmark; use `transform-box: fill-box; transform-origin: center bottom;` if transforming, and skip `stroke-dasharray` unless using monoline strokes (where `pathLength="1"` is required).
  - Animate only composited properties (`transform`, `opacity`, `clip-path`)—never `transition: all`.
  - End with `animation-fill-mode: forwards` so the mark stays visible.
  - Drive fills with `currentColor` or CSS custom properties (`--mark-fg`) for light/dark themes.
  - Under `@media (prefers-reduced-motion: reduce)`, disable vertical travel and show the complete lockup immediately (or with an opacity fade `<= 150 ms`).

---

### 3. Should you add a sound chime?

- **Web app header: No.** Never autoplay a brand chime inside the product UI. Control-room and shared-office operators rely on real fault/threshold audio alerts; an unprompted login chime competes with operational signals, gets irritating with daily logins, and breaks on muted tabs.
- **Video end card: Optional only.** Design the end card to read cleanly with sound off (muted playback is common in feeds and embedded docs). If the walkthrough already has audio, add a **single subtle, dry detent tick or muted low harmonic**—not a bright melodic arpeggio or electric zap—peaking on the exact frame Bar 3 locks (**`500 ms`, f15 @ 30 fps / f30 @ 60 fps**) and decaying naturally across the hold.

---

### Distinctiveness check

Swap a generic consumer SaaS mark onto these rules and the strict bottom-baseline rise, zero overshoot, and flat unlit detent start to feel slightly too severe—because they are anchored to a calibrated metering instrument rather than category bounce/glow clichés. Whether this increases brand recall or perceived trust is unknown until tested on muted clips with a small group of target viewers.

Before finalizing, check both assets on dark and light grounds with reduced motion turned on and audio muted. If any bar ends soft or off-baseline, tighten the final easing deceleration rather than adding overshoot.
