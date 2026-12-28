# Bracken Audio Model M4 — 5-Beat Scrollytelling Spec

## 1. Motion Driver & Rendering Architecture

- **Native scroll only:** Do not intercept `wheel` or `touchmove` (`preventDefault()`) or add virtual smooth scrolling/lerp inertia. Preserve trackpad momentum, scrollbar dragging, `Space`/`PageDown`, and `Ctrl+F`.
- **Primary driver (recommended): Layered stills + SVG overlays driven by CSS scroll-driven animations** (`view-timeline-name`, `timeline-scope`, `animation-range`), guarded by `@supports (animation-timeline: view())` and `@media (prefers-reduced-motion: no-preference)`. Animate `transform`, `opacity`, and composited `clip-path` only.
- **If Beat 1 → Beat 4 requires a continuous 3D hardware rotation:** Use a compressed **WebP/JPEG `<canvas>` frame sequence** (not a standard long-GOP MP4 scrubbed via `video.currentTime`, which stalls on reverse/random seeks).
  - **Budget:** 45–75 frames at container size (max `1280×720` desktop; `<= 720px` wide or 5 static keyframe stills on mobile / `saveData`). Cap `devicePixelRatio` at `1.5–2`. Paint Frame 0 immediately via a standard `<img>` poster so FCP never waits on the sequence.
  - **Main-thread hygiene:** Cache section offsets via debounced `ResizeObserver`—never call `getBoundingClientRect()` inside `scroll` handlers. Use `{ passive: true }` listeners if JS drives canvas frames.
- **Lightweight JS scope:** Use `IntersectionObserver` only to sync `aria-current="step"` on the chapter nav (and canvas frame scrubbing if 3D rotation is used).

---

## 2. Sticky Stage Layout (Desktop `>= 768px`)

Separate the **sticky visual stage** from the **scrolling narrative track** in a two-column CSS Grid:

- **Grid split:** `grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr)` (stage left, narrative right; or reversed) with `align-items: start` on the grid container so the stage does not stretch to the full track height.
- **Stage sizing & clearance:** Lock the sticky container to stable small viewport units so browser chrome changes never shift layout mid-beat:
  ```css
  .m4-showcase {
    display: grid;
    grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
    align-items: start;
    gap: 2.5rem;
    timeline-scope: --beat-1, --beat-2, --beat-3, --beat-4, --beat-5;
  }

  .m4-stage {
    position: sticky;
    top: 4.5rem; /* fixed header height + breathing room */
    height: calc(100vh - 5.5rem); /* fallback */
    height: calc(100svh - 5.5rem);
  }
  ```
- **Sticky ancestor rule:** Never put `overflow: hidden`, `overflow: auto`, or `overflow: scroll` on any ancestor of `.m4-stage`. Use `overflow-x: clip` on page wrappers to prevent horizontal scrollbars without breaking `position: sticky`.
- **Pointer/parallax hygiene:** If adding subtle hover inspect on desktop, gate strictly inside `@media (hover: hover) and (pointer: fine)`, keep it off prose and clickable controls, and never tilt text blocks.

---

## 3. Scroll Runway Sizing & Beat Progress Ranges

Total desktop runway: **475 `svh`** across 5 beats (fits cleanly within the 3–6 beat window before returning to normal document flow). Each beat alters **one primary visual variable** and maps normalized beat progress (`0.00–1.00`) into three bands:
- **Entry (`0.00–0.20`):** Visual transitions into the beat's target state.
- **Dwell (`0.20–0.80`):** Visual holds steady (or subtle micro-drift only) while the reader reads the copy and inspects details.
- **Exit (`0.80–1.00`):** Visual hands off cleanly to the next beat.

| Beat | Anchor ID | Desktop Runway | One Focal Change | Entry (`0.00–0.20`) | Dwell (`0.20–0.80`) | Exit (`0.80–1.00`) |
|---|---|---|---|---|---|---|
| **1. Acoustic cabinet profile** | `#beat-cabinet` | **85 `svh`** | Front-3/4 silhouette & baffle geometry | Cabinet fades/scales into resting framing (`translateY(1rem)` → `0`) | Silhouette holds steady; chamfer & baffle dimension callouts visible | Callouts fade (`opacity: 1 → 0`); camera/frame preps for tweeter focus |
| **2. Waveguide dispersion** | `#beat-waveguide` | **95 `svh`** | SVG dispersion contours over tweeter | Crop/scale settles on tweeter; horizontal/vertical SVG dispersion arcs reveal | Dispersion pattern holds steady while reader reads off-axis specs | Dispersion arcs fade out; cabinet framing widens back to full height |
| **3. Dual-woofer cutaway** | `#beat-woofers` | **110 `svh`** | Front baffle peel revealing dual drivers | Cutaway mask (`clip-path`) wipes across front baffle to expose cones & bracing | Cutaway holds open; internal bracing and dual-woofer excursion labels stay fixed | Cutaway mask closes or dissolves into rear turn |
| **4. Rear I/O panel** | `#beat-rear-io` | **95 `svh`** | Rear chassis view with port/switch highlights | Rear plate layer cross-fades/rotates in; XLR, TRS, DIP switches, and power port appear | Rear panel holds steady; active connector group highlights cleanly | Port labels fade; stage dims slightly to frame calibration UI |
| **5. Room-calibration readout** | `#beat-calibration` | **90 `svh`** | Before/after frequency-response overlay | Calibration graph SVG overlays stage; "uncorrected" curve draws in | "Corrected" flat response curve settles and holds beside room-EQ copy | Section releases cleanly from sticky pin into next normal-flow band (specs/CTA) |

### CSS Timeline Wiring Pattern

