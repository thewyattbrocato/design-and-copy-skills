Here is the cleaned-up logo reveal. It keeps your exact folded-ridge polyline and wordmark concept, fixes the geometry/animation/accessibility bugs, and is valid both as a standalone `.svg` file and inlined in HTML.

### Cleaned-up SVG (with scoped CSS)

```xml
<svg
  class="rp-logo"
  xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 320 96"
  width="320"
  height="96"
  role="img"
  aria-labelledby="ridgeline-logo-title"
  focusable="false"
>
  <title id="ridgeline-logo-title">Ridgeline Press</title>

  <style>
    .rp-logo {
      display: block;
      max-width: 100%;
      height: auto;
    }

    @media (prefers-reduced-motion: no-preference) {
      .rp-logo__ridge {
        stroke-dasharray: 100;
        animation: rp-ridge-draw 0.75s cubic-bezier(0.65, 0, 0.35, 1) backwards;
      }

      .rp-logo__wordmark {
        animation: rp-text-rise 0.5s cubic-bezier(0.22, 1, 0.36, 1) 0.32s backwards;
      }

      .rp-logo__sub {
        animation: rp-text-rise 0.45s cubic-bezier(0.22, 1, 0.36, 1) 0.48s backwards;
      }
    }

    @keyframes rp-ridge-draw {
      0% {
        stroke-dashoffset: 100;
        opacity: 0;
      }
      1% {
        opacity: 1;
      }
      100% {
        stroke-dashoffset: 0;
        opacity: 1;
      }
    }

    @keyframes rp-text-rise {
      0% {
        opacity: 0;
        transform: translateY(6px);
      }
      100% {
        opacity: 1;
        transform: translateY(0);
      }
    }
  </style>

  <g aria-hidden="true">
    <path
      class="rp-logo__ridge"
      transform="translate(12 3)"
      d="M12 72 L48 22 L70 50 L92 18 L128 72"
      pathLength="100"
      fill="none"
      stroke="currentColor"
      stroke-width="3"
      stroke-linecap="round"
      stroke-linejoin="round"
    />
    <text
      class="rp-logo__wordmark"
      x="160"
      y="50"
      fill="currentColor"
      font-family="Georgia, 'Iowan Old Style', 'Palatino Linotype', serif"
      font-size="30"
      font-weight="400"
    >Ridgeline</text>
    <text
      class="rp-logo__sub"
      x="161"
      y="71"
      fill="currentColor"
      font-family="system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
      font-size="10"
      font-weight="600"
      letter-spacing="2.8"
    >PRESS</text>
  </g>
</svg>
```

---

### What was fixed

**Technical & animation bugs**
- **Disappearing mark:** Removed `fadeOut 0.4s 2.5s forwards`, which permanently erased the ridge after 2.9s and left an orphaned wordmark. The reveal now settles on the complete lockup.
- **Wrong path length (`240` vs `~201`):** `M12 72 L48 22 L70 50 L92 18 L128 72` is `61.61 + 35.61 + 38.83 + 64.90 ≈ 200.95` units long. Hardcoding `240` added ~39 units of invisible slack (~325 ms of dead air at the start of the 2s linear draw). Setting `pathLength="100"` with `stroke-dasharray: 100` removes geometry coupling altogether.
- **Start-cap dot flicker:** Adding `stroke-linecap="round"` and `stroke-linejoin="round"` softens the peaks cleanly, and the `0% { opacity: 0 } → 1% { opacity: 1 }` step prevents a stray round dot from appearing at the start point before the stroke begins moving.
- **Broken SVG `transform: scale(0.2)` origin:** On SVG elements, `transform-origin` defaults to the viewport origin `(0, 0)` unless paired with `transform-box: fill-box`. Scaling from `0.2` also dragged the wordmark diagonally across the ridge and felt bouncy for a map publisher. Replaced with a crisp `translateY(6px)` rise + fade.
- **Harmful `transition: all 1.5s ease`:** Removed. It did nothing for the keyframes and caused sluggish transitions across every property on resize or theme changes.
- **Timing & easing:** Replaced `2s linear` + simultaneous `2s` wordmark pop (2.9s total) with a choreographed **0.93s** sequence: ridge draws (`0–0.75s`), `Ridgeline` rises as the line clears the valley (`0.32–0.82s`), and `PRESS` settles last (`0.48–0.93s`).
- **Invisible default state:** The original set `.wordmark { opacity: 0 }` and `.ridge { stroke-dashoffset: 240 }` unconditionally, hiding the logo whenever CSS animations don't run (reduced motion, print, blocked styles). Base state is now 100% visible, and animations use `backwards` fill inside `@media (prefers-reduced-motion: no-preference)`.
- **Incomplete brand name & optical alignment:** Added `PRESS` (literal uppercase for SVG 1.1 compatibility), shifted the ridge `+12, +3` to balance horizontal/vertical padding inside `320 × 96`, and optically nudged `PRESS` `+1px` to align `P`'s stem under `R`.

