Here is the cleaned-up, self-contained animated SVG logo reveal, followed by what was fixed and the delivery caveats to handle before shipping.

### Fixed SVG

```xml
<svg
  class="rp-logo"
  xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 320 96"
  width="320"
  height="96"
  role="img"
  aria-labelledby="rp-logo-title"
>
  <title id="rp-logo-title">Ridgeline Press</title>
  <style>
    .rp-logo {
      display: block;
      max-width: 100%;
      height: auto;
    }

    @media screen and (prefers-reduced-motion: no-preference) {
      .rp-logo__ridge {
        /* pathLength="100" decouples dash math from the ~201-unit geometry.
           Gap (105) + offset (102) keep round caps clear of both ends at t=0. */
        stroke-dasharray: 100 105;
        animation: rp-ridge-draw 0.75s cubic-bezier(0.4, 0, 0.2, 1) both;
      }

      .rp-logo__wordmark {
        transform-box: fill-box;
        transform-origin: left center;
        animation: rp-wordmark-rise 0.5s cubic-bezier(0.22, 1, 0.36, 1) 0.38s both;
      }

      @keyframes rp-ridge-draw {
        from {
          stroke-dashoffset: 102;
        }
        to {
          stroke-dashoffset: 0;
        }
      }

      @keyframes rp-wordmark-rise {
        from {
          opacity: 0;
          transform: translateY(6px);
        }
        to {
          opacity: 1;
          transform: translateY(0);
        }
      }
    }
  </style>

  <path
    class="rp-logo__ridge"
    pathLength="100"
    d="M12 72 L48 22 L70 50 L92 18 L128 72"
    fill="none"
    stroke="currentColor"
    stroke-width="3"
    stroke-linecap="round"
    stroke-linejoin="miter"
    stroke-miterlimit="4"
  />
  <text
    class="rp-logo__wordmark"
    x="144"
    y="56"
    fill="currentColor"
    font-family="'Helvetica Neue', Inter, Arial, sans-serif"
    font-size="28"
    font-weight="600"
    letter-spacing="-0.015em"
    aria-hidden="true"
  >Ridgeline</text>
</svg>
```

---

### Bugs Fixed

#### Technical & animation
- **Oversized `stroke-dasharray` (`240` vs. `~201`):** The ridge path segments measure `61.61 + 35.61 + 38.83 + 64.90 ≈ 200.95` user units. Using `240` created `~0.33s` of blank dead air before the line began drawing (`39 / 240 × 2s`). Replaced with `pathLength="100"` and `stroke-dasharray: 100 105` / `stroke-dashoffset: 102 → 0`, which stays accurate if the path changes and leaves enough gap clearance (`> 0.75` normalized half-stroke width) so round caps never show ghost dots at `t = 0`.
- **Ridge faded out (`fadeOut`):** Removed `fadeOut 0.4s 2.5s forwards`, which erased the mountain mark half a second after drawing and left the wordmark stranded with `132px` of empty space.
- **Wrong `transform-origin` on SVG `<text>`:** Without `transform-box: fill-box`, CSS transforms on SVG elements pivot around the viewport origin `(0, 0)`, so `scale(0.2 → 1)` flew the wordmark diagonally across the mountain. Replaced with a restrained `translateY(6px → 0)` + `opacity` settle and added `transform-box: fill-box; transform-origin: left center;`.
- **Flat, drawn-out timing:** Shortened the reveal from `2.9s` (`linear` + simultaneous `2s` wordmark pop) to `0.88s` total: the ridge draws smoothly over `0.75s` (`cubic-bezier(0.4, 0, 0.2, 1)`), and the wordmark overlaps at `0.38s` for `0.5s` (`cubic-bezier(0.22, 1, 0.36, 1)`).
- **Useless `transition: all 1.5s ease`:** Removed; it animated nothing intended and caused sluggish resize/theme-switch transitions.
- **Invisible failure state:** Moving `opacity: 0` and `stroke-dashoffset: 102` into `@keyframes ... from {}` with `animation-fill-mode: both` inside `@media screen and (prefers-reduced-motion: no-preference)` keeps the logo 100% visible if keyframes are stripped, animations are unsupported, or the page is printed/exported to PDF.
- **Missing intrinsic dimensions / CLS:** Added `width="320" height="96"` plus `display: block; max-width: 100%; height: auto;` to prevent layout shift, inline baseline gaps, and overflow on narrow screens.