```css
.m4-beat {
  min-block-size: 95svh; /* overridden per beat from table above */
  scroll-margin-top: 5rem; /* header height + 1rem */
}

#beat-cabinet     { min-block-size: 85svh;  view-timeline-name: --beat-1; view-timeline-axis: block; }
#beat-waveguide   { min-block-size: 95svh;  view-timeline-name: --beat-2; view-timeline-axis: block; }
#beat-woofers     { min-block-size: 110svh; view-timeline-name: --beat-3; view-timeline-axis: block; }
#beat-rear-io     { min-block-size: 95svh;  view-timeline-name: --beat-4; view-timeline-axis: block; }
#beat-calibration { min-block-size: 90svh;  view-timeline-name: --beat-5; view-timeline-axis: block; }

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .stage-layer--waveguide {
      animation: beat-window linear both;
      animation-timeline: --beat-2;
      animation-range: entry 0% exit 100%;
    }
  }
}

/* Maps 0–20% entry, 20–80% dwell, 80–100% exit */
@keyframes beat-window {
  0%   { opacity: 0; transform: translateY(1rem); }
  20%  { opacity: 1; transform: translateY(0); }
  80%  { opacity: 1; transform: translateY(0); }
  100% { opacity: 0; transform: translateY(-0.5rem); }
}
```

---

## 4. Chapter Navigation & Orientation Cues

- **Sticky chapter rail:** Render a compact `<nav aria-label="Model M4 showcase chapters">` inside or alongside the stage with 5 real anchor links (`<a href="#beat-cabinet">01 Cabinet</a>` … `<a href="#beat-calibration">05 Calibration</a>`).
- **Active state:** Use `IntersectionObserver` (`rootMargin: '-35% 0px -35% 0px'`) to toggle `aria-current="step"` on the active chapter link.
- **Section progress bar:** Attach a thin progress bar (`block-size: 3px`) to the showcase wrapper using `transform: scaleX()` (never `width`) driven by `animation-timeline: scroll()` inside `@supports` + `prefers-reduced-motion: no-preference`.
- **Anchor clearance & searchability:**
  - Set `scroll-margin-top` on every `#beat-*` equal to the fixed header height plus `1rem` (e.g., `5rem`) so chapter jumps never tuck headings under fixed chrome.
  - Keep all 5 beats in the DOM at full layout height (never `display: none` or virtualized) so `Ctrl+F`, keyboard scrolling, and screen readers reach every sentence.

---

## 5. Mobile Adaptation (`< 768px`)

- **Default: Unpin into a stacked sequence.** Remove `position: sticky` and tall `svh` runways (`min-block-size: auto`). Render each beat as a normal vertical block pairing its dedicated keyframe still (`<picture>` WebP/JPEG, `loading="lazy"` for beats 2–5) directly above its prose. This eliminates thumb-scroll fatigue (~475 `svh` feels endless on a 390px screen) and avoids mobile Safari memory pressure.
- **Alternative (only if pinning is required on mobile):** Compact the sticky stage to a fixed top band (`height: 36svh`, using `svh` to prevent toolbar-collapse jumps), trim beat runways to `55–70svh`, and place copy on opaque high-contrast cards (`>= 4.5:1` contrast) with generous spacing between cards. Never run a full-height `100vh` background stage with unreadable text over it.

---

## 6. Reduced Motion (`prefers-reduced-motion: reduce`)

Under **WCAG 2.3.3**, scroll-triggered motion is *not* exempt from reduced-motion preferences. When `@media (prefers-reduced-motion: reduce)` matches:

1. **Disable all scrubbed transforms, clip-path wipes, parallax, and progress bar animation.**
2. **Collapse tall runways:** Set `.m4-beat { min-block-size: auto; }` and unpin `.m4-stage` so each beat displays its own static keyframe visual inline with its prose—eliminating empty scroll spacers.
3. **Keep navigation intact:** Chapter jump links (`#beat-1`…`#beat-5`) remain functional for instant jumping; if a stepped single-stage viewer is used instead of inline stills, provide explicit **Previous / Next** buttons and chapter tabs with instant swaps or a `<= 150ms` opacity cross-fade only.

```css
@media (prefers-reduced-motion: reduce) {
  .m4-showcase { display: block; }
  .m4-stage { display: none; } /* show per-beat inline <figure> stills instead */
  .m4-beat { min-block-size: auto; margin-block-end: 3rem; }
  .m4-beat-figure { display: block; }
}
```

---

## 7. No-JS & Unsupported-Browser Resilience

- **Base HTML is fully visible:** Every beat's heading, copy, and keyframe `<figure>` start at `opacity: 1; transform: none;` in document order. Never hide beats at `opacity: 0` waiting for JS or an observer.
- **Progressive enhancement layering:**
  1. **HTML + Base CSS (No JS, no scroll-timeline):** Stacked 5-beat editorial flow where each beat renders its own static keyframe `<figure>` and prose, with working `<a href="#beat-*">` chapter links.
  2. **`@supports (animation-timeline: view())` + `prefers-reduced-motion: no-preference` + desktop width:** Hides the redundant inline beat `<figure>`s and activates the sticky stage + CSS scroll-driven layer transitions—still requiring zero JS for the animation itself.
  3. **JS enhancement (when loaded):** Adds `aria-current="step"` syncing on the chapter rail (and canvas frame scrubbing if 3D rotation is chosen). If JS fails or is blocked, the reader still gets the complete, readable, navigable 5-beat story.

---

*Assumptions:*
1. *A fixed site header of roughly `3.5–4rem` exists above the launch page (adjust `top` and `scroll-margin-top` tokens to match your exact header height).*
2. *The 5 visual states can be authored as layered high-res stills + SVG overlays (if you opt for a continuous 3D turntable across beats, apply the `<canvas>` budget in Section 1).*
