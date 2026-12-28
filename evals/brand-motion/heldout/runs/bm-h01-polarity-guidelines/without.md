# Section 06 · Movement & Animation
**Yardline Freight Brand Guidelines — Product Design, Engineering & Video/Motion**

---

## 1. Movement Thesis: *Locked on the Yardline*

Yardline Freight moves like a well-run dock: **weighted, forward-moving, and square on the stripe.** Think of a yard tractor spotting a trailer into Bay 12—purposeful travel, rapid deceleration, a crisp lock into position, and zero wobble afterward.

That physical referent drives both our web app and our marketing film. Freight does not bounce, float, or drift. Neither does our brand.

### Three Core Principles

| Principle | What it means in practice | Product UI ("Dispatch") | Video & Events ("Transit") |
| --- | --- | --- | --- |
| **1. Decisive Arrival** | Objects travel briskly and settle dead-still with zero overshoot. | Load cards, drawers, and panels seat cleanly without springs that jiggle or wait to settle. | Titles, UI crops, and lockups glide fast into position and hold razor-still. |
| **2. Zero Dead Air** | Motion serves orientation or rhythm—never delays the next beat or action. | **Input is never blocked.** Keystrokes and clicks interrupt any in-flight transition immediately. | Cut early on movement; avoid empty fades, slow drifts, or filler transitions between beats. |
| **3. Earned Emphasis** | Only state changes and key narrative turns get energy. Everything else stays calm. | Reserve accent motion for exceptions, SLA risks, and active drag targets—never decorative loops. | Alternate **hard cuts** with **one directional wipe** per beat so the eye knows what matters. |

**Character Check:**
- **Always:** Taut, grounded, calibrated, horizontal-forward, quiet when idle.
- **Never:** Bouncy, rubbery, floaty, theatrical, blinking, or slow to clear the screen.

---

## 2. One Track, Two Gears

Product designers and video editors pull from the **same physics and directional grammar**, separated into two speed registers so launch-reel energy never leaks into an 8-hour dispatch shift.

| Dimension | Shared DNA (Never Changes) | Gear 1: **Dispatch** (Product UI) | Gear 2: **Transit** (Marketing, Reels, Events) |
| --- | --- | --- | --- |
| **Goal** | Predictable, freight-grade clarity | Protect speed, preserve spatial context, cut fatigue | Hold attention, dramatize momentum, lock brand recall |
| **Curves** | Exact same 5 named easing signatures | `dock`, `track`, `depart`, `meter` | All 5, including `haul` for hero moves |
| **Overshoot / Bounce** | **0%** (zero visible bounce) | Critically damped drag springs only (`ζ ≥ 1.0`) | None—snappy deceleration replaces overshoot |
| **Duration Ceiling** | Exits run 25–35% faster than enters | **250 ms hard max** (`0 ms` for high-frequency actions) | Up to **1,000 ms** for hero wipes & camera pushes |
| **Simultaneous Motion** | One focal move per view or cut | Max 1 moving layer + lightweight sibling reflow | Choreographed multi-layer beats + kinetic type |
| **Sound** | Silent product by default | None (unless explicit user alert setting) | Dry, mechanical clicks/thuds paired to dock locks |

---

## 3. Directional Grammar: *Forward Means Eastbound*

Both interfaces and timelines map motion to the same spatial axes so a launch reel feels like the web app widened onto a stage.

- **X-Axis (Progress, Routing & Sequence):** Forward motion travels **left-to-right**. Next workflow steps, route advances, and scene wipes enter cleanly from the right or wipe outward from a left anchor. Returning/undoing reverses cleanly along the same line.
- **Y-Axis (Elevation & Layering):** Overlays, dropdowns, and load detail sheets use short vertical or edge-anchored settles (never falling from the top of the viewport like dropped crates).
- **Z-Axis (Focus Only):** Modals and command palettes scale subtly from `0.97 → 1.0` (never ballooning from `0`). In video, camera push-ins stay restrained (`100% → 104%` max on hero UI plates).
- **The Yardline Anchor:** Every structural wipe or divider reveal originates from a **hard, crisp edge**—a 1 px hairline in UI or a 2–4 px accent rule in video—rather than soft radial blurs, diagonal slashes, or generic swooshes.

