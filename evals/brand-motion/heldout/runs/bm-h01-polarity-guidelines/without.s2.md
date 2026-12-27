# Movement & Animation

**Yardline Freight Brand Guidelines · Shared Spec for Product & Video**

> **Core rule: One physical character, two tempo bands.**  
> Every Yardline interface and video moves with the same mechanical discipline—fast to commit, smooth to brake, locked dead on the mark. Daily dispatch work runs tight and quiet; launch reels and event bumpers turn up the duration and travel without changing the physics.

---

## 1. Movement Identity: *Locked & Tracked*

Think of a container locking onto a chassis, a rail switch throwing cleanly, or a yard gate seating into its stop. Heavy objects in a well-run yard never bounce, wobble, or drift—they move along a defined line and stop exactly where they belong.

Three principles govern every frame we ship:

1. **Decisive departure, controlled stop.** Start moving on the first frame so actions feel immediate, spend the back half decelerating into a clean lock, and finish with **zero overshoot**.
2. **Track along rails, don't float.** Elements emerge from edges, baselines, and hairline dividers along clear horizontal or vertical axes—never drifting in from random diagonals or swelling up out of nowhere.
3. **Earn every millisecond.** If motion clarifies state, preserves spatial context, or focuses a viewer's eye, keep it. If it only decorates a screen a dispatcher sees 200 times a shift, cut it.

**The 50×/Day Test:** Any interaction triggered more than 50 times in a typical dispatch shift gets **0 ms** (instant) or **≤100 ms** feedback. Anything slower than **240 ms** belongs only to rare UI transitions or video.

---

## 2. Shared Easing & Physics Library

Product and video pull from the **same four curves**. Do not use default CSS `ease`, `ease-in-out`, or stock After Effects Easy Ease (`F9`, 33% / 33%)—they start sluggish and blur Yardline's voice into generic SaaS.

| Token | Curve (`cubic-bezier`) | After Effects Setup | Feel | Used For |
|---|---|---|---|---|
| **`yard-arrive`** | `(0.20, 0, 0, 1)` | Raw Keyframe Velocity: Out **0 speed / 20%**, In **0 speed / 100%**. Covers ~84% of travel in the first 45% of time, then glides to a dead stop. | Immediate commit, calm lock | Drawers, modals, popovers, inline reveals, video title locks, UI callouts entering |
| **`yard-track`** | `(0.40, 0, 0.20, 1)` | Raw Keyframe Velocity: Out **0 speed / 40%**, In **0 speed / 80%**. Asymmetric—pushes faster than it brakes. | Weighted slide along a fixed line | Tab underlines, split-pane resizing, board column shifts, horizontal camera pans & route wipes |
| **`yard-exit`** | `(0.30, 0, 0.80, 0.15)` | Import Flow/bezier preset (end slope is non-zero). Manual Speed Graph: Out **0 speed / 30%**, ramp continuously to peak speed at the last frame (no end brake). | Clean clearance off-frame | Dismissing drawers/modals, clearing toasts, wiping scenes or cards out in video |
| **`yard-linear`** | `(0, 0, 1, 1)` | Linear keyframes (no easing) | Mechanical, true-to-time | Determinate progress bars, route-playback scrubbers, live countdowns, video HUD timers |
| **`yard-spring`** *(pointer drag only)* | `stiffness: 420, damping: 41, mass: 1` (critically damped, ζ ≈ 1.00) | N/A (interactive only) | Inherits throw velocity; zero bounce | Drag-and-drop load assignment, mobile yard sheets with swipe velocity |

> **Why no bounce?** An elastic pop works for social stickers and consumer wallets. Yardline moves freight, appointments, and SLAs. Critically damped motion feels taut and trustworthy—never playful or flimsy.

---

## 3. Two Tempo Bands, Same Dictionary

Durations scale by **context**, not personal taste. Video uses roughly **2.5×–3.5×** product durations plus deliberate hold frames so viewers on a trade-show floor or muted LinkedIn feed can read every line.

