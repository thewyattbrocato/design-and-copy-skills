**Movement direction:** A single cartographer's pen stroke traces the folded ridge west-to-east and settles with zero overshoot (`cubic-bezier(0.22, 1, 0.36, 1)`); after a brief crease pause, the wordmark slides cleanly out from beside the ridge edge. **Trade-off:** restrained and dependable on map/editorial surfaces, intentionally understated in loud social feeds.

### Cleaned-up SVG + CSS (inline HTML)

```html
<svg
  class="rp-logo"
  viewBox="0 0 320 96"
  width="320"
  height="96"
  xmlns="http://www.w3.org/2000/svg"
  role="img"
  aria-labelledby="rp-logo-title"
>
  <title id="rp-logo-title">Ridgeline Press</title>
  <defs>
    <!-- Rename ID per instance if rendered more than once on the same page -->
    <clipPath id="rp-wordmark-clip">
      <rect x="142" y="0" width="178" height="96" />
    </clipPath>
  </defs>

  <g class="rp-logo__mark">
    <path
      class="rp-logo__ridge"
      d="M12 72 L48 22 L70 50 L92 18 L128 72"
      pathLength="1"
      fill="none"
      stroke="currentColor"
      stroke-width="3"
      stroke-linecap="round"
      stroke-linejoin="round"
    />
  </g>

  <g class="rp-logo__wordmark-mask" clip-path="url(#rp-wordmark-clip)">
    <text
      class="rp-logo__wordmark"
      x="144"
      y="56"
      fill="currentColor"
      font-family="'Iowan Old Style', Georgia, serif"
      font-size="26"
      font-weight="600"
      letter-spacing="-0.01em"
    >Ridgeline</text>
  </g>
</svg>

<style>
  .rp-logo {
    --rp-logo-fg: currentColor;
    --rp-draw-duration: 520ms;
    --rp-wordmark-delay: 560ms;
    --rp-wordmark-duration: 360ms;
    --rp-ease-settle: cubic-bezier(0.22, 1, 0.36, 1);

    display: block;
    width: 100%;
    max-width: 320px;
    height: auto;
    color: var(--rp-logo-fg);
  }

  /* Default resting poster frame: complete and legible if animations are off or unsupported */
  .rp-logo__ridge {
    stroke-dasharray: 1;
    stroke-dashoffset: 0;
    opacity: 1;
  }

  .rp-logo__wordmark {
    opacity: 1;
    transform: none;
    transform-box: fill-box;
    transform-origin: left center;
  }

  @media (prefers-reduced-motion: no-preference) {
    .rp-logo__ridge {
      stroke-dashoffset: 1;
      opacity: 0;
      animation:
        rp-ridge-draw var(--rp-draw-duration) var(--rp-ease-settle) both,
        rp-ridge-ink 20ms linear both;
    }

    .rp-logo__wordmark {
      opacity: 0;
      transform: translateX(-12px);
      animation:
        rp-wordmark-settle var(--rp-wordmark-duration) var(--rp-ease-settle)
        var(--rp-wordmark-delay) both;
    }
  }

  @media (prefers-reduced-motion: reduce), print {
    .rp-logo__ridge,
    .rp-logo__wordmark {
      animation: none;
      transition: none;
      stroke-dashoffset: 0;
      opacity: 1;
      transform: none;
    }
  }

  @media (forced-colors: active) {
    .rp-logo__ridge {
      stroke: CanvasText;
    }
    .rp-logo__wordmark {
      fill: CanvasText;
    }
  }

  @keyframes rp-ridge-ink {
    from {
      opacity: 0;
    }
    to {
      opacity: 1;
    }
  }

  @keyframes rp-ridge-draw {
    from {
      stroke-dashoffset: 1;
    }
    to {
      stroke-dashoffset: 0;
    }
  }

  @keyframes rp-wordmark-settle {
    from {
      opacity: 0;
      transform: translateX(-12px);
    }
    to {
      opacity: 1;
      transform: translateX(0);
    }
  }
</style>
```

---

### Kept & fixed (worst-first)

**Kept:** The exact folded-ridge polyline (`M12 72 L48 22 L70 50 L92 18 L128 72`), `320 × 96` viewBox, and `"Ridgeline"` wordmark geometry.