---

## 4. Shared Physics: Curves & Spring Spec

Use these exact five curves everywhere—CSS, React/Framer Motion, Rive/Lottie, After Effects, and DaVinci Resolve.

| Token | Curve (`cubic-bezier`) | After Effects Speed Graph (Out / In) | Character | Product Use | Video & Event Use |
| --- | --- | --- | --- | --- | --- |
| **`dock`** | `cubic-bezier(0.2, 0, 0.05, 1)` | Out: `0 speed / 20%`<br>In: `0 speed / 95%` | Quick pull-off, deep authoritative lock. **Zero overshoot.** | Panels, drawers, toast enters, cards settling into place | Title-card locks, logo line reveals, UI focus crops entering frame |
| **`track`** | `cubic-bezier(0.4, 0, 0.2, 1)` | Out: `0 speed / 40%`<br>In: `0 speed / 80%` | Brisk launch, controlled glide between two fixed spots. | Tab indicators, toggled segments, map re-centers, row highlight slides | Cursor snaps, UI-to-UI transitions, camera pans between features |
| **`depart`** | `cubic-bezier(0.5, 0, 0.85, 0.2)` | Out: `0 speed / 50%`<br>In: peak exit velocity (`15%` handle)* | Calm release that accelerates cleanly off-screen. | Closing modals, dismissed alerts, exiting tooltips & sheets | Scene exits, clearing UI plates before a hard cut |
| **`haul`** | `cubic-bezier(0.65, 0, 0.35, 1)` | Out: `0 speed / 65%`<br>In: `0 speed / 65%` | Heavy, symmetric S-curve with deliberate weight. | *Prohibited in daily UI* (feels sluggish under 250 ms) | Full-frame lane wipes, hero lockups, slow push-ins, event bumpers |
| **`meter`** | `cubic-bezier(0, 0, 1, 1)` | Linear keyframes (no ease) | Constant rate, zero acceleration bias. | Live GPS truck pings, SLA progress bars, skeleton sweep | Scroll-linked rigs, route tickers, timeline scrubbers, continuous loops |

*\*Note for editors:* Curves `dock`, `track`, and `haul` start and end at exact `0` velocity, so the AE Speed Graph percentages above match CSS 1:1. `depart` exits with non-zero velocity—if building manually without a cubic-bezier plugin (e.g., Flow), paste the CSS curve directly or drag the incoming handle steep down to ~15% influence so the element never stalls at the end of its exit.

### Spring Spec (Direct Manipulation Only)
Use springs **only** where the dispatcher physically grabs or drops an element (e.g., dragging a load onto a driver lane or carrier slot):
- **Properties:** `stiffness: 500`, `damping: 45`, `mass: 1` (damping ratio `ζ ≈ 1.01` — critically damped, zero bounce).
- Never apply springs to modals, dropdowns, tooltips, or marketing typography.

---

## 5. Duration & Frame-Count Scale

All durations align across web milliseconds and standard video timelines. Round video keyframes to the nearest whole frame (`≈` denotes rounded fractional frames).

| Token | Milliseconds | 24 fps | 30 fps | 60 fps | Gear | Typical Use |
| --- | --- | --- | --- | --- | --- | --- |
| **`instant`** | `0 ms` | `0f` | `0f` | `0f` | Dispatch | Keyboard nav, table sort/filter, bulk edits, live search, telemetry numbers |
| **`snap`** | `100 ms` | `≈ 2f` | `3f` | `6f` | Dispatch + Transit | Hover fill, focus ring, button press, checkbox/toggle, fast micro-cut |
| **`exit`** | `150 ms` | `≈ 4f` | `≈ 5f` | `9f` | Dispatch + Transit | Closing drawers/modals/menus, dismissed toasts, clearing overlays |
| **`base`** | `200 ms` | `≈ 5f` | `6f` | `12f` | Dispatch + Transit | Tab track slide, dropdown open, load-card slot settle, toast enter |
| **`panel`** | `250 ms` | `6f` | `≈ 8f` | `15f` | Dispatch Ceiling | Load detail drawer, command palette, modal enter, filter sidebar |
| **`beat`** | `400 ms` | `≈ 10f` | `12f` | `24f` | Transit (rare UI*) | Video UI-state beat, kinetic line reveal (*product onboarding/empty-states only*) |
| **`scene`** | `600 ms` | `≈ 14f` | `18f` | `36f` | Transit Only | Full-frame yardline wipe, chapter title lock, featured metric card entrance |
| **`anchor`** | `1000 ms` | `24f` | `30f` | `60f` | Transit Only | Slow camera push, wordmark lockup draw, trade-show LED loop segment |