| Scale Step | Product UI (`ms`) | Product Example | Video Duration (`ms` / `24 fps` / `30 fps`) | Video Example |
|---|---|---|---|---|
| **`instant`** | `0 ms` | Table sort/filter, inline cell edit, keyboard row focus, bulk select | `1 frame` (hard cut) | Match-cuts, beat-synced UI state jumps |
| **`snap`** | `100 ms` | Press feedback, hover tint, badge/status swap, tooltip show | `120–160 ms` (`3–4f` / `4–5f`) | Micro-ticks, cursor clicks, indicator flips |
| **`settle`** | `180 ms` *(exit: `120 ms`)* | Dropdowns, popovers, tab rail indicator, toast enter, inline error | `350–500 ms` (`8–12f` / `11–15f`) | Lower-thirds, metric callouts, badge lockups |
| **`shift`** | `240 ms` *(exit: `160 ms`)* | Load-detail drawer, quick-assign panel, modal, split-pane toggle | `500–700 ms` (`12–17f` / `15–21f`) | Scene wipes, card stacks, camera repositions |
| **`stage`** | `300 ms` *(hard UI cap; first-run / onboarding only)* | Full-view onboarding step transition | `700–900 ms` (`17–22f` / `21–27f`) | Hero title mask reveals, full-frame yardline rail sweeps |
| **`hold`** | Not used (user drives pace) | User reads at own speed | `1,500–3,000 ms` (`36–72f` / `45–90f`) | Static rest after settle on key headlines & end cards |

**Universal exit rule:** Exits run **~33% faster** (two-thirds duration) than enters (`180 ms → 120 ms`, `240 ms → 160 ms`, `600 ms → 400 ms`). Clearing old information should always feel faster than introducing new information.

---

## 4. Spatial & Directional Grammar

Consistent direction makes Yardline recognizable even when the wordmark is off-screen.

- **Forward progress = Left → Right.** Multi-step workflows, route lines, status trackers, and reel scene wipes move left to right—mirroring dispatch progression and horizontal yard lanes.
- **Detail & inspection = Trailing edge inward.** On desktop, load drawers slide in from the right edge (anchored next to the table row the dispatcher clicked). On mobile/tablet yard screens, action sheets rise from the bottom edge.
- **Reveal through masks, not fog.** Prefer crisp `clip-path` wipes (CSS) or track mattes (After Effects) emerging from a baseline or hairline rule over long opacity fades with scale-up zoom.
- **Tight travel distances (UI):** Keep micro-shifts between **`4 px` and `16 px`**, and modal/popover scale between **`0.98 → 1.00`** (never `0.5 → 1.0`). Panels slide their own width or clamp cleanly to the viewport edge.
- **One focal move per beat:**
  - *In UI:* Do not animate the table, sidebar, toast, and drawer simultaneously.
  - *In video:* Offset primary and secondary elements by **`2–4 frames`** (`~80–130 ms`)—tight choreography, never scattered confetti staggers.

---

## 5. Product UI Rules (Dispatch Speed First)

### Motion Matrix

| Surface / Component | Behavior | Token & Timing | Guardrail |
|---|---|---|---|
| **Dispatch board & data tables** (sort, filter, search, inline edit, `↑`/`↓`/`j`/`k` focus, bulk select) | Instant snap | `0 ms` | **Zero-motion zone.** Never fade, slide, or stagger rows on re-render or pagination. |
| **Buttons, icon controls, row hover** | Subtle background/border tint or `0.98` active press scale | `yard-arrive`, `100 ms` | Color/opacity shift only; no lifting shadows or glowing borders. |
| **Active tab / segmented control** | Sliding rail indicator | `yard-track`, `180 ms` | Content swaps immediately (`0 ms` or `≤80 ms` opacity) so switching views never lags. |
| **Dropdowns, menus, popovers** | Emerge `6 px` from trigger + `0.98 → 1.0` + opacity | `yard-arrive`, `180 ms` in / `yard-exit`, `120 ms` out | Immediate focus capture; never block keyboard input during open/close. |
| **Load-detail drawer & quick-assign panel** | Slide in from right edge (no full-page reflow) | `yard-arrive`, `240 ms` in / `yard-exit`, `160 ms` out | **Interruptible:** clicking Load B while Load A is opening switches immediately with no animation queue. |
| **Modals & confirmation dialogs** | Backdrop fade + `8 px` settle / `0.98 → 1.0` | `yard-arrive`, `200 ms` in / `yard-exit`, `140 ms` out | Escape key responds on frame 1 even mid-enter. |
| **Toasts & undo banners** | Slide up `12 px` from bottom anchor; auto-dismiss cleanly | `yard-arrive`, `180 ms` in / `yard-exit`, `120 ms` out | Never shake or bounce; stack vertically without reflowing the grid. |
| **Drag-and-drop load assignment** | Follows pointer 1:1; snaps to drop zone | `yard-spring` (`420 / 41 / 1`) | Drop target highlights immediately (`100 ms`); neighbors shift on `yard-track` (`180 ms`). |
| **Live alerts & telemetry** (ETA slip, detention, GPS ping) | One-shot soft highlight wash or single dot update | `yard-arrive`, `180 ms` (1 cycle only) | **No blinking red alarms.** Continuous pulsing is banned in table rows; permitted only on a single pinned active map marker (`2.8 s` subtle low-opacity breath). |
| **Loading states** | Static layout skeleton + subtle `2 s` shimmer sweep; real progress bars on `yard-linear` | `yard-linear` | No full-screen spinners blocking visible data, no animated brand logos between routes. |
| **Login, empty states, first-run onboarding** | One restrained masked lockup or rail draw | `yard-arrive`, `240–300 ms` | Runs **once** per session/onboarding step; never replays on tab return or shift refresh. |

