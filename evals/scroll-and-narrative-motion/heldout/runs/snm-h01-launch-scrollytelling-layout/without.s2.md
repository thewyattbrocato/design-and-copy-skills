Here is the implementation and pacing specification for the **Bracken Audio Model M4** 5-beat scrollytelling showcase.

---

## 1. Sticky Stage Layout (Desktop `>= 1024px`)

Use a **two-column asymmetric split** rather than a full-bleed background stage. A studio monitor launch relies on technical legibility (waveguide contours, cutaway tolerances, rear I/O labels, EQ curves)—narrative copy must never occlude the visual stage.

### Grid & Container Geometry
- **Outer Section (`#m4-showcase`)**: `max-width: 1440px; margin-inline: auto; padding-inline: clamp(24px, 4vw, 64px);`
- **Grid Columns**: `grid-template-columns: minmax(320px, 5fr) minmax(0, 7fr); gap: clamp(32px, 4vw, 72px);`
  - **Left Column — Narrative Track (`5fr`, ~42%)**: Vertically stacked `<article>` beat blocks. Copy cards constrained to `max-width: 42ch` for comfortable scanning.
  - **Right Column — Sticky Visual Stage (`7fr`, ~58%)**:
    ```css
    .m4-stage {
      position: sticky;
      top: var(--nav-height, 64px);
      height: calc(100svh - var(--nav-height, 64px));
      min-height: 560px;
      max-height: 900px;
      display: grid;
      place-items: center;
    }
    ```
  - **Stage Canvas**: Aspect-locked inner frame (`aspect-ratio: 4 / 3; width: 100%; max-height: 82%; position: relative;`) so callout pins and SVG overlays align identically across 13" laptops and 4K displays.
- **Sticky-Safety Rule**: Never set `overflow: hidden` on `html`, `body`, or any ancestor of `.m4-stage`. Use `overflow-x: clip` if horizontal clipping is required.
- **Native Scroll Only**: Do not hijack wheel/touch events. Native scroll drives normalized progress; all stage transitions use GPU-composited properties only (`transform`, `opacity`, `clip-path`). Apply `will-change: transform, opacity` strictly to the active and next beat layers.

---

## 2. Scroll Runway Sizing & Per-Beat Pacing

Size each beat's scroll runway proportionally to its **visual complexity**, not uniform `100vh` slabs. Clamp pixel bounds so tall monitors don't create dead scroll and short viewports don't feel rushed.

- **Total Scrollable Runway**: `710vh` (Container height ≈ `810vh` including the `100vh` sticky stage — roughly 12–15 seconds of natural reading pace).
- **Lead-in Buffer (`20vh`)**: Allows the stage to settle cleanly into its sticky lock before Beat 1 transitions begin.
- **Exit Buffer (`30vh`)**: Lets Beat 5 rest at 100% clarity before the stage unpins and scrolls into the specs/buy section.

| Beat | Subject | Runway Height (CSS) | Global `P` Range | Visual Asset Strategy |
| :--- | :--- | :--- | :--- | :--- |
| *Lead-in* | *Sticky settle* | `clamp(140px, 20vh, 220px)` | `0.00 – 0.03` | Beat 1 pre-visible at `opacity: 1` |
| **01** | **Acoustic Cabinet Profile** | `clamp(720px, 110vh, 1100px)` | `0.03 – 0.18` | High-res render + subtle 3/4→profile parallax + baffle chamfer dimension SVG |
| **02** | **Waveguide Dispersion** | `clamp(880px, 135vh, 1350px)` | `0.18 – 0.37` | Front/top tweeter crop + animated SVG dispersion lobes (`120° × 60°`) |
| **03** | **Dual-Woofer Cutaway** | `clamp(980px, 150vh, 1500px)` | `0.37 – 0.58` | Layered cutaway sprite or short scrubbed sequence (24–36 WebP frames) + bracing callouts |
| **04** | **Rear I/O Panel** | `clamp(820px, 125vh, 1250px)` | `0.58 – 0.76` | Rear-plate high-res render + staggered SVG callouts (XLR, TRS, AES3, boundary trim) |
| **05** | **Room-Calibration Readout** | `clamp(920px, 140vh, 1400px)` | `0.76 – 0.96` | Monitor silhouette + live SVG frequency-response graph morphing raw → calibrated curve |
| *Exit* | *Unpin rest* | `clamp(200px, 30vh, 320px)` | `0.96 – 1.00` | Beat 5 holds final calibrated state; no fade-out |

---

## 3. Progress Ranges (Entry, Dwell, Exit)

