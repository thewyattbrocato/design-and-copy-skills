# Bracken Audio Model M4 — 5-Beat Scrollytelling Spec

This spec defines the layout, pacing, state machine, responsive behavior, and fallback contracts for the Model M4 launch showcase. It is structured so design can align visual keyframes and engineering can implement without ambiguity.

---

## 1. Architecture & Sticky Stage Layout (Desktop `>= 1024px`)

### Core Pattern: Semantic Flow Track + Sticky Visual Stage
Avoid placing all copy inside a `position: fixed` shell driven purely by JS. Instead, use a **2-column CSS Grid** where the left/main column holds a single sticky visual stage and the right column holds the 5 sequential beat `<section>` blocks in normal document flow. This preserves native scroll physics, deep-linkable anchors (`#beat-1`–`#beat-5`), screen-reader order, and zero-JS fallback.

```html
<section class="m4-showcase" aria-label="Model M4 Engineering Walkthrough">
  <a class="m4-skip-link" href="#m4-specs">Skip showcase to specifications</a>

  <!-- Chapter Nav (sticky pill/rail) -->
  <nav class="m4-chapter-nav" aria-label="Showcase chapters">
    <ol>
      <li><a href="#beat-1" aria-current="step">01 Cabinet</a></li>
      <li><a href="#beat-2">02 Waveguide</a></li>
      <li><a href="#beat-3">03 Woofers</a></li>
      <li><a href="#beat-4">04 Rear I/O</a></li>
      <li><a href="#beat-5">05 Calibration</a></li>
    </ol>
  </nav>

  <div class="m4-grid">
    <!-- Sticky Visual Stage (Desktop enhanced only) -->
    <div class="m4-stage-col" aria-hidden="true">
      <div class="m4-stage-sticky">
        <div class="m4-stage-canvas"><!-- Layered GPU-composited stills + SVG HUDs --></div>
      </div>
    </div>

    <!-- Narrative Track (drives scroll runway height) -->
    <ol class="m4-beats-col">
      <li id="beat-1" class="m4-beat" data-beat="1">...</li>
      <li id="beat-2" class="m4-beat" data-beat="2">...</li>
      <li id="beat-3" class="m4-beat" data-beat="3">...</li>
      <li id="beat-4" class="m4-beat" data-beat="4">...</li>
      <li id="beat-5" class="m4-beat" data-beat="5">...</li>
    </ol>
  </div>
</section>
```

### Layout Geometry & CSS Contracts
- **Container**: `max-width: 1440px; margin-inline: auto; padding-inline: clamp(24px, 4vw, 64px);`
- **Grid Split**: `grid-template-columns: minmax(0, 1.35fr) minmax(320px, 0.65fr); gap: clamp(32px, 4vw, 72px);` (~62% visual stage / ~38% narrative rail).
- **Sticky Stage Box**:
  - `position: sticky; top: var(--site-nav-h, 64px);`
  - `height: calc(100svh - var(--site-nav-h, 64px));` (use `svh`, never `vh`, to prevent viewport-chrome resize jumps)
  - `display: grid; place-items: center;`
  - **Critical CSS rule**: Every ancestor of `.m4-stage-sticky` up to `<body>` MUST use `overflow-x: clip` (never `overflow: hidden` or `overflow: auto`), or `position: sticky` will silently fail.
- **Visual Rendering Strategy**:
  - Use **layered `<picture>` stills (AVIF/WebP) + inline SVG overlays** rather than a heavy 200-frame `<canvas>` video scrub, except optionally a short 18–24 frame sprite/sequence for the Beat 3→4 cabinet rotation if design wants a true 180° turn.
  - Animate **only GPU-composited properties**: `transform`, `opacity`, `clip-path`, and SVG `stroke-dashoffset`. Never animate `width`, `height`, `top`, `left`, or `filter: blur()` on scroll.
- **Narrative Card Alignment**: Each `.m4-beat` contains an inner `.m4-beat-copy` block pinned near vertical center (`position: sticky; top: calc(var(--site-nav-h) + 28svh);`) inside its own beat runway, with `max-width: 44ch` for scannability.

---

## 2. Scroll Runway Sizing Per Beat

