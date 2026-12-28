Here is the implementation and pacing spec for the Bracken Audio Model M4 5-beat scrollytelling showcase.

---

## 1. Motion Driver & Rendering Architecture

- **Driver choice:** Native OS scrolling + **CSS scroll-driven animations** (`view-timeline-name`, `timeline-scope`, `animation-range`) inside `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)`.
  - **No scroll-jacking:** Never call `preventDefault()` on `wheel` or `touchmove`, and do not ship virtual smooth-scroll/lerp libraries. Trackpad momentum, scrollbar dragging, `Space`/`PageDown`, and `Ctrl+F` must remain native.
  - **Compositor-only properties:** Animate `transform` and `opacity` (and composited `clip-path` for the woofer cutaway mask) only. Never animate `width`, `height`, `top`, or `left`, and never read `getBoundingClientRect()` inside a `scroll` listener.
- **Visual medium:** Default to **5 layered high-res WebP stills + crisp SVG overlays** (waveguide dispersion arcs, I/O port callouts, calibration response curve) stacked inside the sticky stage.
  - *Only if Beats 1→4 require a continuous 3D chassis spin:* use a **WebP `<canvas>` frame sequence** (~48–60 frames, sized to stage width, poster `<img>` painted immediately, DPR capped at `1.5–2`, stepping down to the 5 stills on mobile and `saveData`). Do **not** scrub a standard long-GOP H.264 MP4 via `video.currentTime`.
- **Minimal JS role:** One `IntersectionObserver` to update `aria-current="step"` on the chapter nav (and optional live-region step announcement). No scroll runtime required.

---

## 2. Sticky Stage Layout (Desktop `>= 1024px`)

Use a two-column CSS Grid pairing a scrolling narrative column with one sticky visual stage:

```css
/* Ancestors of the showcase MUST NOT set overflow: hidden | auto | scroll */
.page-shell {
  overflow-x: clip;
}

.m4-showcase {
  display: grid;
  grid-template-columns: minmax(20rem, 42ch) minmax(0, 1fr);
  gap: clamp(2rem, 4vw, 4rem);
  align-items: start; /* Required: prevents stage from stretching to track height */
  timeline-scope: --beat-1, --beat-2, --beat-3, --beat-4, --beat-5;
}

.m4-stage {
  position: sticky;
  top: 4.5rem; /* Fixed header (~3.5rem) + 1rem clearance */
  height: calc(100vh - 5.5rem);  /* Fallback */
  height: calc(100svh - 5.5rem); /* Stable small viewport height; avoids toolbar jump */
  display: grid;
  place-items: center;
  overflow: clip;
}

.m4-stage-layer {
  position: absolute;
  inset: 0;
  /* Base state is visible; scroll opacity/transform rules live inside @supports */
}
```

- **One focal change per beat:** Keep the M4's physical scale and anchor center consistent across Beats 1–3 so the cutaway and waveguide overlays feel grounded on the same object, then cross-fade cleanly to the rear panel (Beat 4) and overlay the calibration readout (Beat 5).
- **Sticky hygiene checklist:**
  - Verify zero `overflow: hidden` ancestors between `<body>` and `.m4-stage` (use `overflow-x: clip`).
  - Use `100svh` (not `100dvh`) for the pinned stage so browser chrome changes never shift stage height mid-beat.

---

## 3. Scroll Runway Sizing per Beat (Desktop)

Total desktop showcase runway: **~495 `svh`** (~5 viewport heights), keeping the pinned sequence inside the 70–120 `svh`/beat sweet spot before releasing cleanly back into normal document flow.