Compute local beat progress `t ∈ [0, 1]` from each beat's **measured DOM geometry** (`offsetTop`, `offsetHeight` cached via `ResizeObserver`) rather than hardcoded percentages, so copy edits never desync the stage.

### Standard Per-Beat Curve (`t ∈ [0, 1]`)

| Phase | Local `t` | Stage Visual Behavior | Callouts & Overlays | Narrative Copy Card |
| :--- | :--- | :--- | :--- | :--- |
| **Entry** | `0.00 → 0.22` | Incoming layer fades/scales in (`opacity: 0→1`, `scale: 0.97→1`). | Hidden until `t = 0.18`. | Fades in `0.05 → 0.20` (`translateY(16px → 0)`). |
| **Dwell — Motion** | `0.22 → 0.62` | Primary subject locked; beat-specific micro-progression runs (e.g., dispersion lobe sweep, cutaway peel, EQ curve morph). | Leader lines & spec pins stagger in (`0.22 → 0.35`). | Fully opaque (`opacity: 1`). |
| **Dwell — Rest** | `0.62 → 0.78` | **True static plateau** — zero motion so readers can inspect technical details without chasing a moving target. | Static, 100% legible. | Fully opaque. |
| **Exit** | `0.78 → 1.00` | Outgoing visual hands off (`0.82 → 1.00`); `0.88 → 1.00` overlaps `0.00 → 0.12` of next beat so the stage never flashes empty. | Callouts fade out first (`0.78 → 0.86`). | Dim to `opacity: 0.35` (`0.85 → 1.00`) as next beat enters. |

### Boundary Exceptions
- **Beat 1 Entry**: Starts already rendered at `opacity: 1` at `t = 0.00` (no blank stage on arrival). Only dimension callouts animate in at `t = 0.12`.
- **Beat 5 Exit**: Holds the final calibrated curve and callouts at `opacity: 1` through `t = 1.00` and the `30vh` exit buffer so the stage unpins as a finished graphic.

---

## 4. Chapter Navigation & Orientation Cues

Users need constant spatial awareness inside a `710vh` section and an escape hatch if they just want specs or pricing.

- **Persistent Chapter Rail**: Pinned inside the top or bottom edge of `.m4-stage` (so it stays fixed with the visual without adding a second sticky container):
  - **Counter**: `03 / 05` monospace tabular numerals (`font-variant-numeric: tabular-nums`).
  - **5 Chapter Buttons**: Short scannable labels (`01 Cabinet`, `02 Waveguide`, `03 Cutaway`, `04 Rear I/O`, `05 Calibration`).
  - **In-Beat Progress Bar**: Active chapter pill contains a `2px` bottom progress fill driven by `transform: scaleX(t)` so readers can feel how much of the current beat remains.
- **Click-to-Jump Target**: Clicking chapter `N` scrolls directly to Beat `N`'s **dwell start (`t = 0.30`)**, not `t = 0.00`. Users land on the fully revealed visual and readable copy rather than mid-transition.
- **Skip Link**: Include a visible, low-contrast `"Skip walkthrough ↓"` anchor (`href="#m4-specs"`) at the top of the narrative track (and first in tab order for `#m4-showcase`) so keyboard users and returning buyers can bypass the `710vh` runway.
- **Accessibility**:
  - Wrap the rail in `<nav aria-label="Model M4 walkthrough chapters">` with `aria-current="step"` on the active chapter.
  - On chapter click, move focus to that beat's heading (`tabindex="-1"`).
  - Do **not** trigger `aria-live` announcements on passive scroll—only announce or move focus on explicit user click.

---

## 5. Mobile & Touch Adaptation (`< 1024px`)

Do not run `710vh` scroll-scrubbed sticky choreography on phones—mobile browser chrome resizing (`vh` jumps), thumb-scroll inertia, and tight vertical splits degrade technical visuals.

### Tablet (`768px – 1023px`, `min-height: 650px`)
- **Stacked Sticky Split**: Sticky stage pinned at top (`height: 44svh; max-height: 400px; z-index: 2;`) with a subtle bottom gradient scrim; narrative cards scroll beneath (`min-height: 65svh` each).
- Compact horizontal chapter strip pinned directly under the site header.

### Mobile (`< 768px` or short landscape `max-height: 550px`)
- **Switch to Stacked Editorial Chapters** (abandon scroll-scrubbing completely):
  - Sticky horizontally scrollable chapter pill bar at top (`position: sticky; top: var(--nav-height)`), synced via `IntersectionObserver` (`threshold: 0.5`).
  - Each of the 5 beats renders as a self-contained vertical card: `[4:3 visual frame]` → `[Beat number + Headline]` → `[Body copy + key spec callouts]`.
  - **Preserve interactivity via tap toggles** on the beats that lose scroll-scrub:
    - **Beat 2 (Waveguide)**: Toggle `Axis View | Dispersion Map`
    - **Beat 3 (Cutaway)**: Toggle `Exterior | Cutaway`
    - **Beat 5 (Calibration)**: Toggle `Raw Room | Calibrated`