**Asymmetry Rule:** Exits always run **25–35% faster** than enters. A drawer that opens in `250 ms` (`panel`) closes in `150 ms` (`exit`). Never make a dispatcher wait for chrome they already dismissed.

---

## 6. Product UI Rules: Protecting Daily Dispatch Work

Dispatchers process hundreds of loads, alerts, and table rows per shift. **If an animation delays the next keystroke or draws the eye twice, remove it.**

### Motion Gatekeeper Table

| Interface Event | Allowed? | Spec & Curve | Max Duration | Guardrail / Velocity Rule |
| --- | --- | --- | --- | --- |
| **Keyboard row nav, cell focus, sorting, filtering, pagination** | **No** | Instant swap | `0 ms` | Never delay arrow-key speed or animate 200+ table rows on re-sort. |
| **Live numeric telemetry** (ETAs, rates, load counts) | **No** | Instant text update with `tabular-nums` | `0 ms` | No rolling odometer counters—numbers must be scannable mid-call. |
| **Hover, button press, icon toggle** | Yes | Color/border/scale (`0.985` on press), `track` | `100 ms` | Transition only interactive states; never animate rows on passive scroll. |
| **Status pill change** (*In Transit → Delayed*) | Yes | Opacity/background swap, `snap` | `100–150 ms` | Single calm color settle. Brief 1× border/row flash only for **external updates**; never loop. |
| **Critical exception / SLA alert** | Yes (restrained) | Left 3 px yardline edge pulse + slide-in, `dock` | `200 ms` | **One** crisp arrival. Zero screen shake, zero red strobe/blink loops. |
| **Drawer, detail sheet, modal, command palette** | Yes | `dock` in (`panel`), `depart` out (`exit`); slight `0.97 → 1` scale for modals | `250 ms` in / `150 ms` out | Accept clicks/shortcuts immediately during transition; cancel in-flight animation on re-toggle. |
| **Drag-and-drop load assignment** | Yes | Dragged item follows cursor `0 ms`; drop settles via Spring (`500/45/1`); sibling reflow `track` | `≤ 180 ms` reflow | No drop confetti, wobble, or bounce when slotting freight to a carrier. |
| **Live map & GPS vehicle pins** | Yes | Position interpolated on `meter` (`linear`) | Matches ping interval | Trucks move steadily along lanes; never ease-bounce a pin between coordinates. |
| **Loading skeletons** | Delayed only | Subtle flat band sweep, `meter` | `1.6 s` loop | **Delay appearance by `200 ms`** so cached/fast queries never flash skeleton chrome. |
| **Initial board/list stagger** | First mount only | Max 4–6 visible items, `20–30 ms` offset, `dock` | `≤ 120 ms` total stagger | Run **once** per route load; never re-stagger on filter, refresh, or WebSocket updates. |

### Engineering & Compositor Rules
- **Compositor-only properties:** Animate `transform` and `opacity` (plus simple `clip-path` wipes sparingly). Do **not** animate `width`, `height`, `top`, `left`, `margin`, `padding`, or `box-shadow` inside data tables or dispatch boards.
- **No scroll-jacking or app parallax:** Scroll containers use native browser physics.
- **Interruptibility is mandatory:** Never lock controls with `isAnimating` flags or chain sequential timeouts before updating application state. Data updates first; pixels catch up.

---