| Beat | Anchor ID | Focal Visual Change | Desktop Runway | Pacing Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **1. Acoustic cabinet profile** | `#beat-cabinet` | Full front/three-quarter M4 chassis; chamfered baffle and cabinet dimension lines fade in | **85 `svh`** | Establishing shot with concise opener copy; fast enough to avoid dead scroll on entry. |
| **2. Waveguide dispersion** | `#beat-waveguide` | Chassis dims slightly; SVG horizontal/vertical dispersion arcs radiate from tweeter waveguide | **100 `svh`** | Needs dwell time to read dispersion specs and inspect the off-axis pattern. |
| **3. Dual-woofer cutaway** | `#beat-woofers` | Front baffle peels/masks open to expose dual woofers, ports, and internal bracing | **115 `svh`** | Highest visual and technical density; longest dwell so readers can examine internal geometry. |
| **4. Rear I/O panel** | `#beat-io` | Cross-fade to rear panel; callout pins highlight balanced XLR/TRS, AES/EBU, and boundary switches | **100 `svh`** | Multiple discrete hardware callouts require a steady hold while reading. |
| **5. Room-calibration readout** | `#beat-calibration` | Subtle cabinet backdrop + crisp before/after frequency-response curve overlay & DSP summary | **95 `svh`** | Clear visual payoff and clean release into the next static page section (specs/pre-order). |

---

## 4. Progress Ranges per Beat (Entry, Dwell, Exit)

Map each beat's normalized scroll progress (`0.00` to `1.00`) into three bands so visuals settle while the reader reads instead of drifting continuously:

