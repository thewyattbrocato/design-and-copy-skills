# Yardline Freight — Brand Guidelines
## Movement & Animation

> **In one sentence:** Yardline Freight moves like a **calibrated dock lock**—decisive travel along a clear track, a firm arrest, and immediate stillness so work can continue.

Our product runs inside dispatch offices for 8–10 hours a day; our marketing runs in crowded feeds and loud trade-show halls. Those two environments need different speeds, not different personalities. Every animation—whether a 160 ms popover or a 5-second event bumper—pulls from the same **direction, curve family, and overshoot discipline**, then scales only its *duration, distance, and hold time* to match the viewer's attention.

---

### 1. Motion Principles

1. **Track, Don't Drift**
   Movement follows strict horizontal and vertical axes—lanes, rails, and rows. Avoid arcs, wandering orbits, and arbitrary diagonals.
   *Test:* If you traced the element's path, would it look like a rail switch or a butterfly?

2. **Decisive Arrival, Hard Settle**
   Elements launch quickly, decelerate smoothly into position, and stop cleanly with zero wobble. Momentum communicates reliability and operational control.
   *Test:* Does the final frame feel locked into place, or still bobbing?

3. **Attention-Matched Duration**
   The more often a user triggers something, the faster—or stiller—it must be. High-frequency dispatch actions snap; rare milestones, launch reels, and bumpers earn room to breathe.
   *Test:* Would a dispatcher clicking this 120 times per shift thank us or mute it?

4. **Rest Is the Default**
   Stillness makes motion legible. Dispatch boards stay calm until something requires attention. Video edits earn impact from clean held frames—not nonstop camera movement.
   *Test:* What stays completely still while this moves?

---

### 2. One Identity, Two Pacing Registers

Product designers and video editors share the same physics and directional rules, but operate inside separate **pacing registers**.

| Dimension | Operational Register *(Product Web App)* | Expressive Register *(Reels, Bumpers, Keynote)* |
| :--- | :--- | :--- |
| **Viewer context** | Heads-down, repetitive, 8+ hr shifts | Lean-back, first impression, high ambient noise |
| **Job of motion** | Preserve spatial context, confirm state, never delay input | Establish brand tempo, direct the eye, dramatize outcomes |
| **Curve family** | **Shared** (`ease-settle`, `ease-shift`, `ease-clear`) | **Shared** (plus `ease-detent` for logo/hero lockups) |
| **Directional grammar** | **Shared** (`+X` forward, `-X` drill-in, `-Y` surface) | **Shared** |
| **Overshoot / bounce** | **0%** (strictly zero) | **≤ 1%** (micro-weight on signature lockups only) |
| **Typical duration** | `0–260 ms` (hard cap: `420 ms`) | `500–1,400 ms` (`15–42 fr` @ 30 fps) |
| **Travel distance** | `6–16 px` offsets; short edge-anchored slides | Full-frame wipes, masked baseline reveals, controlled scale |
| **Hold frames** | None—user takes control immediately | `1.5–3.0 s` clean holds for legibility and confidence |
| **Ambient / looping motion** | Banned (except capped critical alerts) | Subtle, low-contrast horizontal transit sweeps only |
| **Frame rate** | `60 fps` target (compositor-only) | `30 fps` default (matches UI capture); `24 fps` keynote |

---

### 3. Shared Curve System

Do not invent custom easing per screen or cut. Pull from this four-curve set (+ one video-only signature detent).

| Token | Role | CSS Value | After Effects Value / Speed Graph Guide |
| :--- | :--- | :--- | :--- |
| **`ease-settle`** *(primary)* | Entrances, drawers, modals, lower thirds, masked reveals | `cubic-bezier(0.16, 1, 0.3, 1)` | Steep immediate launch; zero ease-in ramp. **Incoming influence: `70%` at speed 0.** (Value Graph handles: out `16% / 100%`, in `30% / 100%`.) |
| **`ease-shift`** | Elements moving A → B while staying on screen (active tab bar, reorder, camera pans between anchors) | `cubic-bezier(0.4, 0, 0.2, 1)` | Asymmetric ease-in-out—heavier brake than launch. **Out: `40%` at speed 0. In: `80%` at speed 0.** |
| **`ease-clear`** | Exits, dismissals, collapsed panels, wipe-outs | `cubic-bezier(0.4, 0, 1, 1)` | Gentle release, decisive clear-out; never lingers. **Out: `40%` at speed 0. In: sharp cut (0% ease).** |
| **`linear`** | Constant-rate progress bars, live route/ETA scrubbers, continuous transit-line loops | `linear` | Linear keyframes. Never use for entrances, exits, or camera moves. |
| **`ease-detent`** *(video & hero logo lockups only)* | Physical "latch" feel on the final Yardline wordmark or hero stat lock | Spring: `mass: 1`, `stiffness: 420`, `damping: 34` *(~0.95% seat)* | `ease-settle` into a 1–2 fr micro-settle (`101% → 100%` max scale or `2 px` back-seat). Never rubbery. |

