# Bracken Audio Model M4 — 5-Beat Scrollytelling Spec

## 1. Architecture & Motion Driver

Use **native scrolling** with **CSS scroll-driven animations** (`view-timeline-name` + `timeline-scope` + `animation-range`) as the primary driver for layered stills and SVG overlays, keeping animations strictly on the compositor (`transform`, `opacity`, composited `clip-path`).

- **No scroll-jacking:** Never call `preventDefault()` on `wheel` or `touchmove`, and do not add virtual smooth-scroll/lerp libraries. Native trackpad inertia, scrollbar dragging, `Space`/`PageDown`, and `Ctrl+F` must remain untouched.
- **Media choice:**
  - **Default (recommended):** Layered high-res WebP stills + crisp inline SVG overlays (waveguide dispersion arcs, cutaway mask, I/O port callouts, room-calibration EQ curve) cross-faded and transformed via CSS `view()` timelines. Zero scroll-listener overhead and zero memory spikes.
  - **Only if Beat 1 → Beat 4 requires a continuous 3D cabinet rotation:** Use a `<canvas>` WebP frame sequence (30–60 frames, sized to container, DPR capped at `1.5–2`, frame 0 rendered immediately as an `<img>` poster, mobile stepped down to 5 keyframe stills). Do **not** scrub a standard long-GOP H.264 MP4 via `video.currentTime` (backward/random seeks stall).
- **Minimal JS scope:** Use `IntersectionObserver` solely for progressive enhancements CSS cannot express (updating `aria-current="location"` on the chapter nav, or driving `<canvas>` frame draws if used). Never read `getBoundingClientRect()` inside `scroll` handlers; cache geometry via debounced `ResizeObserver`.

---

## 2. Sticky Stage Layout & CSS Hygiene

Pair one sticky visual frame (`.m4-stage`) with a scrolling narrative column (`.m4-track`) inside a shared wrapper (`.m4-showcase`).

```css
/* Page & section wrappers: NEVER overflow: hidden/auto/scroll above sticky */
.page-shell,
.m4-showcase {
  overflow-x: clip;
}

.m4-showcase {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: clamp(1.5rem, 3vw, 3.5rem);
  align-items: start; /* Critical: prevents stage from stretching to full track height */

  /* Hoist beat timelines so sibling stage layers can read them */
  timeline-scope: --beat-1, --beat-2, --beat-3, --beat-4, --beat-5;
}

.m4-stage {
  position: sticky;
  top: calc(var(--header-h, 4rem) + 0.75rem);
  height: calc(100vh - 5.5rem);   /* fallback */
  height: calc(100svh - 5.5rem);  /* stable small viewport: no toolbar-collapse jump */
  max-block-size: 48rem;
  display: grid;
  place-items: center;
}

.m4-stage > * {
  grid-area: 1 / 1; /* Stack visual layers cleanly */
}
```

- **One focal change per beat:** Keep the cabinet anchored in the same visual coordinate system across beats so each step alters one legible variable rather than jumping scale, background, and framing at once.
- **No `opacity: 0` trap in base CSS:** All 5 narrative beats remain `opacity: 1; transform: none;` in base CSS so content is always readable if styles degrade or scripts fail.

---

## 3. Scroll Runway Sizing Per Beat (Desktop)

Keep the 5-beat pinned sequence to **~480 `svh` total** (within the 70–120 `svh`/beat sweet spot), then exit cleanly back into normal document flow (specs table, pricing, buy CTA—all static).

| Beat | Anchor ID | Single Focal Visual Change | Copy Density | Desktop Runway |
|---|---|---|---|---|
| **1. Acoustic cabinet profile** | `#beat-1` | Full M4 silhouette settles into frame; chamfered baffle & braced enclosure callouts highlight | Short intro + 2–3 key specs | **80 `svh`** |
| **2. Waveguide dispersion** | `#beat-2` | Tweeter waveguide isolates; SVG off-axis dispersion contours (horizontal/vertical lobes) draw in | Medium explanation + dispersion angle | **95 `svh`** |
| **3. Dual-woofer cutaway** | `#beat-3` | Front baffle masks/peels away (`clip-path`/`opacity`) to reveal dual-woofer motors & internal damping | Densest mechanical detail | **110 `svh`** |
| **4. Rear I/O panel** | `#beat-4` | Transition to rear chassis view; balanced XLR/TRS, AES/EBU, and DIP/boundary switches illuminate | Medium port/control breakdown | **95 `svh`** |
| **5. Room-calibration readout** | `#beat-5` | Calibration UI/frequency-response overlay snaps in (raw room curve → corrected flat response) | Medium summary + handoff to specs | **100 `svh`** |

- Give each `.m4-beat` `min-block-size` equal to its runway (e.g., `min-block-size: 95svh;`) and vertically center or top-pad its copy block so the active text sits comfortably in the middle third of the viewport during dwell.

---

## 4. Progress Ranges (Entry, Dwell, Exit)

Map each beat's normalized scroll progress (`0.00 → 1.00`) into three bands so visuals settle while the reader reads instead of drifting continuously:

- **Entry (`0.00 – 0.20`):** Incoming layer transitions into place (`opacity` + subtle `transform` / `clip-path`).
- **Dwell (`0.20 – 0.80`):** Visual holds steady (or subtle micro-emphasis only) while the reader inspects the hardware detail and reads the beat copy.
- **Exit (`0.80 – 1.00`):** Outgoing layer hands off cleanly to the next beat.
  - **Beat 1 exception:** Starts already settled at `0.00` (no blank stage on arrival) and exits at `0.80 – 1.00`.
  - **Beat 5 exception:** Enters at `0.00 – 0.20` and holds steady through `1.00` so the final calibration readout remains visible as the showcase unpins into the specs section.