#### Accessibility
- **Missing accessible name:** Added `role="img"`, `<title id="rp-logo-title">Ridgeline Press</title>`, and `aria-labelledby="rp-logo-title"` (matching WCAG 2.5.3 since the visible text `"Ridgeline"` starts the accessible name). Added `aria-hidden="true"` to `<text>` to prevent VoiceOver/Safari from reading the name twice.
- **No reduced-motion support:** Animation and hidden start frames now run only under `@media screen and (prefers-reduced-motion: no-preference)`. Users with reduced motion enabled see the finished lockup immediately.
- **Hardcoded `#111` ink:** Switched to `currentColor` so the logo inherits light/dark theme colors and adapts cleanly in Windows Forced Colors mode (`CanvasText`).

#### Delivery & typography
- **Invalid two-root snippet (`<svg>` + sibling `<style>`):** Moved `<style>` inside `<svg>` with valid XML quoting so the snippet works as a single standalone `.svg` asset as well as inline in HTML.
- **Global selector/keyframe collisions:** Namespaced classes and keyframes under `.rp-logo*` and `rp-*` (critical because `<style>` inside an inline `<svg>` still applies document-wide).
- **Presentation attributes kept on elements:** Paint and typography attributes live directly on `<path>` and `<text>`, so even if `<style>` is blocked or stripped (email clients, vector editors, strict CSP), the static logo renders cleanly instead of falling back to a black-filled zigzag.
- **Missing `font-family` & weight:** Added an explicit sans-serif fallback stack, `font-weight="600"`, and `letter-spacing="-0.015em"` so live text doesn't collapse to the OS default serif (e.g., Times New Roman). Retained `viewBox="0 0 320 96"` while `<text>` is live so wider fallback fonts won't clip the right edge.

---

### Delivery Notes Before Shipping

- **Inline vs. `<img>`:** Inline HTML `<svg>` inherits `currentColor` and page web fonts. In `<img src="ridgeline-logo.svg">`, `currentColor` resolves to `#000` (it cannot inherit from parent HTML) and external web fonts are blocked. Avoid putting `@media (prefers-color-scheme: dark)` inside an `<img>` logo—an OS in dark mode will turn it invisible on a light-mode navbar. Ship explicit static `ridgeline-dark.svg` and `ridgeline-light.svg` files instead.
- **Strict CSP or multiple instances on one page:** If your site blocks inline `<style>` via `style-src`, or renders the logo in both header and footer, move the `<style>` rules into your shared CSS bundle and omit the inline `<style>` tag. Also ensure `id="rp-logo-title"` is unique per instance (or omit it on repeat instances).
- **Inside a home link:** Don't nest `role="img"` inside a labeled link or both names may be announced. Use:
  ```html
  <a href="/" aria-label="Ridgeline Press — Home">
    <!-- set aria-hidden="true" focusable="false" on <svg> and omit role/aria-labelledby/<title> -->
  </a>
  ```
- **Production static masters:** Convert `Ridgeline` `<text>` to outlined `<path>`s in Figma/Illustrator/Inkscape for your static exports (email, print, social previews, favicons, `<img>`). That locks glyph metrics across every OS, at which point you can tighten the `viewBox` around the actual bounds (and optionally add a tracked `PRESS` subline if you want the full name in the lockup).
- **Reveal cadence:** Play the animation once on initial hero/landing arrival rather than re-triggering it on every route change in a persistent header.