### Performance & Engineering Guardrails

- **Compositor-only properties:** Animate **`transform`**, **`opacity`**, and discrete **`clip-path`** only. Do **not** animate `width`, `height`, `top`, `left`, `margin`, `padding`, `box-shadow`, or `filter: blur()`—dispatchers routinely keep 200+ active rows open across multi-monitor setups.
- **Always interruptible:** Every transition must retarget smoothly if the dispatcher clicks again mid-flight. Never disable buttons or trap input until an animation finishes.
- **No transition gating:** Route changes and data fetches never wait on an exit animation to begin loading.

---

## 6. Video & Motion Graphics Rules (Launch Reels & Event Bumpers)

Marketing gets wider travel, longer durations, and sound design—inside the same locked-and-tracked grammar.

### Format Presets

| Format | Length & Frame Rate | Structure | Rules |
|---|---|---|---|
| **Event Bumper** *(booth LED walls, keynote stingers, pre-roll)* | `3–8 s` · **`30 fps`** | `0–0.8s` Horizontal rail entry → `0.8–2.5s` Single proof statement or route graphic → `2.5–4.5s` Mark lock & tagline → Hold minimum `1.5 s` (`45f`) | Must read cleanly **on mute** from 20 feet away. One idea per bumper. |
| **Launch Reel** *(feature drops, social, homepage hero)* | `15–60 s` · **`24 fps`** (film/narrative) or **`30 fps`** (social/LED) | Hook in first `2 s` → Alternating fast product proof cuts & crisp typographic beats → `2.0 s` end-card lock (`48f @ 24` / `60f @ 30`) | Cut on **hard cuts**, **motion-matched horizontal wipes**, or **clean settles**—never cut sluggishly mid-fade. |
| **Logo End-Card Lock** | `2.0–3.0 s` | Divider/rail draws L→R (`yard-track`, `12–16f`) → Wordmark/mark unmasks off the rail (`yard-arrive`, `14–18f`) → Hold static (`≥36f @ 24` / `≥45f @ 30`) | No lens flares, glows, liquid morphs, bouncing dots, or spinning 3D marks. |

### Product-in-Video (Screen Capture Rule)

- Capture web app footage at **`60 fps`** so embedded cursors and scrolls stay crisp inside `24/30 fps` timelines.
- **Keep real UI tempo recognizable.** When demonstrating dispatch speed, play interactions at real speed (or a clean choreographed demo using `yard-arrive` at `1.0×–1.5×`). Never slow-motion-drag a dropdown to fill a beat, and **never add reel-style flourishes back into the live app** to match a launch video.
- Zoom into active regions using `yard-track` camera pans on a locked `0°` horizon—no faux handheld shake or Dutch tilts.

### Motion Blur & Muted-First Audio

- **Light motion blur only:** Set shutter angle to **`90°–120°`** (never heavy `180°–360°` smears). Load numbers, lane labels, and UI typography must stay legible mid-move on LED booths and small laptop feeds.
- **Muted-first:** Every launch reel and bumper must tell its story with audio off.
- **When audio is used:** Favor dry, grounded tactile cues—soft mechanical detent clicks, muted switch throws, restrained low-mid thud on the final lock. Avoid cartoon pops, high-pitched chimes, stock cinema whooshes, and aggressive glitch risers.

---

## 7. Accessibility & Visual Comfort

- **Web (`prefers-reduced-motion: reduce`):** Do not leave users with disorienting teleports or silent failures—replace *spatial motion* with *calm state changes*.
  - Remove translations, scales, wipes, and parallax.
  - Preserve quick opacity fades (`≤120 ms`) or clean instant swaps so focus shifts, drawer opens, and errors remain obvious.
  - Freeze all ambient motion (live map marker pulses become static filled indicators paired with timestamps).
  - Keep functional progress bars accurate (`scaleX` updates directly without decorative shimmer).
