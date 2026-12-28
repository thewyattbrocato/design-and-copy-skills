*Assumptions: adult audience, Latin script, CSS/web delivery, sound may be off, `prefers-reduced-motion` honored.*

### 1. Timing check for a 1.2-second card
Budget reading time from **clean hold** (settled, still text), not total duration:
- **Enter:** `0.22–0.32 s` (ease-out; if the release figure trails the hero word, keep stagger tight at `60–80 ms` so both settle by `~0.35 s`).
- **Clean hold:** `>= 0.83 s` minimum readability floor. If the card stays on its settled frame (`0.00 s` exit), `0.32 s` enter leaves `0.88 s` clean hold. If it must also exit inside `1.2 s`, use a crisp cut (`0.00 s`) or `<= 0.15 s` exit and `<= 0.22 s` enter—any slower transition drops clean hold below the `~0.83 s` floor, which feels like a flash rather than a readable price or year.

---

### 2. Typographic properties that animate well together
Pick **one primary lever plus optional opacity**—two levers max:

- **Short vertical slide + opacity (`transform: translateY(0.25em–0.55em)` + `opacity`):** Compositor-friendly, zero layout reflow, calm editorial feel.
- **Mask / `clip-path` reveal + short rise:** Clean and architectural when paired with descender clearance (see §4).
- **Variable-font `GRAD` (grade) + subtle opacity:** `GRAD` thickens strokes without altering glyph advance widths, giving typographic weight shift with zero reflow.
- **Narrow variable-font `wght` swing (isolated):** Only if the typeface has a continuous `wght` axis, the range is restrained (e.g., `450 -> 600`), and the word sits in a reserved bounding box.
- **Whole-block hero word + whole release figure:** Reveal the hero word as a single block and reveal `$49` / `2027` whole (or step through discrete values if counting). Keep the DOM text intact for screen readers (`aria-label` or `.sr-only` if you ever split fragments, and never split shaped/ligatured scripts by character).

---

### 3. Typographic properties to avoid
- **Reflow-triggering properties:** `font-size`, `line-height`, `letter-spacing` (wide tracking sweeps), `word-spacing`, and broad `wdth` or un-isolated `wght` sweeps. They recalculate layout every frame and jitter neighboring elements.
- **Stacked expressive effects:** Combining translation + `scale(0)`/bounce + `rotate` + `filter: blur()` + tracking + color/shimmer on one card. (If scale or blur is ever used alone, keep it minimal—e.g., `scale(0.96) -> 1` or `blur(<= 4px) -> 0`.)
- **Interpolating bogus numeric figures:** Never tween a price or year through meaningless intermediate decimals (e.g., `$48.37` on the way to `$49`).
- **Invisible default state:** Never ship base CSS with `opacity: 0` or `scale(0)` waiting on JS; if scripts stall, print, or capture `t=0`, the title disappears.

---

### 4. Keeping neighboring lines from jumping
- **Use non-reflowing motion first:** `transform`, `opacity`, `clip-path`, and variable `GRAD` do not alter box geometry.
- **Isolate and reserve bounds:** Place the hero word and release figure on their own rows or grid tracks with explicit `min-height` / `min-width` sized for the widest/heaviest keyframe so sibling lines above, beside, or below cannot shift.
- **Lock figure widths with `tabular-nums`:** Apply `font-variant-numeric: tabular-nums` (and consistent decimal places, if any) to `$49` or `2027` so every digit shares the same advance width and never nudges currency symbols or adjacent text.
- **Pad masked wrappers without breaking rhythm:** Avoid tight `line-height: 1.0` inside `overflow: hidden`, which shears descenders (`g, j, p, q, y`) and diacritics. Use `line-height: 1.15–1.25` and compensating vertical padding (`padding-block: 0.12em 0.22em; margin-block: -0.12em -0.22em;`) or `clip-path: inset(-0.1em 0 -0.2em 0)`.

---

### 5. Font-loading fallbacks
- **Paint visible text immediately:** Render semantic HTML visibly in the fallback font (`font-display: swap`) instead of hiding the card while webfonts load.
- **Gate variable-axis motion on actual font load:** Wait for `document.fonts.ready` and verify the variable face loaded (e.g., `document.fonts.check(...)` toggling a `.vf-loaded` class) before animating `font-variation-settings`. System fallback fonts lack custom variable axes and will either ignore the axis or snap harshly between discrete weights (e.g., `400` to `700`).
- **Metric-match the fallback and degrade gracefully:** Use `@font-face` metric overrides (`size-adjust`, `ascent-override`, `descent-override`) on the fallback so font swap does not shift neighboring lines. If the variable font fails to load, fall back to the compositor-only `translateY` + `opacity` entrance (or static text).

---

### 6. Reduced motion (`prefers-reduced-motion: reduce`)
- **Remove spatial and axis motion:** Disable slides, clip-path wipes, staggers, scale pops, blurs, and variable-font axis sweeps.
- **Render immediate, full-contrast text:** Show both the hero word and the release figure at `opacity: 1` immediately (or use a brief, calm opacity fade only if a timed multi-cue transition requires it).
- **Preserve hold time and legibility:** Keep the full readable hold intact (do not cut the card short) and never strip contrast plates, scrims, or safe margins under reduced motion.

---

### Reference CSS pattern

```css
.title-card {
  display: grid;
  gap: 0.25rem;
}

.title-mask {
  overflow: hidden;
  line-height: 1.2;
  padding-block: 0.12em 0.22em;
  margin-block: -0.12em -0.22em;
}

/* Visible by default (safe for t=0, no-JS, print, and reduced motion) */
.hero-word,
.release-figure {
  display: inline-block;
  opacity: 1;
  transform: none;
}

.release-figure {
  font-variant-numeric: tabular-nums;
  min-width: 4ch; /* reserve width for "$49" / "2027" */
}

@media (prefers-reduced-motion: no-preference) {
  .title-card.is-animating .hero-word {
    animation: card-rise 280ms cubic-bezier(0.22, 1, 0.36, 1) both;
  }

  .title-card.is-animating .release-figure {
    animation: card-rise 260ms cubic-bezier(0.22, 1, 0.36, 1) 70ms both;
  }

  /* Optional: only animate GRAD once the variable font is verified loaded */
  .title-card.is-animating.vf-loaded .hero-word {
    animation: card-rise-grade 300ms cubic-bezier(0.22, 1, 0.36, 1) both;
  }
}

@keyframes card-rise {
  from { transform: translateY(0.45em); opacity: 0; }
  to   { transform: translateY(0);      opacity: 1; }
}

@keyframes card-rise-grade {
  from { transform: translateY(0.45em); opacity: 0; font-variation-settings: "GRAD" -25; }
  to   { transform: translateY(0);      opacity: 1; font-variation-settings: "GRAD" 0; }
}

@media (prefers-reduced-motion: reduce) {
  .title-card.is-animating .hero-word,
  .title-card.is-animating .release-figure {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```
