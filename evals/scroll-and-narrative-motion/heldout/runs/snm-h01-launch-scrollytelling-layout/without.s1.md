Here is the implementation and pacing spec for the **Bracken Audio Model M4** 5-beat scrollytelling showcase.

---

## 1. Sticky Stage Layout (Desktop `≥ 1024px`)

Use an **asymmetric split layout** inside a `1440px` max-width container so the speaker stays large and unoccluded while copy maintains an optimal reading measure.

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ Sticky Top Nav (--nav-h: 64px)                                           │
├────────────────────────────────────────────────────┬─────────────────────┤
│                                                    │ [01/05] Chapter Rail│
│              STICKY VISUAL STAGE                   │  ● Cabinet          │
│         (minmax(0, 1.4fr) | ~60% width)            │  ○ Waveguide        │
│                                                    │  ○ Cutaway          │
│     [Base Render + Cutaway Mask + SVG HUD]         │  ○ Rear I/O         │
│                                                    │  ○ Calibration      │
│                                                    │ ─────────────────── │
│                                                    │  SCROLLING NARRATIVE│
│                                                    │  (360–420px width)  │
│                                                    │  Beat 1…5 <article> │
└────────────────────────────────────────────────────┴─────────────────────┘
```

### Grid & Pinning Rules
- **Outer wrapper (`#m4-showcase`)**: `display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(340px, 420px); gap: clamp(32px, 4vw, 64px); align-items: start;`.
- **Sticky stage**: `position: sticky; top: var(--nav-h); height: calc(100svh - var(--nav-h)); display: grid; place-items: center;`. Constrain the inner stage frame to `max-height: 820px; width: 100%; aspect-ratio: 4 / 3;` so ultrawide monitors don't over-scale the product.
- **Ancestor overflow rule**: Never set `overflow: hidden` on `body`, `main`, or any ancestor of the sticky stage (it breaks `position: sticky`). Use `overflow-x: clip` if horizontal clipping is required.
- **Composited Layer Stack (60fps, zero layout thrash)**:
  1. **Base layer**: Pre-rendered orthographic/3/4 WebP/AVIF keyframes (`cabinet`, `front-axis`, `cutaway-internal`, `rear-io`) crossfaded via `opacity` + `transform`.
  2. **Mask layer**: CSS `clip-path` or alpha-masked cutaway reveal for Beat 3.
  3. **Vector HUD layer (inline `<svg>`)**: Dimension ticks (Beat 1), dispersion contours (Beat 2), force-canceling excursion vectors (Beat 3), port callout rings (Beat 4), and frequency-response curve (Beat 5).
- **Performance rule**: Animate only `transform`, `opacity`, `clip-path`, and `stroke-dashoffset`. Never hijack native scroll physics.

---

## 2. Scroll Runway Sizing per Beat

Total showcase runway is **`665svh` (~6,000px on a 900px-tall viewport)**—long enough for mechanical reveals to breathe, short enough to avoid scroll fatigue. Use `svh` (not `vh`) to prevent jumps when browser chrome resizes, with `clamp()` bounds for very short or 4K viewports.

| Beat | Visual Focus | Runway Height | Rationale |
| :--- | :--- | :--- | :--- |
| **1. Acoustic Cabinet Profile** | Silhouette, chamfered baffle, dimensions | `clamp(680px, 110svh, 1100px)` | Already framed on entry; needs minimal ramp-in before dwell. |
| **2. Waveguide Dispersion** | Tweeter waveguide + 120° H × 60° V lobes | `clamp(820px, 135svh, 1350px)` | Needs runway for contour arcs to expand and settle cleanly. |
| **3. Dual-Woofer Cutaway** | Enclosure peel, opposing drivers, bracing | `clamp(900px, 150svh, 1500px)` | Hero mechanical beat; longest entry peel and reading dwell. |
| **4. Rear I/O Panel** | 180° flip to rear plate + port highlights | `clamp(800px, 130svh, 1300px)` | Room for orientation flip plus staggered I/O callouts. |
| **5. Room-Calibration Readout** | Raw room curve → calibrated `±1.5 dB` EQ | `clamp(860px, 140svh, 1400px)` | Curve morph + final hold before sticky stage unpins. |

