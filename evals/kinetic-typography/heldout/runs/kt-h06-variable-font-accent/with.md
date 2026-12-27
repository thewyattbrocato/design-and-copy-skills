*Assumptions: adult audience, Latin script, web/CSS delivery, sound may be off, `prefers-reduced-motion` honored.*

### Timing budget (1.2 s total)
Budget reading time from the **clean hold** (when both the word and figure are completely settled), not the full 1.2 s:
- **Enter:** `0.20–0.25 s` (simultaneous, or a tight `50–80 ms` offset so both tokens settle by `~0.30 s`).
- **Clean hold:** `≥ 0.83 s` (the minimum readable hold floor, especially important for recallable figures like `$49` or `2027`).
- **Exit:** `0.00 s` (hold on end frame or crisp cut on beat). If the card must also fade out within 1.2 s, cap enter at `0.20 s` and exit at `0.15 s` so the clean hold stays at `0.85 s`.

---

### 1. Typographic properties that work well together
Pick **one primary motion lever** (plus optional `opacity`) with a clean ease-out curve:

- **Masked short rise + `opacity` (safest default):** Translate `8–24px` (`~0.25–0.6em`) upward out of a padded `clip-path` or `overflow: hidden` mask while fading `opacity: 0 → 1`. Both properties are compositor-friendly and keep letterforms crisp.
- **Variable-font `GRAD` (grade) + `opacity` (or short rise):** `GRAD` changes perceived stroke weight without altering glyph advance widths, giving typographic weight to the hero word with zero horizontal reflow.
- **Subtle `wght` (weight) within a narrow range + `opacity`:** Viable on the isolated hero word *only* when the container has reserved bounds (see below) and the variable font is confirmed loaded.
- **Companion figure (`$49`, `2027`):** Reveal the figure whole with the same restrained rise/fade, or step cleanly across discrete values. Pair with `font-variant-numeric: tabular-nums`.

---

### 2. Properties and habits to avoid
- **Stacking multiple axes:** Never combine position + `scale(0)` + rotation + `letter-spacing` + heavy blur + shimmer on one title. It obscures letterforms during a short 1.2 s window.
- **Layout-mutating sweeps on unisolated text:** Avoid animating `font-size`, `letter-spacing`, `line-height`, wide `font-weight` jumps, or `wdth` (width) where glyphs push neighboring text or wrap mid-motion.
- **Fake intermediate numbers:** Do not tween prices or years through bogus fractional values (e.g., `$48.37 → $49` or `2026.4 → 2027`).
- **Character-by-character splitting:** Unnecessary for a restrained title card, wastes enter time inside 1.2 s, risks breaking kerning/ligatures and screen-reader announcements, and must never be used on connected/shaped scripts.
- **Hidden-by-default base CSS:** Do not ship `opacity: 0` or `scale(0)` in base styles waiting on JS; if scripts fail, pause, or print, the title disappears.

---

### 3. Keeping neighboring lines from jumping
- **Prefer `GRAD` over `wght`/`wdth`:** If you want stroke emphasis, `GRAD` preserves character widths so nothing beside or below reflows.
- **Isolate and reserve bounds:** Put the animated hero word on its own line or `inline-block`/grid track with an explicit `min-width` and fixed `block-size` (height) sized to the widest/heaviest keyframe.
- **Lock numeral widths:** Apply `font-variant-numeric: tabular-nums` to `$49` or `2027` so digits share uniform advance widths.
- **Pad masks without shifting layout rhythm:** Masks need room for descenders (`g, j, p, q, y`) and diacritics. Use `line-height: 1.15–1.25` and balance inner mask padding with matching negative margins (`padding-block: 0.12em 0.22em; margin-block: -0.12em -0.22em;`), or use `clip-path: inset(-0.1em 0 -0.2em 0)` which adds no box geometry.
- **Stick to compositor properties:** Driving motion with `transform`, `opacity`, and `clip-path` avoids per-frame layout recalculation entirely.

---

### 4. Font-loading fallbacks
- **Render visible text immediately:** Base HTML/CSS should display the full hero word and figure legibly at `t=0`, even before web fonts or JS finish loading.
- **Gate variable-axis motion on font readiness:** Fallback system fonts rarely support custom variable axes (`GRAD`, continuous `wght`, `wdth`) and will either ignore the animation or snap abruptly between discrete weights (e.g., `400 → 700`), causing a sudden width jump.
  - Check `document.fonts.ready` and confirm the specific variable family loaded (`document.fonts.check('1em "YourVariableFont"')`) before adding the class that triggers axis motion.
  - If the variable font fails or times out, fall back to a compositor-only reveal (`opacity` + short `translateY`).
- **Prevent swap reflow:** Use metric-matched fallback descriptors (`size-adjust`, `ascent-override`, `descent-override` in `@font-face`) alongside reserved container dimensions so a late font swap does not shift the figure or neighboring lines.

---

### 5. Reduced motion (`prefers-reduced-motion: reduce`)
- **Opt into motion progressively:** Wrap entrance keyframes inside `@media (prefers-reduced-motion: no-preference)` so reduced-motion users (and no-JS environments) get immediate, full-contrast text by default.
- **Remove movement and axis sweeps:** Under `prefers-reduced-motion: reduce`, disable translations, clip wipes, staggers, and variable-font axis transitions.
- **Keep timing and clarity intact:** Preserve the full 1.2 s readable hold (do not cut the card short), keep any contrast scrim/plate active, and if a hard appearance feels abrupt between cards, use at most a brief, calm `opacity` fade (`~150 ms`).

---

### Reference CSS pattern

```css
.title-card {
  display: inline-grid;
  gap: 0.25em;
}

.title-mask {
  overflow: hidden;
  line-height: 1.2;
  padding-block: 0.12em 0.22em;
  margin-block: -0.12em -0.22em;
}

/* Visible and legible at t=0 by default */
.hero-word {
  display: inline-block;
  min-width: 8ch; /* reserve widest keyframe width if animating wght */
  opacity: 1;
  transform: none;
}

.release-figure {
  display: inline-block;
  font-variant-numeric: tabular-nums;
  opacity: 1;
  transform: none;
}

@media (prefers-reduced-motion: no-preference) {
  .title-card.is-animating .hero-word {
    animation: card-rise 0.24s cubic-bezier(0.22, 1, 0.36, 1) both;
  }

  .title-card.is-animating .release-figure {
    animation: card-rise 0.22s cubic-bezier(0.22, 1, 0.36, 1) 0.06s both;
  }

  /* Only applied after document.fonts.check(...) confirms the variable font */
  .title-card.is-animating.has-var-font .hero-word {
    animation:
      card-rise 0.24s cubic-bezier(0.22, 1, 0.36, 1) both,
      grade-settle 0.26s ease-out both;
  }
}

@keyframes card-rise {
  from {
    transform: translateY(0.45em);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@keyframes grade-settle {
  from { font-variation-settings: "GRAD" -40; }
  to   { font-variation-settings: "GRAD" 0; }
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
