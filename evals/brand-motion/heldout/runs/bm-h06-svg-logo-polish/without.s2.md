Here is the cleaned-up, self-contained SVG preserving the folded-ridge mountain path and `"Ridgeline"` wordmark lockup:

```xml
<svg
  class="ridgeline-logo"
  xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 320 96"
  width="320"
  height="96"
  role="img"
  aria-labelledby="ridgeline-logo-title"
>
  <title id="ridgeline-logo-title">Ridgeline Press</title>
  <style>
    .ridgeline-logo {
      display: block;
      max-width: 100%;
      height: auto;
    }

    .ridgeline-logo__ridge {
      fill: none;
      stroke: currentColor;
      stroke-width: 3;
      stroke-linecap: round;
      stroke-linejoin: miter;
      stroke-miterlimit: 3;
    }

    .ridgeline-logo__wordmark {
      fill: currentColor;
      font-family: Georgia, "Iowan Old Style", "Palatino Linotype", serif;
      font-size: 26px;
      font-weight: 400;
      letter-spacing: 0.015em;
    }

    @media screen and (prefers-reduced-motion: no-preference) {
      /* Slightly oversized gap (1.02) keeps round linecaps from leaking a dot at start */
      .ridgeline-logo__ridge {
        stroke-dasharray: 1 1.02;
        stroke-dashoffset: 1.02;
        animation: ridgeline-draw 850ms cubic-bezier(0.22, 1, 0.36, 1) both;
      }

      .ridgeline-logo__wordmark {
        opacity: 0;
        transform-box: fill-box;
        transform-origin: left center;
        animation: ridgeline-wordmark-in 520ms cubic-bezier(0.22, 1, 0.36, 1) 360ms both;
      }
    }

    @keyframes ridgeline-draw {
      0% {
        stroke-dashoffset: 1.02;
        opacity: 0;
      }
      4% {
        opacity: 1;
      }
      100% {
        stroke-dashoffset: 0;
        opacity: 1;
      }
    }

    @keyframes ridgeline-wordmark-in {
      from {
        opacity: 0;
        transform: translateY(6px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }
  </style>

  <path
    class="ridgeline-logo__ridge"
    d="M12 72 L48 22 L70 50 L92 18 L128 72"
    pathLength="1"
    fill="none"
    stroke="#111"
    stroke-width="3"
    stroke-linecap="round"
    stroke-linejoin="miter"
    stroke-miterlimit="3"
    aria-hidden="true"
  />
  <text
    class="ridgeline-logo__wordmark"
    x="144"
    y="56"
    fill="#111"
    font-family="Georgia, 'Iowan Old Style', 'Palatino Linotype', serif"
    font-size="26"
    aria-hidden="true"
  >Ridgeline</text>
</svg>
```

---

### What was fixed

**Technical & Motion**
- **Wrong `stroke-dasharray` / `stroke-dashoffset` (`240` vs. `200.95`):** The four segments total `61.61 + 35.61 + 38.83 + 64.90 ≈ 200.95` units, so `240` caused ~16.3% (~325 ms) of invisible dead time before drawing started. Switching to `pathLength="1"` with `stroke-dasharray: 1 1.02` and `stroke-dashoffset: 1.02` ties the stroke cleanly to the actual path length regardless of future path edits.
- **Disappearing mark (`fadeOut`):** `fadeOut 0.4s 2.5s forwards` erased the ridge after the reveal, leaving orphan text. Removed it so the complete lockup stays visible.
- **Broken SVG transform origin:** Without `transform-box: fill-box` and `transform-origin`, `scale(0.2)` scaled from the SVG viewport origin `(0, 0)`, flying the wordmark diagonally in from the top-left corner. Added `transform-box: fill-box; transform-origin: left center;`.
- **Unchoreographed, jarring motion:** Replaced the simultaneous 2 s `linear` draw + `scale(0.2)` zoom (2.9 s total; also triggers hinting/kerning jitter on SVG text) with a staggered **880 ms** reveal suited to a cartographic publisher: the ridge traces in (`0–850 ms`) and `"Ridgeline"` settles gently up from the baseline (`360–880 ms`, `translateY(6px) → 0`), both with `cubic-bezier(0.22, 1, 0.36, 1)`.
- **Stray `transition: all 1.5s ease`:** Removed—it added 1.5 s lag to unintended property changes (resize, theme switches, focus) and did nothing for the `@keyframes`.
- **Linecaps & joins:** Default `butt` caps cut the angled base legs unevenly at `y=72`. Using `stroke-linecap="round"` with `stroke-linejoin="miter"` (`stroke-miterlimit="3"`) keeps the folded ridge peaks crisp (tallest miter apex is `y ≈ 15.3`, safely inside `viewBox`) while cleaning up the base feet. Starting `ridgeline-draw` at `opacity: 0` plus the `1.02` gap prevents a phantom cap dot at frame 0.
- **Missing intrinsic dimensions & font stack:** Added `width="320" height="96"` and `display: block; max-width: 100%; height: auto;` to prevent container blow-up, CLS, and inline baseline gaps. Added an explicit serif fallback stack so rendering is consistent instead of defaulting to arbitrary OS fonts (which also risked right-edge clipping).