```css
.m4-beat[data-beat="2"] {
  view-timeline-name: --beat-2;
  view-timeline-axis: block;
}

/* Progressive enhancement only */
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .m4-layer[data-beat="2"] {
      animation: beat-2-lifecycle linear both;
      animation-timeline: --beat-2;
      animation-range: entry 0% exit 100%;
    }
  }
}

@keyframes beat-2-lifecycle {
  0%   { opacity: 0; transform: translateY(1rem) scale(0.98); }
  20%  { opacity: 1; transform: translateY(0) scale(1); }      /* Entry ends */
  80%  { opacity: 1; transform: translateY(0) scale(1); }      /* Dwell ends */
  100% { opacity: 0; transform: translateY(-0.75rem) scale(1); } /* Exit ends */
}
```

---

## 5. Chapter Navigation & Orientation Cues

Keep readers oriented inside the 480 `svh` showcase and let them jump directly to any beat:

- **Chapter rail:** Place a compact, sticky `<nav aria-label="Model M4 features">` along the stage edge or inside the sticky sub-header with 5 clickable anchor links (`#beat-1` through `#beat-5`): `01 Cabinet`, `02 Waveguide`, `03 Woofers`, `04 Rear I/O`, `05 Calibration`.
- **Progress indicator:** Add a thin linear progress bar bound to the showcase's scroll timeline using `transform: scaleX()` (never animating `width`), scoped inside `@supports (animation-timeline: scroll())` and `prefers-reduced-motion: no-preference`.
- **Active state:** Update `aria-current="location"` on the active chapter link via `IntersectionObserver` (`rootMargin: "-40% 0px -40% 0px"`).
- **Anchor offset clearance:** Apply `scroll-margin-top` to every beat target so hash jumps never tuck headings behind the fixed site header:
  ```css
  .m4-beat {
    scroll-margin-top: calc(var(--header-h, 4rem) + 1rem);
  }
  ```
- **DOM & keyboard parity:** Keep all 5 beat headings and paragraphs in normal document order at full layout height (no `display: none` panels or virtualized text) so `Ctrl+F`, keyboard scrolling, and screen readers traverse every word without friction.

---

## 6. Mobile Adaptation (`< 768px`)

A ~480 `svh` desktop runway feels endless under thumb scrolling, and side-by-side columns collapse poorly at 390 px.

- **Recommended default — Unpin into stacked beats:**
  - Below `768px`, switch `.m4-showcase` to a single column, remove `position: sticky`, and reset beat runways to `min-block-size: auto`.
  - Render each beat's dedicated keyframe still + SVG overlay directly above its copy (e.g., via `<figure>` inside each `.m4-beat`, shown on mobile and hidden on desktop where `.m4-stage` is active, or vice versa).
  - Keep the chapter nav as a horizontally scrollable pill strip (`overflow-x: auto`) with `scroll-margin-top` preserved.
- **Alternative (only if sticky is required on mobile):**
  - Pin `.m4-stage` as a compact top band (`height: 36svh`), shorten runways to **55–75 `svh`** per beat, and place scrolling beat cards on opaque high-contrast surfaces (`>= 4.5:1` contrast) with generous spacing so text never collides with hardware graphics.
  - Still step down any `<canvas>` sequence to 5 static WebP stills on mobile or when `navigator.connection?.saveData` is true.
- **Pointer-effect hygiene:** If desktop adds subtle hover callout highlights or a rear-panel port inspector, gate all pointer effects inside `@media (hover: hover) and (pointer: fine)` and keep them off body copy and clickable controls.

---

## 7. Reduced Motion & No-JS Fallbacks

### `prefers-reduced-motion: reduce` (WCAG 2.3.3)
Scroll-triggered movement is **not** exempt from WCAG 2.3.3 because large scroll-scrubbed shifts and cutaways can trigger vestibular discomfort.

- **Disable all scroll-scrubbed travel, transforms, and continuous animations** (already excluded by wrapping `@supports` animations in `@media (prefers-reduced-motion: no-preference)`).
- **Collapse pinned runways:** Set `.m4-stage { display: none; }` (or unpin) and `.m4-beat { min-block-size: auto; }`, displaying each beat's static keyframe visual inline above its text—matching the clean mobile stacked layout—so readers move straight through all 5 beats with zero empty scroll spacers and zero motion.
- Keep the 5 chapter anchor links functional for instant jumping.

### JavaScript Fails to Load or Is Disabled
- **Full content visibility:** Because base HTML/CSS never hides beats at `opacity: 0` and keeps all 5 beats in normal document order, every headline, spec, and explanation renders immediately.
- **Visuals still work:**
  - In evergreen browsers supporting CSS scroll-driven animations, the sticky stage transitions and progress bar still run natively with **zero JavaScript**.
  - In older browsers without `animation-timeline: view()` support, the `@supports` block is skipped; pair `.m4-stage` fallback rules with inline beat figures (`@supports not (animation-timeline: view())` falls back to the stacked layout with each beat's keyframe image visible) so no reader is stuck staring at only Beat 1's image.
- **Navigation still works:** Standard `<a href="#beat-N">` links with CSS `scroll-margin-top` jump directly to each beat; only the live `aria-current` highlight gracefully omits itself.

---

**Assumptions:**
1. The target audience uses evergreen browsers with progressive enhancement, and the hardware artwork can be authored as aligned layered WebP stills + inline SVG overlays (avoiding a heavy 3D frame sequence unless required).
2. A fixed site header (~`4rem` tall) sits above the page; adjust `--header-h` to match the actual production nav height.