- **Disappearing end state (technical + delivery):** Removed `fadeOut 0.4s 2.5s forwards`, which erased the mountain mark and left an orphan wordmark with dead space. The lockup now finishes complete and stays put (`fill-mode: both`).
- **Simultaneous beats & broken SVG scale origin (technical):** Both elements previously ran for `2s` at `t = 0s`, and `scale(0.2)` had no `transform-box`/`transform-origin`, pivoting the wordmark around `(0, 0)` instead of itself. Replaced with sequential beats: ridge draws `0–520 ms`, pauses `40 ms`, then `"Ridgeline"` slides `12 px` out from behind a static `<clipPath>` (`560–920 ms`).
- **Unnormalized `stroke-dasharray: 240` (technical):** Actual path length is `~201` SVG units, so `240` created `~39` units (`~325 ms`) of blank lead-in on the `2s linear` draw and breaks if resized or edited. Added `pathLength="1"` with `stroke-dasharray: 1` and `stroke-dashoffset: 1 -> 0`.
- **Stray round-cap dot & spike joins (technical):** Added intentional `stroke-linecap="round" stroke-linejoin="round"` (swap to `miter` if you prefer razor-sharp fold creases) plus a separate `20 ms` opacity fade (`rp-ridge-ink`) so round caps never paint a dot at `(12, 72)` before the draw starts, without interrupting the `rp-ridge-draw` easing curve.
- **`transition: all 1.5s ease` on root `<svg>` (technical):** Removed wildcard transition so theme changes, resizes, and layout updates never lag `1.5 s`.
- **Missing accessible name & reduced-motion support (accessibility):** Added `role="img"`, `aria-labelledby="rp-logo-title"`, and `<title>Ridgeline Press</title>`. Animation now opts in strictly via `@media (prefers-reduced-motion: no-preference)`, with explicit static fallbacks for `prefers-reduced-motion: reduce` and `print`.
- **Hardcoded `#111` & unstyled text (accessibility + delivery):** Replaced with `currentColor` (driven by `--rp-logo-fg`) plus `forced-colors: active` (`CanvasText`) support, explicit serif stack/weight/tracking, `width`/`height` + `display: block` to prevent layout shift and inline descender gaps, and namespaced classes/keyframes (`rp-logo*`, `rp-*`).

---

### Delivery checklist & surface scaling

- **Polarity & poster frame:** Light, dark, and flat one-color contexts run off the same vector via `--rp-logo-fg` (e.g., `#1A1917` on paper, `#F4F1EA` on dark slate, transparent ground). Because resting styles default to `stroke-dashoffset: 0; opacity: 1`, the SVG doubles as its own crisp static poster frame anywhere CSS animations are blocked.
- **Inside a named link:** If wrapped in `<a href="/" aria-label="Ridgeline Press">` (or paired with visible brand text), swap `role="img"` / `aria-labelledby` / `<title>` for `aria-hidden="true" focusable="false"` to avoid duplicate announcements.
- **Standalone `.svg` & multiple instances:** The original sibling `<style>` tag breaks if saved directly as `.svg`; move `<style>` inside `<svg>` (and avoid duplicate `#rp-wordmark-clip` / `#rp-logo-title` IDs when rendering multiple inline copies—or generate unique IDs per mount). For standalone print, press, email, or video exports, outline `<text>` to `<path>` so missing fonts never shift width or baseline.
- **Timing by surface:** Keep 16–32 px badges/favicons static (mark only). The `920 ms` reveal fits a non-blocking hero/splash (omit on frequent daily utility tools). For a rare video intro/outro or social bumper, extend the draw/settle to `~1.2–1.6 s` with a `0.6–1.0 s` end-hold (`~1.8–2.6 s` total), keeping it readable muted with any optional audio cue (e.g., a soft paper crease or nib tap) landing right as `"Ridgeline"` locks at rest—no UI autoplay.

*Assumptions: flat vector mark, inline HTML web delivery, and serif fallback font stack (if you have a licensed brand typeface or want a full `"Press"` sub-label, swap the `<text>` layer and widen the `<clipPath>` if needed).*