### Avoiding the "Early Unpin" Bug
Add `padding-bottom: calc(100svh - var(--nav-h))` (or absorb it into the narrative column's tail) so **Beat 5 reaches `p = 1.0` right as the sticky stage begins to unpin**. Otherwise, Beat 5 will unpin while its animation is still at ~50%.

---

## 3. Progress Ranges (Entry, Dwell, Exit)

Compute normalized **per-beat progress** $p_i \in [0, 1]$ from each beat's scroll-step wrapper:

```ts
p_i = clamp((window.scrollY - stepTop_i) / stepHeight_i, 0, 1);
```

This keeps beat pacing independent of sibling heights. Every beat follows an **Entry → Dwell → Exit** envelope where **at least 50% of the beat is Dwell** (static, crisp, fully legible for reading).

| Beat | Entry (Scrubbed) | Dwell (Held Steady) | Exit (Handoff) |
| :--- | :--- | :--- | :--- |
| **1. Cabinet Profile** | `0.00–0.15`: Subtle settle (`scale 0.96 → 1.0`), dimension ticks draw in. | `0.15–0.80`: Full profile + chamfer callouts held steady. | `0.80–1.00`: Dimension ticks fade out; subtle zoom toward tweeter axis. |
| **2. Waveguide Dispersion** | `0.00–0.25`: Front axis locks; dispersion contour rings expand (`stroke-dashoffset`). | `0.25–0.78`: `120° × 60°` coverage arcs + off-axis dB labels held readable. | `0.78–1.00`: Rings retract/fade; cabinet shell opacity softens (`1 → 0.5`). |
| **3. Dual-Woofer Cutaway** | `0.00–0.28`: Baffle/enclosure peels via `clip-path` wipe to reveal dual woofers & bracing. | `0.28–0.76`: Cutaway fully open; force-canceling vectors + driver specs held. | `0.76–1.00`: Cutaway closes; crossfade (or 8-frame turntable scrub) rotates to rear. |
| **4. Rear I/O Panel** | `0.00–0.22`: Rear plate settles; port groups highlight in 3 micro-staggers (`0.08`, `0.14`, `0.20`). | `0.22–0.78`: XLR/TRS, AES/EBU, RJ45, and boundary switches highlighted. | `0.78–1.00`: Rear plate dims (`1 → 0.2`) into backdrop for telemetry overlay. |
| **5. Room Calibration** | `0.00–0.28`: Frequency grid (`20 Hz–20 kHz`) appears; raw room curve draws (`0.05–0.16`), morphs to flat `±1.5 dB` (`0.16–0.28`). | `0.28–0.90`: Calibrated curve + DSP correction badges held steady. | `0.90–1.00`: No destructive wipe; stage remains intact and unpins smoothly into the next section. |

### Implementation Approach
- **Primary**: Native `requestAnimationFrame`-throttled passive scroll listener (or CSS Scroll-Driven Animations `animation-timeline: view()` progressively enhanced where supported) driving CSS custom properties (`--p1` … `--p5`) on the stage container.
- **Copy choreography**: Narrative cards enter with `opacity: 0.25 → 1` during `0.00–0.15`, stay `1.0` through Dwell, and dim to `0.25` during Exit—never hiding text completely so skimmers can still read ahead.

---

## 4. Chapter Navigation & Orientation Cues

- **Chapter Rail**: Sticky compact nav pinned at the top of the right column (desktop) containing all 5 beats (`01 Cabinet`, `02 Waveguide`, `03 Cutaway`, `04 Rear I/O`, `05 Calibration`).
- **Continuous Progress Indicator**: Each chapter item displays a thin progress bar filled by $p_i$ (not just a binary dot), plus a numeric counter (`03 / 05`) so users immediately sense both *where* they are and *how much scroll remains*.
- **Smart Jump Target**: Clicking a chapter scrolls to the **start of that beat's dwell zone** (`stepTop_i + 0.25 * stepHeight_i`), landing the user on the finished visual state rather than mid-transition.
- **Escape Hatch**: Include an unobtrusive `Skip to full specs ↓` link at the bottom of the chapter rail (and focusable via keyboard) for returning visitors who don't want to scroll 6,000px.
- **Accessibility**:
  - Wrap chapter controls in `<nav aria-label="Model M4 showcase chapters">`.
  - Set `aria-current="step"` on the active chapter button.
  - Announce beat changes via an `aria-live="polite"` visually hidden region **only when the active beat index changes** (never on scroll ticks).
  - Move programmatic focus (`tabindex="-1"`) to the beat's `<article>` heading when a user activates a chapter jump via keyboard.

---

## 5. Mobile Adaptation (`< 1024px`)

Side-by-side sticky layouts break on phones, and continuous scroll-scrubbing of complex masks jitters under iOS momentum scrolling. Adapt by breakpoint:

| Viewport | Layout Pattern | Motion & Runway Behavior |
| :--- | :--- | :--- |
| **Tablet (`768px–1023px`)** | Compact 2-column split (`55% / 45%`) if viewport height `≥ 680px`; otherwise use Mobile Stacked. | Same 5 beats, runways compressed ~15% (`~560svh` total). |
| **Mobile (`< 768px`)** | **Top-Pinned Stage + Scrolling Cards**: Stage pinned at top (`height: clamp(230px, 38svh, 340px); top: var(--nav-h)`), with a `24px` bottom gradient scrim so copy cards tuck cleanly underneath. Place a thin 5-segment progress bar + `01/05` pill bar (`36px` tall) directly below the stage. | **Switch from continuous scrub to discrete state transitions.** Use `IntersectionObserver` (`rootMargin: '-45% 0px -45% 0px'`) to trigger `280ms ease-out` transitions to each beat's Dwell state. Compress runways to `~75–85svh` per beat (`~400svh` total). |
| **Short Landscape (`max-height: 560px`)** | **Disable `position: sticky` completely.** Render a clean 5-row vertical stack (image + copy per beat) so the stage never consumes 70% of the screen. | Static dwell visuals; standard vertical scroll. |

---

## 6. Reduced Motion & No-JS Fallback

Both modes must deliver 100% of the product story, diagrams, and specs with zero blank frames or trapped scroll space.

### `prefers-reduced-motion: reduce`
- **No continuous scrubbing, zooms, rotations, or parallax.**
- Keep the desktop split sticky layout (so visual-to-copy pairing remains intact), but snap each beat directly to its **Dwell state** via `IntersectionObserver` with a gentle **`150ms` opacity crossfade** (or instant swap).
- Stop any looping micro-animations (e.g., pulsing dispersion rings or oscillating woofer arrows) and render their static vector state.
- Set `scroll-behavior: auto` on chapter-nav jumps so clicking a chapter lands immediately without animated scrolling.

### JavaScript Fails to Load (Progressive Enhancement)
Build the HTML/CSS **static-first**, then upgrade to scrollytelling only when JS initializes:

1. **Default DOM (No-JS baseline)**: Each of the 5 `<article class="beat">` elements contains its own `<figure>` with the **final Dwell keyframe** (`<picture>` + static SVG overlay) alongside its copy and specs. CSS defaults to `position: static; height: auto;`—no sticky stage, no `665svh` empty runways, no `opacity: 0` hidden copy.
2. **Native Chapter Links**: Chapter nav uses real anchor links (`<a href="#beat-1">` … `<a href="#beat-5">`), which work out of the box without JS.
3. **Hydration Upgrade**: On boot, JS adds `.is-scrollytelling` to `#m4-showcase`, moves/binds the stage layers into the sticky container, activates runway heights, and intercepts chapter links for dwell-offset scrolling.
4. **Media Resilience**: Mark Beat 1's image `fetchpriority="high"` and eager-loaded; preload Beat 2; lazy-decode Beats 3–5 with explicit `width`/`height` attributes to prevent CLS.

---

## Engineering Handoff Checklist
- [ ] Export 5 static Dwell keyframes + cutaway/rear layers in AVIF/WebP (`1x` and `2x`) with matching `4:3` framing so crossfades align to the pixel.
- [ ] Author all 5 HUD overlays in a single shared-viewBox inline `<svg>` (`viewBox="0 0 1200 900"`) so coordinates stay locked across responsive resizes.
- [ ] Verify `overflow-x: clip` (not `hidden`) on all page wrappers above `#m4-showcase`.
- [ ] Test 4 matrix states before launch: Desktop Chrome/Safari, iOS Safari mobile, `prefers-reduced-motion: reduce`, and JavaScript disabled.
