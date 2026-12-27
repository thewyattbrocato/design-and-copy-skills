**Movement thesis:** One-pass survey pen tracing a folded ridge left-to-right, then locking decisively into place with zero overshoot; the wordmark emerges horizontally from behind an invisible vertical seam beside the ridge. **Trade-off:** reads calm, printed, and cartographically precise, giving up flashy bounce in loud social feeds. *(Assumptions: flat vector mark, light and dark grounds needed, inline or standalone SVG delivery, sound-off readable.)*

### Cleaned-up SVG

```svg
<svg
  class="logo-reveal"
  viewBox="0 0 320 96"
  width="320"
  height="96"
  role="img"
  aria-labelledby="ridgeline-logo-title"
  xmlns="http://www.w3.org/2000/svg"
>
  <title id="ridgeline-logo-title">Ridgeline Press</title>
  <defs>
    <clipPath id="ridgeline-wordmark-clip">
      <rect x="140" y="20" width="176" height="58" />
    </clipPath>
  </defs>
  <style>
    .logo-reveal {
      display: block;
      width: 100%;
      max-width: 320px;
      height: auto;
      color: var(--ridgeline-fg, inherit);
    }

    .logo-reveal .ridge {
      fill: none;
      stroke: currentColor;
      stroke-width: 3;
      stroke-linecap: butt;
      stroke-linejoin: miter;
      stroke-miterlimit: 4;
      transform-box: fill-box;
      transform-origin: center;
    }

    .logo-reveal .wordmark {
      fill: currentColor;
      font-family: var(--ridgeline-font, "Iowan Old Style", "Palatino Linotype", Georgia, serif);
      font-size: 26px;
      letter-spacing: 0.02em;
      transform-box: fill-box;
      transform-origin: left center;
    }

    @media (prefers-reduced-motion: no-preference) {
      .logo-reveal .ridge {
        stroke-dasharray: 1;
        stroke-dashoffset: 1;
        animation: ridgeline-draw 560ms cubic-bezier(0.22, 1, 0.36, 1) both;
      }

      .logo-reveal .wordmark {
        opacity: 0;
        transform: translateX(-14px);
        animation: ridgeline-settle 400ms cubic-bezier(0.22, 1, 0.36, 1) 360ms both;
      }
    }

    @media (prefers-reduced-motion: reduce) {
      .logo-reveal .ridge,
      .logo-reveal .wordmark {
        animation: none;
        transition: none;
        opacity: 1;
        stroke-dashoffset: 0;
        transform: none;
      }
    }

    @keyframes ridgeline-draw {
      from {
        stroke-dashoffset: 1;
      }
      to {
        stroke-dashoffset: 0;
      }
    }

    @keyframes ridgeline-settle {
      from {
        opacity: 0;
        transform: translateX(-14px);
      }
      to {
        opacity: 1;
        transform: translateX(0);
      }
    }
  </style>

  <g class="mark-layer">
    <path
      class="ridge"
      pathLength="1"
      d="M12 72 L48 22 L70 50 L92 18 L128 72"
      fill="none"
      stroke="#111111"
      stroke-width="3"
      stroke-linecap="butt"
      stroke-linejoin="miter"
      stroke-miterlimit="4"
    />
  </g>

  <g class="wordmark-layer" clip-path="url(#ridgeline-wordmark-clip)" aria-hidden="true">
    <text
      class="wordmark"
      x="144"
      y="56"
      fill="#111111"
      font-family="Georgia, serif"
      font-size="26"
    >Ridgeline</text>
  </g>
</svg>
```

---

### What was kept and what was fixed (worst-first)