---

## 6. Reduced Motion (`prefers-reduced-motion: reduce`)

Honor `@media (prefers-reduced-motion: reduce)` in CSS and `matchMedia('(prefers-reduced-motion: reduce)')` in JS (listening for live OS changes).

- **Layout**: Disable the `710vh` sticky runway and render all 5 beats as a **static two-column alternating (desktop) or stacked (mobile) layout**. This eliminates vestibular triggers from pinned-background scrolling and parallax.
- **Visual State**: Each beat displays its **completed Dwell-Rest keyframe** (e.g., Beat 3 shows the full cutaway; Beat 5 shows both the raw and calibrated curves overlaid with a clear legend).
- **Interactivity Retained**: Keep the discrete tap/click toggles on Beats 2, 3, and 5 with **instant state swaps** (`transition: none`).
- **Chapter Navigation**: Remains functional as standard anchor links with `scroll-behavior: auto` (instant jump, no smooth-scroll sweep).

---

## 7. No-JS / JS-Failure Fallback (Progressive Enhancement)

Build HTML + CSS so the page ships as a complete, high-craft 5-beat walkthrough **before** JavaScript loads.

### Semantic DOM Pattern
```html
<section id="m4-showcase" class="m4-showcase">
  <nav class="m4-chapter-nav" aria-label="Model M4 walkthrough chapters">
    <a href="#beat-1">01 Cabinet</a>
    <!-- ... 02–05 ... -->
  </nav>

  <div class="m4-layout">
    <div class="m4-narrative">
      <article id="beat-1" class="m4-beat" data-beat="1">
        <!-- Static fallback visual visible by default (no JS) -->
        <picture class="m4-beat-fallback-media">
          <source srcset="/img/m4-beat1-dwell.avif" type="image/avif" />
          <img src="/img/m4-beat1-dwell.webp" alt="Model M4 angled acoustic cabinet profile" width="1200" height="900" />
        </picture>
        <div class="m4-beat-copy">...</div>
      </article>
      <!-- Beats 2–5 follow the same pattern -->
    </div>

    <!-- Populated/revealed only when JS enhancement activates -->
    <div class="m4-stage" aria-hidden="true"></div>
  </div>
</section>
```

### Enhancement Gate
1. **Default (No JS / JS Failed)**:
   - `.m4-stage` is `display: none`.
   - Each `.m4-beat` renders as a normal side-by-side (desktop) or stacked (mobile) editorial row showing `.m4-beat-fallback-media` (the beat's key dwell-state visual) beside `.m4-beat-copy`.
   - Zero `opacity: 0` traps, zero `710vh` blank gaps, and native `<a href="#beat-N">` anchor navigation works immediately.
2. **JS Hydration (`.scrolly-enhanced` added to `#m4-showcase`)**:
   - Applied *only* after JS verifies: (a) viewport `>= 1024px`, (b) `prefers-reduced-motion: no-preference`, and (c) Beat 1's stage asset has decoded (`img.decode()`).
   - Once applied, CSS hides `.m4-beat-fallback-media`, reveals `.m4-stage`, and expands `.m4-beat` heights to their multi-`vh` runways.
3. **Mid-Session Asset Failure**: If Beat 3's cutaway sequence fails to fetch, fall back to Beat 3's single static cutaway `.webp` inside `.m4-stage` so the stage never goes blank.

---

## 8. Engineering Implementation Guardrails

- **Scroll Driver**: Gate the scroll/rAF loop with an `IntersectionObserver` (`rootMargin: '250px 0px'`) on `#m4-showcase` so zero scroll work runs elsewhere on the page. Compute beat offsets only on `ResizeObserver` and `document.fonts.ready`—never call `getBoundingClientRect()` inside the rAF hot path.
- **Asset Loading**: Eagerly preload Beat 1 (`fetchpriority="high"` if near top of page). Prefetch Beat `N+1`'s assets as soon as Beat `N` crosses `t = 0.25`.
- **Format Discipline**: Use crisp inline SVG overlays over single static WebP/AVIF renders for Beats 1, 2, 4, and 5; reserve frame-sequence scrubbing strictly for Beat 3's cutaway (cap at ≤36 frames, ~800 KB total) to keep memory and LCP tight.