Runways are weighted by visual/cognitive complexity rather than uniform `100vh` blocks, and clamped in pixels so tall 4K displays don't create dead scroll miles while short laptops (`720px` tall) remain readable.

| Beat | Title | Visual Action | Runway Height | Pixel Clamp | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Acoustic Cabinet Profile | Hero 3/4 silhouette settles; chamfer & baffle dimension lines draw in | `120svh` | `clamp(720px, 120svh, 1150px)` | Establishing shot; already framed at `p = 0`, short read |
| **2** | Waveguide Dispersion | Push-in to tweeter waveguide; horizontal/vertical polar dispersion arcs radiate | `140svh` | `clamp(820px, 140svh, 1300px)` | Needs dwell time to read dispersion contour overlay |
| **3** | Dual-Woofer Cutaway | Front baffle slices/peels away via `clip-path` to expose dual woofers & internal bracing | `160svh` | `clamp(920px, 160svh, 1450px)` | Highest mechanical density; longest dwell for 3 callouts |
| **4** | Rear I/O Panel | Cabinet pivots/crossfades to rear plate; XLR, TRS, AES3, boundary DIPs highlight | `140svh` | `clamp(820px, 140svh, 1300px)` | Scannable technical callouts on a fresh camera angle |
| **5** | Room-Calibration Readout | Hardware dims slightly; DSP frequency-response HUD overlays raw room mode vs. calibrated flat curve | `150svh` | `clamp(860px, 150svh, 1380px)` | Interactive/scrubbed before→after curve morph + clean unpin |
| **Total** | **Full Showcase** | — | **`710svh`** | **`~4,140px – 6,580px`** | ~6.1 viewport heights of actual scroll travel |

---

## 3. Progress Ranges (Entry, Dwell, Exit)

Each beat `i` computes its local normalized progress `p ∈ [0.00, 1.00]`:
```js
// Cached on load & ResizeObserver (avoid layout thrashing on scroll)
p = clamp((scrollY - beat.top) / beat.height, 0, 1);
```

### Standard Beat Envelope (Beats 2, 3, 4)

| Phase | Range (`p`) | Visual Stage Behavior | Narrative Copy & Callouts |
| :--- | :--- | :--- | :--- |
| **Entry** | `0.00 – 0.25` | Previous beat completes handoff (`0.00–0.12`); current visual scales/clips/crossfades into hero framing (`0.05–0.25`). | Copy fades in (`opacity: 0→1`, `translateY: 20px→0`) across `0.08–0.22`. SVG callout leader lines draw (`stroke-dashoffset`) across `0.15–0.25`. |
| **Dwell** | `0.25 – 0.78` | **Primary hardware holds still** so users can inspect detail without fighting the scrollbar. Optional subtle secondary scrub lives strictly inside `0.35–0.65` (e.g., dispersion rings pulsing on Beat 2; cutaway depth opening from 70%→100% on Beat 3). | Copy and callouts remain at `opacity: 1`, `translateY: 0` for the entire 53% plateau. |
| **Exit** | `0.78 – 1.00` | Visual begins transition toward next beat (`0.82–1.00`) so there is never a blank frame between beats. | Callouts retract (`0.78–0.88`). Copy fades out (`opacity: 1→0`, `translateY: 0→-16px`) across `0.80–0.92`. |

### Boundary Exceptions (Critical for Polish)
- **Beat 1 Entry (`p = 0.00`)**: The cabinet profile and Beat 1 copy MUST start **already visible and legible** (`opacity: 1`) when the showcase enters the viewport—never fade in from a blank stage. Use `0.00–0.20` only for subtle ambient dimension-line drawing and a gentle `scale(1.03 → 1.00)` settle.
- **Beat 5 Exit (`p = 0.78 – 1.00`)**: **Do not fade out** the room-calibration readout or Beat 5 copy. At `p = 0.65`, the before→after calibration curve finishes morphing; from `0.65–1.00`, the visual stays fully settled (`opacity: 1`) as the sticky container reaches the bottom of `.m4-grid` and scrolls naturally off-screen into the next page section (Specs / Pre-order).