> **Avoid:** Symmetric `ease-in-out` for entrances (feels sluggish), `ease-in` for arrivals (slams unnaturally), and elastic/back curves anywhere in Yardline's ecosystem.

---

### 4. Timing & Frame Scale

Product specs reference **milliseconds**; video timelines reference **frames** (`fr`). Keep both anchored to the same scale.

| Token | Duration | @ 30 fps | @ 24 fps | Use In |
| :--- | :--- | :--- | :--- | :--- |
| `duration-instant` | `0 ms` | `0 fr` | `0 fr` | **Product:** table sort/filter, keyboard row nav, inline cell edits, bulk toggles, post-drop snap |
| `duration-micro` | `100–120 ms` | `3–4 fr` | `3 fr` | **Product:** hover washes, checkbox/toggle ticks, focus rings, press feedback, tooltip fade |
| `duration-short` | `160–180 ms` | `5 fr` | `4 fr` | **Product:** dropdowns, popovers, tab indicator slides, inline errors, toast entrances |
| `duration-base` | `220–260 ms` | `7–8 fr` | `6 fr` | **Product:** load-detail drawers, side panels, modals, view cross-fades |
| `duration-deliberate` | `360–420 ms` | `11–13 fr` | `9–10 fr` | **Product (rare ceiling):** onboarding steps, empty-state reveals, mobile sheets |
| `duration-beat` | `500–700 ms` | `15–21 fr` | `12–17 fr` | **Video only:** lower-third wipes, feature title cards, UI framing transitions |
| `duration-stage` | `800–1,400 ms` | `24–42 fr` | `19–34 fr` | **Video only:** event bumper lockups, launch-reel chapter wipes, booth transitions |

**Exit Multiplier Rule:** Exits run at **65–75%** of their entrance duration (e.g., a drawer opens in `240 ms` / `7 fr` and closes in `160 ms` / `5 fr`). Departures clear space; they never perform.

---

### 5. Directional Grammar & Signature Transition

Direction always carries operational meaning—identical in the web app and on stage.

| Vector | Operational Meaning | Product Example | Video Example |
| :--- | :--- | :--- | :--- |
| **Left → Right (`+X`)** | Progress, chronology, lane flow (pickup → delivery) | Route progress bars, multi-step wizard advance | Chapter transitions, route-line sweeps, bumper track entry |
| **Right → Left (`-X`)** | Inspect detail, step back, undo | Load-detail drawer sliding from right edge over anchored board | Supporting callouts tucking right-to-left beside a hero UI screen |
| **Bottom → Top (`-Y`)** | Surfacing new info, rising status | Toast entrance (`8–12 px` offset), modal lift (`8 px` + opacity) | Headline and lower-third masked baseline reveals |
| **Top → Bottom (`+Y`)** | Expanding menus, retracting/clearing | Filter dropdowns (`6 px`), dismissed notification drop | Exit wipes clearing off frame |
| **Z-Axis / Scale** | Focal depth (restrained) | Popovers/modals `0.97 → 1.0` | Slow hero push `1.0 → 1.04` (max `1.06`); never dramatic zooms |

#### The Signature Move: **The Yardline Cut**
Our unifying visual motif across web and video is a **clean masked reveal across a 1–2 px horizontal or vertical hairline**—referencing a yard gate lifting or a manifest line clearing.
- **In Video:** Use track mattes / linear wipes keyed to `ease-settle` for title cards, lower thirds, UI-to-live-action transitions, and the logo lockup.
- **In Product:** Reserve `clip-path` hairline reveals for *rare, high-signal moments*—onboarding headers, route-optimization completion, and progress track fills. Never apply decorative wipes to routine modals or tables.

---

### 6. Product Design Spec: Protecting Daily Dispatch Work

Dispatchers process live exceptions, detention timers, and carrier updates under time pressure. Speed and predictability override polish.