**Accessibility**
- **Missing semantics:** Added `role="img"`, `<title id="ridgeline-logo-title">Ridgeline Press</title>` as the first child, and `aria-labelledby`, plus `aria-hidden="true"` on `<path>` and `<text>` to prevent duplicate screen-reader announcements in older VoiceOver/browser pairings.
- **No `prefers-reduced-motion` support:** Moved the initial hidden state and animations inside `@media screen and (prefers-reduced-motion: no-preference)`. Users who prefer reduced motion—and print/PDF outputs or CSS-animation-blocked environments—immediately get the full settled logo instead of a blank box.
- **Hardcoded `#111` ink:** Switched CSS `stroke`/`fill` to `currentColor` (keeping `#111` as presentation-attribute fallback), so inline usage inherits light/dark site themes and respects `forced-colors` (`CanvasText`).

**Delivery & Encapsulation**
- **`<style>` moved inside `<svg>`:** The original trailing `<style>` block is discarded if saved and served as a standalone `.svg`. Putting it inside `<svg>` with XML-safe CSS (no raw `<`, `>`, or `&`) makes the file valid in both HTML5 and strict `image/svg+xml`.
- **Global namespace collisions:** Renamed `.logo-reveal`, `.ridge`, `.wordmark`, `draw`, `pop`, and `fadeOut` to `ridgeline-logo*` and `ridgeline-*`—important even when `<style>` lives inside an inline `<svg>`, because inline SVG styles still apply globally to the host HTML document.
- **Safe fallback attributes:** Kept `fill="none"`, `stroke="#111"`, `stroke-width="3"`, `fill="#111"`, `font-family`, and `font-size` on the elements themselves so the path never turns into a solid black triangle if `<style>` is stripped by a sanitizer.

---

### Before shipping
- **Inline vs. `<img>`:** When rendered via `<img src="ridgeline-logo.svg">`, `currentColor` does not inherit from the host page (it resolves to black unless hardcoded to `#111` or swapped via light/dark files), and screen readers use the `<img>`'s `alt` attribute instead of `<title>`.
- **Multiple inline instances / link wrapper:** Avoid duplicate `id="ridgeline-logo-title"` values if you inline the logo more than once on the same page (use unique IDs or `aria-label="Ridgeline Press"` on `<svg>`). Inside `<a href="/" aria-label="Ridgeline Press home">`, put `aria-hidden="true"` on the `<svg>` so the brand name isn't read twice.
- **Strict CSP:** If your site blocks inline `<style>` (`style-src` without `'unsafe-inline'`), move the CSS block into your external stylesheet.
- **Wordmark font delivery & balance:** External webfonts won't load inside an `<img>` SVG. For final production delivery, convert `"Ridgeline"` to outlined `<path>` glyphs from your brand typeface and trim the right side of `viewBox` width to match the left margin (`~10.5` units).
- **Email:** Don't rely on animated SVG in email clients; export a static PNG/SVG without the animation block.