### Beat-Specific Scrub Curves
- **Direct scroll-linked motion** (cutaway `clip-path`, camera `scale`, Beat 5 curve morph): Use **linear** mapping to `p` (1:1 with finger/wheel input). Never hijack native scroll velocity or add heavy inertia that makes the page feel sluggish.
- **Discrete threshold cues** (copy opacity, active callout badges, chapter nav highlight): Trigger with CSS transitions (`260ms cubic-bezier(0.22, 1, 0.36, 1)`) when crossing the range threshold so fast flingers don't get stuck mid-fade.

---

## 4. Chapter Navigation & Orientation Cues

Users need to know where they are in a 7-viewport section and be able to jump or exit at will.

1. **Persistent Chapter Rail (Desktop)**:
   - Pinned along the left margin or bottom-left of the sticky stage (`z-index: 20`).
   - Displays numeric counter (`03 / 05`), short chapter labels (`Cabinet`, `Waveguide`, `Woofers`, `Rear I/O`, `Calibration`), and a thin continuous progress track filling proportionally to `p` inside the active segment.
2. **Jump-to-Dwell Target (Not `p = 0.00`)**:
   - Clicking chapter `N` scrolls smoothly (`behavior: 'smooth'`, or `'auto'` under reduced motion) to `beat[N].top + (0.28 * beat[N].height)`—landing **directly inside the Dwell plateau** with the visual settled and copy at 100% opacity, never mid-transition.
3. **Active-State Hysteresis**:
   - Update `aria-current="step"` and the active chapter indicator when `p >= 0.15` scrolling down, and `p <= 0.85` scrolling up, preventing flicker if a user pauses on a beat boundary.
4. **Initial Scroll Cue**:
   - On Beat 1 only, show a subtle `"Scroll to explore"` cue at the bottom of the stage. Permanently fade it out once global progress `P > 0.04` (do not reappear on scroll-up).
5. **Accessibility & Escape Hatch**:
   - Include a visually hidden (focus-visible) **"Skip showcase to specifications"** link at the top of `.m4-showcase` for keyboard and screen-reader users.
   - Support `Tab` + `Enter`/`Space` on chapter links; update an `aria-live="polite"` visually-hidden status region only on chapter jump clicks (never on every scroll tick).

---

## 5. Mobile & Tablet Adaptation

Desktop split-screen scrollytelling breaks on phones (crushed speaker renders, tedious thumb-scrolling, and iOS dynamic toolbar height jumps).

### Breakpoints
- **Tablet (`768px – 1023px`)**: Use a stacked layout with a top sticky stage (`48svh`) and single-column narrative below, or keep the 2-column split (`55% / 45%`) only when `(min-width: 900px) and (orientation: landscape)`.
- **Mobile (`< 768px`)**: Switch from continuous scroll-scrubbing to a **Compact Sticky Top Stage + Discrete Step Crossfade**:
  - **Top Sticky Stage**: `position: sticky; top: var(--mobile-nav-h, 56px); height: clamp(260px, 42svh, 380px);` full-bleed dark/neutral backdrop with a subtle bottom gradient scrim separating it from scrolling copy.
  - **Compact Chapter Bar**: A horizontally scrollable pill bar (`01 Cabinet · 02 Waveguide · …`) pinned immediately below the sticky stage (or overlaid at its bottom edge, `40px` tall) with tap-to-jump.
  - **Reduced Beat Runways**: Drop each beat to `auto` height (`min-height: 55svh`, padding `48px 20px`), cutting total scroll length from `710svh` down to **`~320–360svh`**.
  - **Discrete State Trigger (No Frame Scrubbing)**: Use `IntersectionObserver` (`rootMargin: '-45% 0px -45% 0px'`) on each `.m4-beat` to crossfade (`300ms ease-out`) the sticky stage to that beat's keyframe still + SVG overlay.
  - **Beat 5 Mobile Interaction**: Because continuous scroll-scrubbing is disabled on mobile, render a segmented **`Raw Room` / `Calibrated`** toggle button directly under the Beat 5 readout graph so readers can inspect the before/after curve at their own pace.
  - **Mobile Asset Crops**: Serve dedicated `4:3` or `1:1` cropped AVIF/WebP renders (`srcset`) so the speaker fills the `42svh` stage instead of shrinking to a tiny `16:9` letterbox. Eager-load Beat 1 (`fetchpriority="high"`); lazy-load Beats 2–5.