- **Kept:** The exact ridge geometry (`M12 72 L48 22 L70 50 L92 18 L128 72`), left-to-right stroke draw-on, and `"Ridgeline"` lockup pairing.
- **Disappearing end state:** Removed `fadeOut 0.4s 2.5s forwards`, which erased the mountain at 2.9 s and left an orphaned wordmark. Both beats now settle permanently at full opacity with `animation-fill-mode: both`.
- **No reduced-motion fallback & hidden-by-default markup:** Initial offsets/opacity and keyframes now run only inside `@media (prefers-reduced-motion: no-preference)`. Users with `prefers-reduced-motion: reduce` (or environments that strip CSS) get the complete resting lockup immediately with zero motion.
- **Wrong `transform-origin` & competing beats:** Scaling `.wordmark` from `0.2` without `transform-box: fill-box` pivoted around the `viewBox` `(0, 0)` corner and fought `.ridge` on frame 0. Staged into two beats instead: ridge draws first (`0–560 ms`), then the wordmark slides `translateX(-14px) → 0` out from behind a `<clipPath>` seam at `x="140"` (`360–760 ms`, `opacity: 0 → 1`, total **760 ms**).
- **Unnormalized `stroke-dasharray: 240`:** Actual ridge length is `~200.95` user units (`61.61 + 35.61 + 38.83 + 64.90`), leaving `~39` units (`~16%`, or `~0.33 s`) of invisible dead time. Added `pathLength="1"` with `stroke-dasharray: 1` and explicit `stroke-linecap="butt"`, `stroke-linejoin="miter"`, `stroke-miterlimit="4"` (peak miter ratios are `1.66–1.78×`, staying cleanly inside the `viewBox`, with no round-cap start dot peeking out at `t = 0`).
- **`transition: all 1.5s ease` & `2s linear` timing:** Removed the wildcard transition and switched to `cubic-bezier(0.22, 1, 0.36, 1)` with namespaced keyframes (`ridgeline-draw`, `ridgeline-settle`) so it won't collide with global page CSS.
- **Missing accessibility metadata & intrinsic sizing:** Added `width="320" height="96"` to prevent layout shift, `<title>` as the first child with `role="img"` + `aria-labelledby="ridgeline-logo-title"`, and `aria-hidden="true"` on `.wordmark-layer` so screen readers announce `"Ridgeline Press"` once instead of duplicating it. *(If rendered next to a visible `"Ridgeline Press"` heading, drop `role="img"`/`aria-labelledby` and set `aria-hidden="true"` on `<svg>`.)*
- **Hardcoded colors, unstyled font, & loose structure:** Grouped mark and wordmark into `<g>` layers, moved `<style>` inside `<svg>`, used `currentColor` (driven by `--ridgeline-fg` or inherited host color) with `#111111` / `fill="none"` presentation-attribute fallbacks for non-CSS vector editors, and added a serif fallback stack via `--ridgeline-font`. Deliberately avoided a `prefers-color-scheme: dark` rule inside the SVG so an inline mark won't turn invisible on a light page when the viewer's OS is dark.

### Delivery & surface notes

- **Static & themed masters:** Ship separate light-ground, dark-ground, and flat one-color exports (plus a static resting poster frame). Host CSS custom properties like `--ridgeline-fg` do not cross into `<img src="logo.svg">`.
- **Fonts, `viewBox`, and duplicate IDs:** Before distributing standalone press/brand files, convert `"Ridgeline"` to outlined `<path>` glyphs in the final display typeface and tighten the `viewBox` (currently wider than needed on the right). If placing multiple inline copies on one HTML page, make `id="ridgeline-logo-title"` and `id="ridgeline-wordmark-clip"` unique per instance.
- **Surface scaling:** Keep tiny repeated header/nav marks (`16–32 px`) static; use this `760 ms` non-blocking reveal for rare web moments (hero/first-view). For a video intro/outro ident, scale sub-linearly to ~`2.2 s` (~`0.9 s` draw, ~`0.5 s` wordmark from `0.65 s`, ~`0.8 s` readable end-hold, mute-safe with any optional sound cue landing at lockup rest around `1.4 s`).

Any effect on brand recognition or recall is untested—preview the muted reveal with a few readers before treating it as a recall improvement. If you want the exact `"Press"` subline integrated or a standalone CSS/HTML test file, share the final typeface and background hexes.
