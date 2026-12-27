*Assumptions: adult audience, Latin script, web/CSS delivery, sound may be off, and system `prefers-reduced-motion` is honored.*

### 1.2-second timing budget (so it stays readable)
Calculate readability on the **clean hold alone**, not the total 1.2 s:
- **Hold on final frame (cut/poster end):** `0.25 s` enter (or `0.22 s` word + `0.06 s` stagger for the figure, settled by `0.28 s`) + **`0.92–0.95 s` clean hold** + `0.00 s` exit.
- **If it must also exit inside 1.2 s:** `0.20 s` enter + **`0.85 s` clean hold** + `0.15 s` exit. Keep clean hold at or above the `~0.83 s` minimum floor so the price/year doesn't register as a flash.

---

### Typographic properties that work well together
Pick **one primary lever** (plus optional `opacity`):
- **Masked short rise + opacity:** `translateY(0.25em–0.5em)` (roughly `8–20px`) inside a padded `clip-path` or `overflow: hidden` mask paired with `opacity: 0 → 1` on a crisp ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`). Compositor-only, calm, and architectural.
- **Variable-font `GRAD` (grade) + opacity (or subtle rise):** If your display font supports a `GRAD` axis, animating `GRAD` shifts stroke heaviness without changing glyph advance widths—ideal for a restrained editorial feel.
- **Narrow `wght` or `opsz` sweep alone (hero word only):** A modest weight shift (e.g., `500 → 650`) on the isolated hero word, paired at most with a quiet opacity fade on the release figure (`$49` / `2027`).
- **Compact figure treatment:** Reveal `$49` or `2027` whole (either simultaneously or `60–80 ms` after the hero word) using the same subtle rise/fade, or step cleanly across 2–3 discrete values.

---

### Properties and habits to avoid
- **Stacking multiple axes:** Never combine position + `scale(0)` + rotation + `letter-spacing` sweep + blur + color/shimmer on one card. It obscures letterforms during a 1.2 s window.
- **Layout-reflowing animations on unconstrained text:** Avoid animating `font-size`, wide `letter-spacing` sweeps, or broad `font-weight` / `wdth` ranges inline—they recalculate line boxes every frame.
- **Interpolating bogus numbers:** Don't tween `$49` through `$48.37` or `2027` through blurry rapid digits; numbers readers need to remember must land cleanly.
- **Character-by-character splitting:** Unnecessary for a single restrained hero word + figure; it risks breaking kerning, ligatures, shaped scripts, and screen-reader output unless wrapped with intact `aria-label` / `.sr-only` text.
- **Tight masks (`line-height: 1.0` + `overflow: hidden`):** Shears descenders (`g, j, p, q, y`) and upper accents.
- **Invisible initial state (`opacity: 0` in base CSS):** Leaves a blank card if JS fails, pauses, or a screenshot captures `t=0`.

---

### How to keep neighboring lines and elements from jumping
1. **Stick to compositor properties by default:** `transform`, `opacity`, and `clip-path` do not trigger layout reflow, so nothing beside or below moves.
2. **Isolate and reserve bounds if animating variable axes:** Put the hero word on its own row or `inline-block`/grid cell with a fixed `height` and `min-width` sized to the widest/heaviest keyframe (or stack a `visibility: hidden; aria-hidden="true"` copy set at the peak weight/width in the same CSS Grid cell to lock dimensions).
3. **Prefer `GRAD` over `wght`/`wdth`:** `GRAD` alters visual weight while keeping character widths identical across frames.
4. **Lock figure metrics with `tabular-nums`:** Apply `font-variant-numeric: tabular-nums` to `$49` / `2027` (and keep decimal formatting consistent) so digits never jitter horizontally.
5. **Pad mask wrappers without shifting layout rhythm:** Use `line-height: 1.15–1.25` and balance inner padding with equal negative margin (`padding-block: 0.12em 0.22em; margin-block: -0.12em -0.22em;`), or use `clip-path: inset(-0.1em 0 -0.2em 0)`.

---

### Font-loading fallbacks
- **Visible by default:** Render semantic HTML at full opacity and contrast before any font or script loads.
- **Gate variable-axis motion on verified font load:** Wait for `document.fonts.ready` and confirm the variable face actually loaded (e.g., `document.fonts.check('600 48px "DisplayVar"')`) before adding a class that animates `font-variation-settings`. System fallback fonts lack custom axes and snap abruptly between discrete weights (`400 → 700`), causing a harsh jump.
- **Fallback gracefully to compositor motion:** If the custom font isn't ready when the card triggers, skip the variable-axis sweep and run only the short `translateY` + `opacity` reveal.
- **Reduce swap jump:** Define metric overrides (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`) on the fallback `@font-face` so the card's line box doesn't shift if the webfont swaps in late.

---

### Reduced motion (`prefers-reduced-motion: reduce`)
- **Remove all spatial and axis motion:** Disable slides, clip wipes, staggers, scale changes, blurs, and `font-variation-settings` sweeps.
- **Keep timing and contrast intact:** Render both the hero word and release figure immediately at full contrast and final settled weight (or use at most a brief, calm opacity fade if a timed cut between cards requires a transition). Never shorten the readable hold or remove contrast scrims/plates under reduced motion.

```css
.card {
  display: grid;
  gap: 0.25rem;
}

.mask {
  overflow: hidden;
  line-height: 1.2;
  padding-block: 0.12em 0.22em;
  margin-block: -0.12em -0.22em;
}

/* Visible at t=0 and without JS */
.hero-word,
.release-figure {
  display: block;
  opacity: 1;
  transform: none;
}

.release-figure {
  font-variant-numeric: tabular-nums;
}

@media (prefers-reduced-motion: no-preference) {
  .is-animating .hero-word {
    animation: rise-in 0.24s cubic-bezier(0.22, 1, 0.36, 1) both;
  }

  /* Only run variable-axis sweep when JS confirms the variable font loaded */
  .is-animating.has-var-font .hero-word {
    animation:
      rise-in 0.24s cubic-bezier(0.22, 1, 0.36, 1) both,
      grade-settle 0.28s cubic-bezier(0.22, 1, 0.36, 1) both;
  }

  .is-animating .release-figure {
    animation: rise-in 0.22s cubic-bezier(0.22, 1, 0.36, 1) 0.06s both;
  }
}

@keyframes rise-in {
  from { transform: translateY(0.45em); opacity: 0; }
  to   { transform: translateY(0);      opacity: 1; }
}

@keyframes grade-settle {
  from { font-variation-settings: "GRAD" -35; }
  to   { font-variation-settings: "GRAD" 0; }
}

@media (prefers-reduced-motion: reduce) {
  .is-animating .hero-word,
  .is-animating .release-figure {
    animation: none;
    transform: none;
    opacity: 1;
    font-variation-settings: "GRAD" 0;
  }
}
```