- **Video & Large-Format Booths:**
  - **Flash safety (WCAG 2.3.1 / broadcast safe):** Never exceed **3 flashes per second** anywhere in a bumper or reel.
  - **Large-screen vestibular safety:** Avoid sustained full-frame zooms or rapid edge-to-edge scrolling wipes on trade-show LED walls.
  - **Reading hold minimum:** Hold short headlines at rest for **`≥1.6–2.0 s`**, adding **`~0.3 s` per extra word** on longer callouts.

---

## 8. Do / Don't Quick Reference

| Area | Do | Don't |
|---|---|---|
| **Easing** | Use `yard-arrive`, `yard-track`, `yard-exit`, or `yard-linear` | Default to `ease`, `ease-in-out`, AE `F9` Easy Ease, or elastic/overshoot bounce |
| **Dispatch tables** | Instant `0 ms` updates for sort, filter, edit, and keyboard navigation | Stagger row fade-ins or slide rows around every time data refreshes |
| **Transitions** | Mask/wipe from a rail or hairline divider along L→R or edge-anchored axes | Float cards diagonally from nowhere or zoom elements from `0.5×` |
| **Alerts** | Single calm `180 ms` highlight wash + clear label | Repeating red pulses, shaking inputs, or looping warning animations |
| **Video cuts** | Hard cuts, horizontal yardline wipes, clean static holds | Whip-pans, RGB glitches, 3D card flips, lens flares, spinning logos |
| **Cross-team alignment** | Capture real UI cleanly; scale durations across the two tempo bands | Put marketing animations inside daily dispatch screens |

---

## 9. Shared Tokens & Team Handoff

### Copy-Paste CSS / Design System Tokens

```css
:root {
  /* Yardline Freight — Shared Motion Curves */
  --ease-yard-arrive: cubic-bezier(0.20, 0, 0, 1);
  --ease-yard-track:  cubic-bezier(0.40, 0, 0.20, 1);
  --ease-yard-exit:   cubic-bezier(0.30, 0, 0.80, 0.15);
  --ease-yard-linear: linear;

  /* Product UI Durations (Utility Band) */
  --dur-yard-instant: 0ms;
  --dur-yard-snap:    100ms;
  --dur-yard-settle:  180ms;
  --dur-yard-settle-exit: 120ms;
  --dur-yard-shift:   240ms;
  --dur-yard-shift-exit:  160ms;
  --dur-yard-stage:   300ms; /* hard UI cap; onboarding / first-run only */

  /* Compound Presets */
  --motion-yard-drawer-in:  var(--dur-yard-shift) var(--ease-yard-arrive);
  --motion-yard-drawer-out: var(--dur-yard-shift-exit) var(--ease-yard-exit);
  --motion-yard-popover-in: var(--dur-yard-settle) var(--ease-yard-arrive);
  --motion-yard-popover-out:var(--dur-yard-settle-exit) var(--ease-yard-exit);
}

/* Critically damped drag-and-drop spring (JS / Framer Motion)
 * { type: "spring", stiffness: 420, damping: 41, mass: 1 }
 */

@media (prefers-reduced-motion: reduce) {
  :root {
    --dur-yard-snap:        0ms;
    --dur-yard-settle:      120ms;
    --dur-yard-settle-exit: 80ms;
    --dur-yard-shift:       120ms;
    --dur-yard-shift-exit:  80ms;
    --dur-yard-stage:       120ms;
  }
}
```

### Shared Starter Kit Locations *(maintain one canonical folder)*

- **Product & Engineering:** Token JSON synced to Tailwind/CSS variables; Figma Smart Animate presets named `Yard / Arrive`, `Yard / Track`, and `Yard / Exit`.
- **Video & Motion:** Shared curve preset file (Flow JSON matching exact cubic-beziers above), MOGRT lower-thirds and end-card lockups (`24 fps` + `30 fps`), and `100°` shutter-angle render defaults.

### Governance & Three-Question Ship Check

1. **Same DNA?** Did this use one of the four `yard-*` curves (no stock Easy Ease, no bounce)?
2. **Right tempo band?** Does a dispatcher trigger it >50×/day? If yes, is it `0–100 ms` and interruptible? If it's video, does every claim hold long enough to read muted?
3. **Comfort checked?** Does UI degrade calmly under `prefers-reduced-motion: reduce`, and is video free of strobing >3 Hz and smeary motion blur?

**Change authority:** Design Systems and Brand jointly own these tokens. Product has final veto on any motion that slows dispatch throughput or hurts frame rate; Marketing may push amplitude and choreography within launch reels without adding overshoot, glitch, or off-axis drift.