**Accessibility bugs**
- **Missing accessible name/role:** Added `role="img"`, `aria-labelledby="ridgeline-logo-title"`, and a first-child `<title>` reading `"Ridgeline Press"`, with `aria-hidden="true"` on the visual `<g>` so screen readers announce the brand cleanly once instead of reading fragmented nodes.
- **No reduced-motion support:** Motion is now strictly opt-in via `@media (prefers-reduced-motion: no-preference)`; users with `prefers-reduced-motion: reduce` see the finished static logo immediately (avoiding the triggering `scale(0.2 → 1)` zoom).
- **Hardcoded `#111`:** Switched to `currentColor` so inline usage inherits high-contrast theme colors on both light and dark surfaces.
- **`focusable="false"`:** Prevents accidental keyboard tab stops in older user agents when placed inside links or buttons.

**Delivery & packaging bugs**
- **`<style>` outside `<svg>`:** Moved `<style>` inside `<svg>` so the snippet is a valid single-root `.svg` file.
- **Global namespace collisions:** Prefixed all classes (`rp-logo*`) and keyframes (`rp-*`) so inlining won't collide with `.ridge`, `draw`, `pop`, or `fadeOut` elsewhere on a page.
- **Missing `width`/`height`:** Added `width="320" height="96"` to prevent layout shift (CLS) and collapse inside flex containers; `max-width: 100%; height: auto;` keeps it responsive.
- **Missing font stacks & fallback attributes:** Added editorial serif (`Georgia` stack) and geometric sans fallback stacks, plus core presentation attributes (`fill`, `stroke`, `font-size`, `letter-spacing="2.8"`) directly on elements so the logo still renders coherently if `<style>` is stripped.

---

### Production delivery checklist

- **Standalone `<img>` vs inline HTML:** `currentColor` works when inlined in HTML, but an `<img src="ridgeline-logo.svg">` cannot inherit the page's text color. For external file delivery, export separate ink variants (e.g., `#16201e` dark ink and `#f2f4f2` light ink) and swap them via `<picture>` + `prefers-color-scheme` rather than baking `@media (prefers-color-scheme: dark)` into an inline SVG (which would turn white on a light site if the OS is in dark mode).
- **Strict Content Security Policy (CSP):** If your site blocks inline `<style>` tags (`style-src` without `'unsafe-inline'`), move the `<style>` rules into your external stylesheet when inlining the SVG.
- **Multiple inline instances / link wrapping:** If the inline SVG appears more than once on a page (e.g., header and footer), give each `<title>` a unique `id` (or use `aria-label="Ridgeline Press"` directly on `<svg role="img">`). If wrapped inside `<a href="/" aria-label="Ridgeline Press home">`, put `aria-hidden="true"` on the `<svg>` to avoid duplicate announcements.
- **Outline text for final brand files:** Live `<text>` renders slightly differently across OS font engines and email/PDF viewers. For final master delivery, convert `"Ridgeline"` and `"PRESS"` to outlined `<path>` glyphs (keeping `<title>` for accessibility).
- **Additional assets to export alongside this:**
  - **Static SVG** (no `<style>`/animation) for print, PDFs, and press kits, plus a **2× PNG** fallback for email clients that strip SVG.
  - **Mark-only small variant** (just the ridge inside a square `viewBox`, heavier `stroke-width` around `4.5–6`) for favicons and mobile headers under ~110px wide, where `PRESS` becomes illegible.
- **Older Safari precision fallback:** If you ever spot a 1px gap at the end of the finished ridge stroke in older WebKit builds due to `pathLength="100"` float rounding, bump `stroke-dasharray: 100` to `101`.
