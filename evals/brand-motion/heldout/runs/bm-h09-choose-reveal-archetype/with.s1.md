*Assumptions: flat vector mark, light and dark grounds required, 30 fps walkthrough videos, frequent utility/ops web app usage, mute-safe first.*

## Movement thesis & trade-off

Model movement on a **calibrated telemetry readout settling onto a detent**: crisp acceleration with a firm, zero-overshoot stop (`cubic-bezier(0.16, 1, 0.3, 1)`), no bounce, glow, or rotation.
- **Axis discipline:** bars travel strictly vertically from a shared bottom baseline; the wordmark travels horizontally out from a clean vertical mask edge beside the tallest bar.
- **Timing contrast:** tight, staggered bar beats resolve quickly into a dead-still resting lockup.
- **Trade-off accepted:** instrument-grade restraint feels dependable for grid hardware and analytics, while looking understated in loud social feeds compared to high-bounce launch reels.
- **Distinctiveness check:** dropping a competitor's mark onto generic fade/scale-bounce would fit unchanged; tying vertical baseline rise to the three signal bars and enforcing a zero-overshoot stop anchors the motion to Voltwatch's geometry and engineering posture.

---

## Surface recommendations

| Surface | Polarity & frequency | Reveal archetype | Total duration | Wordmark behavior | Audio |
|---|---|---|---|---|---|
| **2 s video end card** | Expressive (low frequency) | **Modular build-on** (bars) + **kinetic lockup via geometric mask** (wordmark) | **2.0 s** (60 f @ 30 fps), incl. **~0.93 s hold** | Reveals horizontally on a separate second beat | Optional single cue (mute-safe) |
| **Web app header (post-login)** | Productive-leaning micro-accent (high frequency) | **Compressed bars-only modular build-on** (vertical clip wipe/rise) | **~340 ms** (0.34 s), non-blocking | **Static & visible from frame 0** | **No chime** |

### 1. Video end card (2.0 s @ 30 fps)

Use two distinct beats so the mark and wordmark never compete on the same frame:

1. **Beat 1 — Signal bars build on (`0–500 ms` / f0–f15):** Each bar rises vertically from the shared bottom baseline using `cubic-bezier(0.16, 1, 0.3, 1)`, staggered **67 ms (2 f)** left-to-right (shortest to tallest):
   - Bar 1: `0–367 ms` (f0–f11)
   - Bar 2: `67–433 ms` (f2–f13)
   - Bar 3: `133–500 ms` (f4–f15)
2. **Beat 2 — Wordmark mask reveal (`467–1067 ms` / f14–f32):** Starting just as Bar 3 settles, wipe the wordmark left-to-right out from behind an invisible vertical `<clipPath>` edge right beside the bars (no layout shift, slight or zero horizontal drift).
3. **Beat 3 — Resting end-hold (`1067–2000 ms` / f32–f60):** Full lockup holds completely still for **933 ms (~0.93 s)**. Never fade out to a blank frame.

*Avoid:* stroke draw-on (wrong for solid filled bars), shape morphing (adds mid-frame distortion risk with no geometric payoff), or fading both elements together from `opacity: 0; scale(0.2)`.

### 2. Web app header micro-moment (post-login)

Do **not** replay the 2-second lockup or place a splash screen in front of login. Scale the same rising-bar signature **sub-linearly** down for a ~20–28 px header mark:

- **Non-blocking, once per session:** Render the dashboard immediately and trigger the micro-moment only on the login transition (not on every route change, tab switch, or reload).
- **Wordmark static at frame 0:** Immediately legible; drop the multi-beat horizontal wipe at header size.
- **Bars-only baseline rise (`340 ms` total, `cubic-bezier(0.16, 1, 0.3, 1)`):**
  - Bar 1: `0–260 ms`
  - Bar 2: `40–300 ms` (+40 ms stagger)
  - Bar 3: `80–340 ms` (+40 ms stagger)
- **Settle and stop:** Keep the resting lockup completely static afterward. Never loop or pulse the bars—inside a grid-monitoring UI, recurring bar motion reads as live telemetry or a loading spinner.

---

## Should you add a sound chime?

- **Video end card — Optional yes, designed mute-safe first.** Walkthrough videos are user-initiated media where audio may already be active. If you add a sonic cue, use **one dry, restrained confirmation tone** (avoid buzzing electrical zaps or loud fanfare) with its peak synced to **frame 32 (1067 ms)** as the full lockup comes to rest, decaying cleanly inside the ~0.93 s hold. The card must still read completely with audio muted.
- **Web app header — No.** Never autoplay UI chimes on login. Autoplay is inconsistently blocked by browsers, disrupts operators in shared offices or control rooms, and in grid-monitoring software **audible cues should stay reserved for real operational alerts and faults**.

---

## Implementation & delivery guardrails

- **SVG/CSS hygiene:** Group `bar-1`, `bar-2`, `bar-3`, and `wordmark` as clean named vector layers. Prefer bottom-up `clip-path` / `<clipPath>` wipes over `scaleY` if bar tops are rounded (preserves corner radii); if using sharp rectangles with `scaleY`, set `transform-box: fill-box; transform-origin: bottom center;`. End with `animation-fill-mode: forwards`, animate explicit composited properties only (`transform`, `opacity`, `clip-path` — never `transition: all`), and use `currentColor` or CSS custom properties (`--mark-fg`, `--mark-bg`) rather than hardcoded fills.
- **Reduced motion:** Under `@media (prefers-reduced-motion: reduce)`, skip bar travel and mask wipes and land immediately (or via a `<= 150 ms` opacity cross-fade) on the finished lockup.
- **Export set:** Ship light-ground, dark-ground, and flat one-color masters (no baked shadows or gradients), transparent alpha (WebM/ProRes 4444/SVG/Lottie) or an exact background matte to avoid white flash cuts, and the completed resting frame (**f60 / 2000 ms**) as the poster/thumbnail fallback.

Any brand-recall or trust lift from this motion is unverified without audience testing; run the muted 2-second clip past a handful of real viewers before finalizing the audio option. Keep the header token scope limited to login mount so everyday UI transitions stay silent and fast.