| Band | Normalized Progress | CSS `animation-range` (on beat's `view-timeline`) | Visual Behavior |
| :--- | :--- | :--- | :--- |
| **Entry** | `0.00 – 0.20` | `entry 0% cover 20%` (or keyframe `0%–20%` across `cover 0% cover 100%`) | Transition into the beat's visual state (`opacity` cross-fade, subtle `translateY(12px) -> 0`, or cutaway mask reveal). |
| **Dwell** | `0.20 – 0.80` | Keyframe plateau `20%–80%` | **Hold steady.** Target layer sits at `opacity: 1; transform: none;` so readers inspect callouts without hunting for an exact scroll pixel. |
| **Exit** | `0.80 – 1.00` | Keyframe `80%–100%` | Dim callouts and hand off cleanly to the next beat. *(Beat 5 holds its final state through `1.00` as the stage unpins naturally.)* |

Example CSS wiring for Beat 3 (`#beat-woofers`) driving `.layer-woofers` in the sibling sticky stage:

```css
#beat-woofers {
  min-block-size: 115svh;
  scroll-margin-top: 5.5rem;
  view-timeline-name: --beat-3;
  view-timeline-axis: block;
}

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .layer-woofers {
      animation: beat-state linear both;
      animation-timeline: --beat-3;
      animation-range: cover 0% cover 100%;
    }
  }
}

@keyframes beat-state {
  0%   { opacity: 0; transform: translateY(1rem); }
  20%  { opacity: 1; transform: translateY(0); }
  80%  { opacity: 1; transform: translateY(0); }
  100% { opacity: 0; transform: translateY(-0.5rem); }
}
```

*(Note: Beat 1 starts at `opacity: 1` at `0%` so the initial poster frame is never blank; Beat 5 stays at `opacity: 1` at `100%`.)*

---

## 5. Chapter Navigation & Orientation Cues

- **Chapter rail:** Place a compact, clickable `<nav aria-label="Model M4 showcase chapters">` pinned inside the top or bottom edge of `.m4-stage` (desktop) with 5 anchor links:
  - `01 Cabinet` (`#beat-cabinet`)
  - `02 Waveguide` (`#beat-waveguide`)
  - `03 Woofers` (`#beat-woofers`)
  - `04 Rear I/O` (`#beat-io`)
  - `05 Calibration` (`#beat-calibration`)
- **Active state & progress:**
  - Use a lightweight `IntersectionObserver` (`rootMargin: "-40% 0px -40% 0px"`) to toggle `aria-current="step"` on the active chapter link.
  - Pair it with a 2–3px hairline progress bar driven by `transform: scaleX()` on a CSS scroll timeline (no `width` animation).
- **Anchor clearance:** Set `scroll-margin-top: 5.5rem` on all five `#beat-*` elements so clicking a chapter link, following a deep URL hash, or using `Ctrl+F` never tucks a beat heading under the fixed header.
- **Find-in-page & keyboard parity:** Keep all 5 narrative beats in normal document flow at full layout height (never `display: none` or virtualized) so `Ctrl+F`, `Tab`, `Space`/`PageDown`, and screen readers reach every sentence.
- **Pointer hygiene:** If desktop callout pins highlight on hover, gate hover/pointer effects inside `@media (hover: hover) and (pointer: fine)` and never tilt text or move clickable links under the cursor.

---

## 6. Mobile Adaptation (`< 1024px`)

- **Phones (`<= 767px`) — Unpin into a stacked storyboard (recommended):**
  - Drop `position: sticky` and the 495 `svh` runway completely (`min-block-size: auto`).
  - Render each beat as a normal vertical block: responsive keyframe still (with SVG callouts baked or overlaid cleanly) directly above its heading and narrative copy.
  - Why: eliminates thumb-scroll fatigue, prevents `100vh` toolbar jitter, avoids text covering the speaker on 390px viewports, and keeps mobile Safari memory flat.
- **Tablets / narrow laptops (`768px – 1023px`):**
  - Either use the stacked layout above, or pin a compact top stage capped at `height: 38vh; height: 38svh;` with shortened runways (**55–70 `svh`** per beat) and opaque, high-contrast (`>= 4.5:1`) narrative cards with clear vertical spacing so prose never collides with the speaker visual.
- **Asset sizing:** Serve `<picture>`/`srcset` WebP stills capped at `<= 720px` wide on phones; skip any desktop `<canvas>` frame preloading on mobile or when `navigator.connection?.saveData` is true.

---

## 7. Reduced Motion & No-JS Fallbacks

### Under `@media (prefers-reduced-motion: reduce)` (WCAG 2.3.3)
Scroll-linked motion is **not** exempt under WCAG 2.3.3 just because the user drives it with scroll. When `prefers-reduced-motion: reduce` matches:
- **Disable all scroll-scrubbed animations** (the `@media (prefers-reduced-motion: no-preference)` guard keeps `animation-timeline` off automatically) and hide the animated progress bar.
- **Collapse tall runways:** Reset `.beat { min-block-size: auto; padding-block: 2.5rem; }` and unpin `.m4-stage` into the same clean stacked layout used on phones—each beat shows its paired M4 still inline with its prose so readers scan straight through without empty scroll spacers or spatial movement.
- *(Alternative if keeping a single desktop stage is strongly preferred:)* Keep the stage static and turn the 01–05 chapter rail + Previous/Next buttons into instant/short cross-fade state switches with zero scroll travel.

### When JavaScript Fails to Load (No-JS / Progressive Enhancement)
- **Zero blank-content traps:** Base CSS keeps all 5 narrative beats at `opacity: 1; transform: none;`. Never hide beats waiting for an `IntersectionObserver` reveal class.
- **Visuals remain visible:** Because each beat's keyframe still is present in base HTML (shown inline on mobile, reduced-motion, and non-supporting browsers, or driven by pure CSS `view()` on supporting browsers), the full 5-beat story renders with zero JS. If a `<canvas>` sequence is used for desktop enhancement, render the Beat 1 poster `<img>` and per-beat fallback stills in HTML and only swap in `<canvas>` after JS initializes.
- **Navigation still works:** Chapter `<a href="#beat-...">` links jump natively via URL fragments with `scroll-margin-top` clearance. The only graceful degradation without JS is that `aria-current="step"` does not dynamically highlight as the user scrolls.

---

**Assumptions:**
1. The launch page targets evergreen browsers with progressive enhancement (Chromium, Safari, Firefox supporting CSS `view()`/`timeline-scope`, falling back cleanly to stacked stills where unsupported).
2. A fixed site header of ~`3.5rem` (`56px`) sits above the showcase; adjust the `top: 4.5rem`, `calc(100svh - 5.5rem)`, and `scroll-margin-top: 5.5rem` values to match your actual header height plus `1rem`.