#### Daily-Use Motion Budget
- **Tier 0 — Always Instant (`0 ms`, zero movement):** Table sorting, filtering, pagination, keyboard row focus (`↑`/`↓`/`j`/`k`), inline cell editing, bulk status updates, and confirming a dragged load once dropped.
  *Tip:* When live telemetry updates a row, apply a **180 ms subtle background color wash** that fades back to neutral—do not physically slide or swap rows.
- **Tier 1 — Lightweight Orientation (`100–260 ms`, interruptible):** Load drawers, command palette (`Cmd+K`), popovers, filter bars, tab underline slides, toast notifications. Every transition **must be interruptible**: hitting `Esc` at `40 ms` or clicking another load immediately redirects the animation without queueing or locking input.
- **Tier 2 — High-Signal Rare Moments (`260–420 ms`, non-blocking):** First-run onboarding, major route-plan generation completion, critical exception banners (subtle border/dot pulse capped at **3 cycles**, then static high-contrast state).

#### Non-Negotiable Dispatch Guardrails
- **No row staggering.** Never cascade-animate 20+ table rows on load or filter. Stagger is permitted only for 3–5 grouped summary KPIs (`25–35 ms` step, total stagger `< 120 ms`, initial load only).
- **No shifting rows under the cursor.** Incoming GPS pings or ETA changes must not auto-resort a live table mid-interaction. Surface a quiet non-blocking banner (`"3 loads updated — Refresh"`) or update values in place.
- **No flash-spinners.** Delay loading indicators by `150 ms`. For waits over `1 s`, use static muted skeletons or a gentle low-contrast pulse—never high-contrast diagonal shimmers sweeping across full-width tables.
- **Compositor-only properties.** Animate only `transform`, `opacity`, and `clip-path`. Never animate `width`, `height`, `top`, `left`, `margin`, or large `blur()` filters. Dispatchers frequently run dual 1080p monitors on mid-tier enterprise laptops.
- **No idle motion.** Zero bobbing empty-state illustrations, zero breathing CTAs, zero animated background gradients.
- **Reduced Motion + In-App Instant Mode.** Honor OS `prefers-reduced-motion: reduce` by replacing spatial movement with instant state changes or `≤ 80 ms` opacity fades and disabling all pulses and map auto-pans. Also expose an in-app **"Instant Transitions"** workspace toggle, since enterprise-managed dispatcher machines often lock down OS accessibility flags.

#### Copy-Ready CSS Tokens
```css
:root {
  /* Shared easing */
  --yf-ease-settle: cubic-bezier(0.16, 1, 0.3, 1);
  --yf-ease-shift:  cubic-bezier(0.4, 0, 0.2, 1);
  --yf-ease-clear:  cubic-bezier(0.4, 0, 1, 1);
  --yf-ease-linear: linear;

  /* Product duration scale */
  --yf-dur-instant:    0ms;
  --yf-dur-micro:      110ms;
  --yf-dur-short:      170ms;
  --yf-dur-base:       240ms;
  --yf-dur-deliberate: 380ms;

  /* Exit duration helper (~70% of base entrance) */
  --yf-dur-exit-base:  170ms;
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --yf-dur-micro:      0ms;
    --yf-dur-short:      0ms;
    --yf-dur-base:       80ms;
    --yf-dur-deliberate: 80ms;
    --yf-dur-exit-base:  0ms;
  }
}
```

---

### 7. Video & Motion Spec: Launch Reels & Event Bumpers

Expressive motion stretches Yardline's shared grammar for clarity at distance and impact with sound.

#### Canonical Structure: **Snap → Travel → Lock → Hold**
Every video asset builds rhythm around clean arrival and earned stillness—not constant velocity.

#### Reference Blueprint: **5-Second Event Bumper** *(30 fps / 150 frames)*
| Frame Window | Beat | Visual Direction |
| :--- | :--- | :--- |
| `0–18 fr` (`0.0–0.6 s`) | **Snap** | A crisp `2 px` yardline track sweeps `+X` (`ease-settle`) across a calm dark or light field. |
| `18–48 fr` (`0.6–1.6 s`) | **Travel & Lock** | Brand mark and wordmark reveal cleanly out of the line mask (`ease-detent`, ≤ 1% seat). Optional muted mechanical latch hit on frame `38–42`. |
| `48–118 fr` (`1.6–3.9 s`) | **Hold** | Full lockup sits crisp and still for `2.3 s` (event tagline may mask-enter `-Y` at frame `54–68`). |
| `118–150 fr` (`3.9–5.0 s`) | **Clear** | Single clean horizontal mask wipe (`ease-clear`) or hard cut to stage feed. |