---

## 6. Reduced Motion (`prefers-reduced-motion: reduce`)

Honor reduced motion via **both CSS and JS** so there is no flash of pinned layout.

- **Layout Collapse**: `@media (prefers-reduced-motion: reduce)` immediately disables `.m4-stage-sticky`, hides `.m4-stage-col`, and reveals each beat's inline `<figure class="m4-beat-media">` inside `.m4-beats-col`.
- **Visual State**: Each of the 5 beats renders as a standard, full-opacity 2-column (desktop) or stacked (mobile) editorial feature block showing its **settled Dwell state**:
  - Beat 1: Cabinet with static dimension callouts.
  - Beat 2: Waveguide with static dispersion contour overlay.
  - Beat 3: Completed dual-woofer cutaway with static callout pins.
  - Beat 4: Rear I/O panel with labeled ports.
  - Beat 5: Room-calibration graph showing both curves simultaneously (dashed `Raw`, solid `Calibrated`) plus an accessible `Raw / Calibrated / Compare` toggle.
- **Navigation**: The chapter nav remains sticky at the top as a standard anchor bar using instant jumps (`scroll-behavior: auto`).
- **Runtime Guard**: JS checks `window.matchMedia('(prefers-reduced-motion: reduce)')` before attaching scroll listeners and subscribes to `change` events so toggling the OS setting mid-session cleanly tears down scroll handlers and restores the static layout.

---

## 7. No-JS & Asset-Failure Fallback

Follow strict **progressive enhancement**: the server-rendered HTML + base CSS must deliver the complete 5-beat product story before a single byte of JS runs.

1. **Default State (No `.is-scrolly-ready` class)**:
   - `.m4-stage-col` is `display: none`.
   - Each `.m4-beat` has `height: auto`, `opacity: 1`, and displays its own `<figure class="m4-beat-media">` containing a standard `<picture>` + inline SVG annotation overlay.
   - Chapter nav `<a href="#beat-N">` links work via native browser hash navigation with `scroll-margin-top: calc(var(--site-nav-h) + 24px)`.
2. **Enhancement Handshake**:
   - Only after JS loads, confirms `!prefersReducedMotion`, and verifies the Beat 1 stage asset is decoded (`img.decode()`), JS adds `.is-scrolly-ready` to `.m4-showcase`.
   - `.is-scrolly-ready` activates the sticky stage column, hides the per-beat inline `<figure>` duplicates (keeping their `alt` text or `aria-describedby` accessible), and applies the `svh` runway heights.
3. **Failure Modes Covered**:
   - **JS blocked / bundle 500 / runtime error**: `.is-scrolly-ready` is never added → user sees a fast, complete 5-section vertical showcase with zero blank canvases, zero `opacity: 0` text traps, and zero empty `710svh` scroll voids.
   - **Slow network / single asset failure**: If a beat's enhanced cutaway/sequence asset fails to load, the stage falls back to rendering that beat's base `<picture>` still from the DOM rather than stalling or showing a broken frame.

---

## 8. Engineering & Design Handoff Checklist

- **Design deliverables needed**:
  - 5 desktop (`16:9` or `4:3`, `2x` up to `2400px` wide) and 5 mobile (`4:3` or `1:1`, `1200px` wide) AVIF/WebP hero stills aligned to identical camera registration points for Beats 1–3.
  - Separate transparent-background or aligned layer for Beat 3 front baffle (to cleanly `clip-path` peel into the dual-woofer cutaway).
  - Clean inline SVGs (normalized `viewBox="0 0 1000 750"`) for Beat 1 dimensions, Beat 2 dispersion arcs, Beat 3/4 callout pins, and Beat 5 calibration curves.
- **Performance budgets**:
  - Beat 1 hero image `< 120 KB` AVIF, preloaded (`<link rel="preload" as="image">`).
  - Total showcase visual payload `< 1.2 MB` desktop / `< 550 KB` mobile.
  - Scroll handler locked to `requestAnimationFrame` with passive listeners (`{ passive: true }`), zero forced reflows inside the scroll callback, and `60fps` sustained on mid-tier hardware.