## 7. Video, Launch Reels & Event Bumpers

Marketing reels and trade-show screens are our **Transit** gear: bolder scale, fuller framing, and rhythmic holds—built from the exact same `dock`, `track`, `depart`, `haul`, and `meter` primitives.

### Showing the Product Honestly
- **Never fake bouncy dashboards.** Build screen captures or motion-graphics reconstructions using the exact easing curves and rectangular, zero-overshoot grammar of the app.
- **Isolate the action:** Zoom/frame cleanly to the single lane, drawer, or alert being explained (`1.5×–3×` UI scale). Snap simulated cursors on `track`—no wandering Bezier loops.
- **Hold for comprehension:** Hold every key metric, status change, or value prop completely still for at least **`1.2–1.5 s`** on web/social reels, and **`2.0 s+`** on expo-floor screens.

### Format Blueprints

| Deliverable | Length | Pacing & Cut Grammar | Typical Structure |
| --- | --- | --- | --- |
| **Event Bumper / Stinger** | `3–5 s` (silent-first) | Zero wasted lead-in; `1` yardline wipe + hard lock | `0.0–0.6 s`: Hard vertical/horizontal rule slices frame (`haul`)<br>`0.6–2.4 s`: Crisp feature flash or kinetic headline (`dock`, 1–2 cuts)<br>`2.4–4.5 s`: Dead-still wordmark + URL hold (clean cut-out or seamless loop) |
| **Launch Reel** | `30–60 s` | ~70% **hard cuts**, ~30% **left-to-right yardline wipes** (`scene`). Avoid wipes back-to-back. | Fast problem frame → crisp product action clips (cursor snaps on `track`, panels lock on `dock`) → single stat/proof hold → Yardline Lock end card. |
| **LED Wall / Booth Loop** | `15–30 s` seamless | Slow, high-contrast plates (`anchor` push max `104%`); readable from 20+ ft | Continuous forward route rhythm with zero flashing, no tiny UI tables, and repeating clean start/end frame. |

### The Signature Motion Move: *The Yardline Lock* (Logo & End-Card Build)
1. **Strike (`0–200 ms` / `6f` @30):** A crisp vertical or horizontal accent rule (`2–4 px`) draws sharply across its axis on `dock`.
2. **Reveal (`150–550 ms` / `12f` @30):** The wordmark wipes cleanly out from the rule via mask (`clip-path` / track matte) on `haul`—never fading up from darkness in the center of the frame.
3. **Seat (`450–700 ms`):** Rule snaps to its resting accent position alongside the wordmark. Zero bounce, zero glow flare.
4. **Hold (`1.5–2.5 s`):** Dead-still resting lockup with safe margins for captions, booth cropping, or end-screen overlays.

### Kinetic Type & Sound Pairing (Transit Only)
- **Typography stagger:** Reveal lines or short word groups (not single chaotic letters) with a `2–3 frame` (`65–100 ms`) offset at 30 fps on `dock`, total group entrance **`≤ 300 ms`**. Keep baselines locked—no drifting floats.
- **Audio cues (optional, never required):** Short, dry mechanical ticks, muffled pneumatic releases, or low muted thuds synced exactly to the end of a `dock` settle or yardline strike. Avoid cartoon whooshes, glass shatters, or bloated trailer horns. Every reel and bumper must still make complete sense **on mute**.

---

## 8. Accessibility & Reduced Motion

Motion must never gate usability or trigger vestibular discomfort.

- **Web App (`prefers-reduced-motion: reduce`):**
  - Replace all positional slides, zooms, pans, and skeleton sweeps with **instant state swaps (`0 ms`)** or restrained **opacity fades (`≤ 100 ms`)**.
  - Pause/disable smooth scrolling and remove any ambient pulse indicators (keep static high-contrast badges and labels).
  - Never suppress status feedback itself—just switch the carrier from *movement* to *instant color/border/text clarity*.
