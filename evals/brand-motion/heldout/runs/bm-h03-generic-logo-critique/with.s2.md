*Assumptions: flat vector bean mark and wordmark, light/dark/one-color grounds, sound-off readability, and high-frequency ordering UI kept separate from rare brand video moments.*

## What works (keep this)
- **Splitting video from app:** Treating the video ident and the mobile launch as separate deliverables is the right structure—the timing, blocking behavior, and style just need to change.
- **Core lockup elements:** Keeping the coffee-bean mark paired with the wordmark as the single anchor is worth preserving.
- **Modern intent:** Aiming for crisp, contemporary polish is valid once translated into concrete physical rules instead of adjectives.

---

## Critique (worst-first)

### 1. Critical — 4-second unskippable splash on the mobile ordering app
Coffee ordering is a frequent, time-sensitive utility task: customers open the app in line, walking in, or reordering on autopilot. A forced 4-second gate before every order stalls input, delays access to menu/reorder/pickup screens, risks abandoned orders, and can stutter on older phones rendering heavy glow trails. **Do not keep a slower splash on app entry or login.**

### 2. High — Unverified "35% brand recall" claim and adjective-only brief
There is no evidence or audience test behind "boosts brand recall by 35%." Treat brand recall as **unknown** until tested with real viewers—do not approve scope or fees on an invented metric. Likewise, "feels modern" defines no observable physics (acceleration, settle, travel axis) or trade-off, so the contractor filled the vacuum with defaults.

### 3. High — Generic visual clichés fail the swap test and clash with Roastwell
Heavy elastic bounce, neon cyan glow trails, and a 720-degree spin are stock template effects, not brand character. **Swap test:** put a rival roaster—or a gaming, crypto, or soda logo—inside those exact rules and nothing feels out of place. They also conflict with specialty coffee's tactile, deliberate positioning, break on light/cream grounds (neon glow turns muddy), and vanish completely in one-color applications.

### 4. Medium–High — 5.5-second pre-roll risks viewer drop-off
Even rare full title openers usually sit around **3.0–5.0 s**; routine video intros, outros, and social bumpers work best around **1.5–3.5 s total** (including a **~0.5–1.0 s** readable end-hold). A 5.5-second pre-roll before content starts invites skips and scroll-offs—especially on social feeds where viewers judge the opening ~0.3 s immediately.

### 5. Medium — Simultaneous timing and 720° spin hurt legibility
Spinning the bean twice around destroys silhouette recognition and feels frantic (and if built in SVG without centered transform origins, risks orbiting off-axis). Fading up the wordmark at the exact same instant forces the eye to split between two competing focal points instead of reading one clear lockup.

### 6. Medium — Missing accessibility, sound, and deliverable specs
The proposal omits reduced-motion fallbacks, light/dark/one-color masters, alpha/surface mattes, a guaranteed resting poster frame, and sound-off readability. Without those, the asset can break on dark/light backgrounds, autoplay unwanted noise, or end on a blank frame.

---

## What to change (revised brief for the contractor)

### 1. Define a grounded movement thesis (with a trade-off)
- **Physical rule:** Base motion on deliberate, weighted poise—think roasted beans settling cleanly into a cooling tray or a steady pour—with crisp deceleration into a firm stop (**zero elastic overshoot**), short in-place/single-axis travel, and a brief rhythmic pause before the lockup resolves.
- **Accepted trade-off:** You trade loud, rubbery scroll-stopping bounce in noisy social feeds for composure, legibility, and credibility across menus, packaging, and video.
- **Invariants (swap-test anchors):** Keep three rules constant across channels: (1) calm decelerated settle, (2) short masked or seam-aligned axis derived from the bean geometry, and (3) bean-first, wordmark-second staging.

### 2. Separate product UI from brand video
- **Mobile ordering app (productive):** **Drop the 4-second unskippable splash entirely** and launch straight into the ordering/reorder screen. Keep UI transitions fast (~100–250 ms), short-travel, near-zero overshoot, and silent. At 16–32 px (header/nav mark), keep the logo static or use at most a single subtle ~150–300 ms state shift; only allow a rare first-run welcome mark if it is **non-blocking and <= 1.0 s**, never delaying returning customers or login.
- **Video & social (expressive):** Redirect the multi-second animation strictly to marketing pages, launch videos, and social clips. Cut the 5.5 s pre-roll down to **~1.5–3.5 s** total starting budget:
  - **Openers:** Immediate movement hook on frame 0–0.3 s that cuts straight into product/roasting footage.
  - **End cards / outros:** Full staged reveal with a **~0.5–1.0 s** readable hold on the finished lockup.

### 3. Pick one reveal archetype and stage two beats
Replace stacked effects (bounce + neon glow + 720° spin + simultaneous fade) with **one** clean archetype matched to the mark:
- **Solid flat bean mark:** **Geometric mask / clip reveal** (clean slide/wipe from an invisible mask along the bean's center seam or axis, zero distortion).
- **Monoline/contour bean mark:** **Stroke draw-on** (drawn cleanly with normalized `pathLength="1"` and `stroke-dashoffset` so strokes scale accurately).

Pair either with a **sequential lockup** (starting timings—adjust to the mark):
- **Beat 1 (~0.0–0.7 s):** Bean mark settles cleanly in place on its own (no neon trail, no 720° spin, no rubbery bounce).
- **Beat 2 (~0.45–1.2 s offset):** Wordmark wipes or settles cleanly into place once the bean has anchored the eye.
- **End-hold (~0.5–1.0 s):** Complete lockup holds crisp and legible—~1.8–2.5 s total for a social bumper or end card.

### 4. Require clean production specs in the revised SOW
- **Vector prep:** Separate named bean and wordmark layers; locked proportions; `transform-box: fill-box; transform-origin: center` on any rotation; explicit composited properties only (no `transition: all`); end state locked with `animation-fill-mode: forwards` (never blank).
- **Surface polarity & alpha:** Light-ground, dark-ground, and flat one-color masters using theme-aware color (`currentColor` or CSS variables) with zero baked-in glow/drop shadows, plus transparent alpha (WebM/ProRes 4444/Lottie/SVG) or exact brand-surface matte so cuts never flash white.
- **Poster frame:** Crisp, complete resting lockup frame exported as static fallback/thumbnail.
- **Sound parity:** Fully readable muted; optional single subtle audio cue synced to the lockup frame for video only (no audio autoplay in the app).
- **Reduced motion:** `@media (prefers-reduced-motion: reduce)` variant that drops movement and spins, landing immediately or via a `<= 150 ms` opacity cross-fade on the finished lockup.
- **Honest validation:** Strip the 35% claim from the brief. Approve on muted legibility, light/dark/one-color consistency, and passing the swap test—and if you want recall data, run a small muted comparison test with real customers against the static mark.

Send this back as a revision request before approving animation frames: drop the app splash first, lock the grounded reveal style, and require a short storyboard or style-frame pass showing light, dark, and one-color end states before full render.
