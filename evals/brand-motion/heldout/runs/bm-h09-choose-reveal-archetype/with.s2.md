**Assumptions:** Flat vector mark (three filled vertical bars + wordmark), light/dark/one-color grounds needed, sound-off readable by default, rendered video for the end card and inline SVG/CSS for the web app.

### Movement thesis & distinctiveness

- **Physical rule:** Calibrated instrument detent—vertical rise from a shared bottom baseline, fast deceleration (`cubic-bezier(0.16, 1, 0.3, 1)`), and a dead-stop lock with **zero elastic overshoot, no glow, and no rotation**.
- **Axis discipline:** Bars move only vertically (anchored at the bottom baseline); on video, the wordmark wipes only horizontally from the right edge of the tallest bar.
- **Trade-off accepted:** Skipping bounce and flare makes Voltwatch understated in noisy social feeds, in exchange for calm reliability suited to grid-monitoring engineers and infrastructure operators.
- **Swap check:** Putting a generic SaaS logo onto these rules would look slightly stiff; tying motion strictly to discrete rising channels locking onto a shared baseline anchors the feel in Voltwatch's mark and hardware. (Any claim of improved brand recall is unknown without testing muted clips with real viewers.)

---

### 1. Video end card (2.0 s) — Modular build-on + sequential lockup

This is a low-frequency, expressive brand moment. Build the three bars first from a shared bottom baseline, pause briefly so the eye settles on the mark, then mask the wordmark in horizontally from the tallest bar. Never start mark and wordmark on the same beat, and never fade to blank.

| Segment | Timing (30 fps) | Action |
|---|---|---|
| Bar 1 (shortest) | `0–267 ms` (f0–f8) | Rise vertically from bottom baseline |
| Bar 2 (mid) | `67–333 ms` (f2–f10) | `+67 ms` stagger; rise from shared baseline |
| Bar 3 (tallest) | `133–433 ms` (f4–f13) | `+67 ms` stagger; locks full height (`300 ms`) |
| Beat pause | `433–533 ms` (f13–f16) | `100 ms` hold so the symbol registers alone |
| Wordmark | `533–1033 ms` (f16–f31) | Left-to-right horizontal mask wipe from bar edge, zero layout shift |
| End-hold | `1033–2000 ms` (f31–f60) | Static, crisp, complete lockup (`967 ms` readable hold) |

- **Curve:** `cubic-bezier(0.16, 1, 0.3, 1)` on every bar and the wordmark mask (zero overshoot).
- **Geometry:** Animate vertical clip masks (`clip-path: inset(100% 0 0 0)` → `inset(0)`) if bar caps are rounded so corner radii never squash; `scaleY` with `transform-origin: bottom center` is fine only for square-capped bars.
- **Delivery:** Ship light-ground, dark-ground, and flat one-color masters; export transparent (ProRes 4444 / WebM) or match the exact closing-frame matte to prevent flashes; save frame 60 as the resting poster/thumbnail frame.

---

### 2. Web app header after login — Single-beat geometric mask (bars only)

Header marks sit around 20–32 px and appear across repeat logins and daily shifts. Do **not** replay the 2-second multi-beat ident here and do **not** add a blocking splash screen; keep dashboard loading, focus, and routine navigation instant and silent.

- **Approach:** Keep the **wordmark static and immediately legible at frame 0** (`opacity: 1`). Reveal only the 3-bar mark group once with a bottom-to-top geometric mask (`clip-path: inset(100% 0 0 0)` → `inset(0)`) over **`300 ms`** using the same `cubic-bezier(0.16, 1, 0.3, 1)` curve.
  - At `16–24 px`: wipe all three bars as one unified unit (stagger turns into noise at tiny sizes).
  - At `>= 28 px`: an optional `30 ms` per-bar offset is acceptable if total runtime stays `<= 360 ms`.
- **Trigger rule:** Run once on the fresh post-login transition only; do not replay on route changes, tab switches, or in-session refreshes.
- **SVG/CSS hygiene:**
  - Group `#bars` (with individual bar paths) and `#wordmark` cleanly; use `currentColor` or CSS custom properties (`--mark-fg`, `--mark-bg`) so light/dark/one-color modes share one asset.
  - Animate only explicit properties (`clip-path`, `opacity`, `transform`)—never `transition: all`.
  - End with `animation-fill-mode: forwards` so the resting state never disappears.
  - Add `@media (prefers-reduced-motion: reduce)` to skip the mask wipe and show the finished lockup immediately (or a `<= 150 ms` opacity cross-fade).
  - *(If a monoline stroked variant is ever introduced, set `pathLength="1"` and animate `stroke-dashoffset: 1 → 0` instead of pixel guesses.)*

---

### Should you add a sound chime?

- **Web app header: No.** Never autoplay sound on login or UI micro-moments—operators work in shared spaces, repeated logins turn chimes into friction, and browsers block unmuted autoplay.
- **2-second video end card: Optional, never required.** Build the reveal to read fully muted first (docs embeds, feeds, and offices default to sound off). If you include audio on the video master, use **one** short, dry confirmation cue (subtle low-mid click/detent, no sci-fi swell or lingering tail) peaked on **frame 13 (`433 ms`)**—the exact frame Bar 3 locks at full height. Skip or duck it if voiceover or a music bed already resolves under the end card.

---

Watch one muted pass of the 2 s clip with a few target operators to confirm the hold feels long enough, and verify the post-login mark stays invisible to clicks (`pointer-events` unaffected) while keeping header nav immediately interactive.