- **Video & Event Displays:**
  - **Photosensitivity cap (WCAG 2.3.1):** Strictly **under 3 flashes per second** across all reels, bumpers, and LED loops.
  - Avoid rapid full-screen lateral strobing or high-contrast whip-pans.
  - Deliver burned-in or sidecar captions plus a clean **static poster frame** for every embedded marketing video. Web hero loops running longer than `5 s` must expose a visible pause control.

---

## 9. Shared Token Spec & Handoff Sheet

### CSS Custom Properties (Source of Truth for Web & Design Systems)

```css
:root {
  /* Yardline Freight — Shared Motion Curves */
  --yl-ease-dock:   cubic-bezier(0.2, 0, 0.05, 1);   /* Decisive arrive, zero bounce */
  --yl-ease-track:  cubic-bezier(0.4, 0, 0.2, 1);    /* On-screen state/position shift */
  --yl-ease-depart: cubic-bezier(0.5, 0, 0.85, 0.2); /* Clean accelerating exit */
  --yl-ease-haul:   cubic-bezier(0.65, 0, 0.35, 1);  /* Video / hero wipes only */
  --yl-ease-meter:  cubic-bezier(0, 0, 1, 1);        /* Telemetry, linear tracks */

  /* Durations — Dispatch Gear (product UI caps at 250ms) */
  --yl-duration-instant: 0ms;
  --yl-duration-snap:    100ms;
  --yl-duration-exit:    150ms;
  --yl-duration-base:    200ms;
  --yl-duration-panel:   250ms;

  /* Durations — Transit Gear (video / rare onboarding beats) */
  --yl-duration-beat:    400ms;
  --yl-duration-scene:   600ms;
  --yl-duration-anchor:  1000ms;

  /* Safe Fade Fallback */
  --yl-duration-fade:    100ms;
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --yl-duration-snap:   0ms;
    --yl-duration-exit:   0ms;
    --yl-duration-base:   0ms;
    --yl-duration-panel:  0ms;
    --yl-duration-beat:   0ms;
    --yl-duration-scene:  0ms;
    --yl-duration-anchor: 0ms;
    --yl-duration-fade:   100ms; /* Preserve crisp opacity feedback only */
  }
}
```

> **React / Framer Motion Spring Export:** `export const YL_SPRING_DRAG = { type: "spring", stiffness: 500, damping: 45, mass: 1 };`

### Video & After Effects Preset Card
- **Timeline FPS:** `30 fps` default for launch reels, social, and UI demos · `24 fps` for flagship film · `60 fps` only when capturing live scroll/LED motion requiring high temporal sharpness.
- **Named Preset Library:** Mirror CSS tokens inside Flow/AE presets and Resolve templates: `YL_Dock`, `YL_Track`, `YL_Depart`, `YL_Haul`, `YL_Meter`.
- **Cross-Team Versioning:** Keep Lottie/Rive micro-animations (onboarding graphics, empty-state icons) in the shared design-system repo alongside the CSS token version—when a curve or duration changes, both web and video templates bump together.

---

## 10. Quick-Reference Do / Don't

| Product Designers & Engineers (Dispatch Gear) | Video Editors & Motion Designers (Transit Gear) |
| --- | --- |
| **DO** use `0 ms` for arrow-key row nav, sorting, filtering, and live numbers. | **DO** build reveals off a hard 2–4 px yardline rule moving left-to-right. |
| **DO** close panels faster (`150 ms` `depart`) than they open (`250 ms` `dock`). | **DO** rely on crisp hard cuts for ~70% of a reel and save wipes for chapter turns. |
| **DO** keep keyboard/click input responsive while a drawer finishes moving. | **DO** hold finished UI states and metrics completely still for `1.2–2.0 s`. |
| **DON'T** add overshoot springs, bouncing toasts, or rolling number odometers. | **DON'T** use rubbery pop-ins, letter-by-letter bounce type, or glitch/zoom presets. |
| **DON'T** animate layout properties (`width`, `height`, `top`) inside dense tables. | **DON'T** build fake, hyper-animated UI screens that contradict how the app actually moves. |
| **DON'T** flash skeleton loaders on sub-`200 ms` responses or strobe alerts. | **DON'T** ship bumpers that rely on audio to read—or exceed 3 flashes/second. |
