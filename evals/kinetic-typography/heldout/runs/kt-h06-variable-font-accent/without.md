For a restrained 1.2-second title card with one hero display word and a compact release figure (such as `$49` or `2027`), the goal is to create a single, composed arrival with zero layout shift and crisp typography on every frame.

---

### 1. Typographic properties that animate well together

Stick to **compositor-driven reveals** paired with at most **one subtle variable-font axis**:

- **Masked `transform: translateY()` + `opacity`** *(primary motion)*: Clip each text line in a mask and rise it a short distance (`0.15em–0.25em` → `0`) while fading in (`0` → `1`). This feels architectural rather than bouncy.
- **Variable font `GRAD` (Grade) axis** *(best typographic accent)*: `GRAD` increases stroke weight without changing glyph advance widths, so the word subtly gains visual presence with **zero horizontal reflow**.
- **Variable `wght` (Weight) or `opsz` (Optical Size)** *(only if `GRAD` is unavailable)*: Keep the range tight (e.g., `500 → 650`) and isolate the hero word on its own line so minor width expansion cannot push other elements.
- **Numeric formatting (`tabular-nums lining-nums`)** *(for the figure)*: Not animated itself, but required if `$49` or `2027` rolls, ticks, or crossfades so digits share identical widths and cap-height alignment.

**Suggested 1.2s choreography:**
- **`0.00s – 0.75s` (Hero word):** Masked `translateY(0.2em → 0)` + `opacity(0 → 1)` with a decisive deceleration curve like `cubic-bezier(0.16, 1, 0.3, 1)` (optional subtle `GRAD` settle).
- **`0.25s – 1.05s` (Release figure):** Overlapping stagger with a tighter rise (`translateY(0.12em → 0)`) + `opacity(0 → 1)` (or a single-step masked digit reveal) so the eye lands on the figure second.
- **`1.05s – 1.20s` (Settle):** Final tail of the easing curve brings everything to complete rest.

---

### 2. Typographic properties to avoid animating

- **`font-size`:** Forces layout recalculation every frame, causes subpixel hinting jitter, and pushes adjacent elements. (If you need subtle scale, use `transform: scale(0.97 → 1)` on an isolated layer—never scale *above* `1` or glyphs can rasterize softly.)
- **`line-height`:** Directly mutates block height and causes neighboring lines to jump vertically.
- **`letter-spacing` (`tracking`):** Recalculates line width every frame, jitters visibly on standard-DPI screens, and risks mid-animation line wrapping on narrow viewports.
- **Discrete (non-variable) `font-weight`:** Snaps abruptly between static weights (`400` → `700`) instead of interpolating.
- **Variable `wdth` (Width):** Dramatically alters horizontal measure and shifts inline or flex siblings.
- **`filter: blur()` or heavy `text-shadow` animations:** Expensive to repaint on large display type and softens crisp letterforms.

---

### 3. Keeping neighboring lines from jumping

1. **Animate compositor-only properties whenever possible:** `transform`, `opacity`, and `clip-path` never trigger layout reflow for sibling lines.
2. **Use `overflow: clip` instead of `overflow: hidden` on line masks:** `overflow: hidden` alters inline-block baseline alignment and creates a scroll container; `overflow: clip` masks the rising text while preserving text baselines (and lets you add `overflow-clip-margin` if tall ascenders or descenders need breathing room).
3. **Lock line metrics and track sizes:** Give the hero word and release figure explicit, unitless `line-height` values, `white-space: nowrap` (with fluid `clamp()` sizing so they never wrap mid-flight), and dedicated CSS Grid/Flex tracks rather than relying on intrinsic height changes.
4. **Reserve width for the release figure:** Apply `font-variant-numeric: tabular-nums lining-nums` and a `min-width` in `ch` units (e.g., `min-width: 4ch` for `2027`) if digits change during the reveal.
5. **Isolate variable-axis paint/layout:** If you animate `wght` instead of `GRAD`, center or isolate the word inside its own fixed-height grid cell and apply `contain: layout style` so width changes stay contained.

---

### 4. Font-loading fallbacks

A webfont swapping in halfway through a 1.2s animation will snap glyph metrics and break the illusion.

- **Preload and subset:** `<link rel="preload" as="font" type="font/woff2" crossorigin>` for the display face, subsetted to the needed character set.
- **Define a metric-matched fallback `@font-face`:** Use `size-adjust`, `ascent-override`, `descent-override`, and `line-gap-override` so the system fallback occupies the exact same vertical box as the webfont (eliminating CLS).
- **Gate the animation briefly with `document.fonts.load()` + timeout:** Wait up to `~150–250ms` for the display font before adding the `.is-animating` class.
  - If it loads in time, play the full animation (including any variable axis).
  - If it times out, run **only** the `opacity` + `translateY` reveal on the metric-matched fallback and skip variable-axis keyframes.
  - Pair with `font-display: optional` if you want to guarantee no late swap occurs after the card settles on slow connections, or `font-display: swap` if brand typography must always appear once loaded.
- **Guard variable axes with `@supports (font-variation-settings: normal)`** so static fallback fonts never attempt broken weight interpolation.

---

### 5. Reduced motion (`prefers-reduced-motion`)

- **Default to visible, animate as progressive enhancement:** Never trap text at `opacity: 0` when motion is disabled or JS fails. Scope the starting offset and keyframes inside `@media (prefers-reduced-motion: no-preference)`.
- **Remove displacement and axis morphing under `reduce`:** Under `@media (prefers-reduced-motion: reduce)`, strip `translateY`, digit rolling, and variable-axis animation. Either render the final state immediately (`animation: none`) or use a single, short `opacity`-only crossfade (`200ms ease-out`, no stagger delay).

---

### Minimal reference pattern

```css
.title-card {
  display: grid;
  grid-template-columns: auto auto;
  align-items: baseline;
  gap: 0.75rem;
  contain: layout style;
}

.line-mask {
  overflow: clip;
  overflow-clip-margin: 0.1em; /* protects ascenders/descenders */
}

.hero-word,
.release-figure {
  display: inline-block;
  line-height: 1.05;
  white-space: nowrap;
}

.release-figure {
  font-variant-numeric: tabular-nums lining-nums;
  min-width: 4ch; /* e.g. for "2027" */
}

@media (prefers-reduced-motion: no-preference) {
  .title-card.is-ready .hero-word {
    animation: rise-in 750ms cubic-bezier(0.16, 1, 0.3, 1) both;
  }

  .title-card.is-ready .release-figure {
    animation: rise-in-tight 800ms cubic-bezier(0.16, 1, 0.3, 1) 250ms both;
  }
}

@keyframes rise-in {
  from { opacity: 0; transform: translateY(0.2em); }
  to   { opacity: 1; transform: translateY(0); }
}

@keyframes rise-in-tight {
  from { opacity: 0; transform: translateY(0.12em); }
  to   { opacity: 1; transform: translateY(0); }
}

@media (prefers-reduced-motion: reduce) {
  .title-card.is-ready .hero-word,
  .title-card.is-ready .release-figure {
    animation: fade-only 200ms ease-out both;
  }
}

@keyframes fade-only {
  from { opacity: 0; }
  to   { opacity: 1; }
}
```