#### Launch Reels *(30–60 s)*
- **Real UI pacing:** Speed-ramp *dead waiting time* (typing, network pauses) if needed, never the physics of Yardline drawers, menus, or tabs. Never overlay elastic bounces or cartoon pops onto product mockups—prospects notice immediately on live demos.
- **2.5D restraint:** Isolated UI cards or exception alerts may tilt subtly (`≤ 8°` max angle, `ease-shift` settle) with soft grounded shadows. Spinning 3D browser slabs and whip-zooms between screens are banned.
- **Camera discipline:** One deliberate push per scene (`1.0 → 1.04–1.06`, `ease-shift`). Hard-cut or Yardline-wipe between beats instead of dizzying zoom-throughs.
- **Metric holds:** Pause cleanly on key proof points (`2.0 s` minimum for headlines/numbers; `3.0 s` minimum for lower thirds).

#### Trade-Show Booth Loops
- Design for **15-foot legibility** in bright convention lighting: high contrast, generous type size, `3–4 s` static reading holds between `duration-stage` transitions, and slow `+X` horizontal route-line motion. Avoid strobing flashes or dense spinning charts.

#### Typography, Blur & Audio
- **Type animation:** Masked baseline reveal moving `-Y` (~100% of line height, `14–18 fr` @ 30 fps, `ease-settle`, max `2–3 fr` stagger per line). Exit in `10–12 fr` with `ease-clear`. No letter-by-letter bouncing, spinning words, or variable-scale kinetic chaos.
- **Motion blur:** `180°` shutter angle max on editorial shapes and transitions. **Disable or drastically reduce blur on UI data screens and numerals** so freight IDs, ETAs, and rates stay razor-sharp.
- **Sound design:** Ground audio cues in the physical referent—tight muted latch clicks, low damped thuds, clean subtle ticks timed to the **Lock** frame. No boings, sci-fi lasers, or loud whoosh risers on every text card.

---

### 8. Quick Check: Do / Don't

| Do | Don't |
| :--- | :--- |
| Use `ease-settle` and masked straight-line reveals across both app and video | Use different curve personalities between marketing ("bouncy") and product ("flat") |
| Snap high-frequency dispatch edits and sorts at `0 ms` | Animate 30 table rows cascading down on every filter change |
| Highlight incoming live data with a quiet fading color wash | Auto-jump rows vertically underneath a dispatcher's cursor |
| Hold video lockups and key product metrics still for `2–3 s` | Keep zooming, wobbling, or cycling text while viewers are trying to read |
| Make every Tier 1 UI transition interruptible mid-flight | Lock keyboard shortcuts or clicks until a modal exit finishes |
| Pair video lockups with one crisp, damped detent cue | Put whoosh SFX or pulsing glows on every secondary label |

---

### 9. Governance & Handoff

Keep product and marketing synced without heavy process:

- **One Token Source:** Store canonical curves and duration values in the shared design-tokens JSON (`design-system/motion.json`), synced to CSS custom properties for engineering and mirrored in a downloadable **Video Motion Kit** (After Effects curve presets, `.mogrt` lower-third and bumper templates, and Premiere/Resolve Yardline-wipe presets).
- **Quarterly Check:** Before major launches or conferences, Product Design Lead and Brand Motion Lead do a 20-minute side-by-side pass comparing the latest launch reel against the live dispatch UI. If they feel like different companies, pull the outlier back to the shared curves.

#### Pre-Ship Checklist
**Product PRs**
- [ ] All recurring dispatch-grid interactions are `0 ms` (or tint-only wash)
- [ ] Entrances/exits use shared `--yf-ease-*` and `--yf-dur-*` tokens; zero overshoot
- [ ] Transitions interrupt cleanly and never block keyboard input
- [ ] Only `transform`, `opacity`, and `clip-path` animate; no large `blur()` or row layout shifts
- [ ] Verified under `prefers-reduced-motion: reduce` and Instant Transitions toggle

**Video Exports**
- [ ] Entrances use `ease-settle` / Yardline Cut mask; lockups stay ≤ 1% seat
- [ ] Product mockups obey real Yardline UI physics (no bouncy cards or fake 3D flips)
- [ ] Key numbers and lower thirds hold completely still for ≥ 2.0–3.0 s
- [ ] Motion blur leaves UI numbers and freight IDs legible; exported at 30 fps (or 24 fps keynote)
- [ ] Audio cues hit once on the Lock frame—zero novelty whooshes or cartoonish pops
