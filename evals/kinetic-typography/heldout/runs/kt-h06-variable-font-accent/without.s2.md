For a restrained 1.2-second title card pairing a hero display word with a compact release figure (`$49`, `2027`), treat the animation as a **calm typographic reveal**, not a layout transition.

---

### 1. Typographic properties that animate well together

Keep the active property set to **two or three compositor-friendly properties** sharing one easing curve (for example, `cubic-bezier(0.22, 1, 0.36, 1)`):

* **`opacity` + small `transform: translateY()` inside a mask**: Fade `0 → 1` while rising `8px–16px` (`~0.15em–0.25em`) out of an `overflow: hidden` or `clip-path: inset(0)` mask. This reads as editorial and crisp without feeling bouncy.
* **`clip-path: inset()` + `opacity`**: A clean baseline wipe (`inset(0 0 100% 0)` → `inset(0)`) paired with a gentle fade works well for a compact figure (`$49` / `2027`) when you want even less perceived motion than a slide.
* **Non-reflowing variable font axes (optional)**: If your display typeface is a variable font with a **Grade (`GRAD`)** axis—or a **duplexed/uniwidth `wght` axis** where glyph advance widths do not change—subtle stroke-weight emphasis (`GRAD` shifting slightly as opacity settles) pairs nicely with a masked rise.
* **Timing across 1.2 seconds**:
  * **Hero word**: `0ms → 750ms` (masked rise + fade).
  * **Release figure**: `180ms–250ms` delay, settling by `~1100–1200ms`, with a smaller travel distance (`6px–10px`) or opacity-only settle so it supports rather than competes with the hero word.

---

### 2. Properties to avoid animating

* **`font-size`**: Triggers layout reflow every frame, causes subpixel hinting jitter, and pushes adjacent elements around.
* **`letter-spacing` / `word-spacing`**: Triggers layout reflow and often snaps glyphs to integer pixels, producing visible micro-shimmer—especially on centered or right-aligned text.
* **`line-height`, `margin`, `padding`**: Reflows the vertical stack and makes neighboring lines jump.
* **Non-duplexed `font-weight` or `font-stretch`**: Static fonts snap abruptly between weights; standard variable fonts change glyph widths as weight increases, causing horizontal shift or unexpected line wraps.
* **Heavy `filter: blur()` or large `scale()`**: Expensive to rasterize, softens crisp letterforms, and usually feels theatrical rather than restrained.

---

### 3. Keeping neighboring lines (and the figure) from jumping

* **Reserve the final box from frame 0**: Never animate from `display: none` or collapse `height`/`width`. Keep the text at its final `font-size`, `line-height`, and position in normal flow, and only animate `transform`, `opacity`, or `clip-path`.
* **Mask each line cleanly**: Put the hero word and the figure in their own wrappers with `overflow: hidden` (or `clip-path`). Add a small symmetric vertical buffer (`padding-block: 0.1em; margin-block: -0.1em`) if descenders or tall figures risk clipping at the mask edge.
* **Lock numeral widths with `tabular-nums`**: Apply `font-variant-numeric: tabular-nums lining-nums` to `$49` or `2027`. Even if you aren't counting up, lining figures align cleanly with cap height, and if you *do* crossfade or roll digits, tabular widths stop `$` or neighboring digits from jittering horizontally.
* **Isolate any variable-axis change**: If you animate `GRAD` (zero width change), neighbors won't move. If you ever animate a width-changing axis, keep the line on `white-space: nowrap` in a fixed-width/height box anchored to its alignment edge so it cannot re-wrap.
* **Avoid permanent `will-change: transform`**: Only hint it during the 1.2s window (or skip it altogether) so the browser doesn't leave display type rasterized at a slightly softer bitmap scale after the animation ends.

---

### 4. Handling font-loading fallbacks

The main failure mode is a **font swap mid-animation**, which snaps glyph metrics halfway through the 1.2-second reveal.

* **Preload the critical WOFF2**: `<link rel="preload" as="font" href="..." type="font/woff2" crossorigin>` for the hero display face (and subset it if it's only used for titles/figures).
* **Metric-match the fallback font**: Pair `font-display: swap` (or `optional` if zero reflow is stricter than guaranteeing the webfont) with `@font-face` metric overrides (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`) on the fallback so the fallback occupies virtually the same line box as the webfont.
* **Gate animation start with a short font-ready race**: Wait briefly for the font before adding the `.is-ready` class that triggers the animation, capped by a short timeout (e.g., `200–300ms`):
  ```js
  const fontReady = document.fonts.load('600 4rem "HeroDisplay"');
  const timeout = new Promise((r) => setTimeout(r, 250));
  Promise.race([fontReady, timeout]).then(() => {
    card.classList.add('is-ready');
  });
  ```
  If the font loads in time, there is no swap during the reveal. If it's slow, the card still animates on schedule using the metric-matched fallback instead of stalling invisible.
* **Degrade axis animations cleanly**: Guard variable-font rules with `@supports (font-variation-settings: normal)` and only rely on `GRAD` as a secondary polish layer—`opacity` + `translateY` still works identically on any fallback font.

---

### 5. Handling reduced motion

Use **progressive enhancement** so the resting state is always visible and motion is opt-in:

* **Default to the final settled state** (`opacity: 1; transform: none;`).
* **Gate spatial motion behind `@media (prefers-reduced-motion: no-preference)`**: Keep `translateY`, `clip-path` wipes, and any digit rolling strictly inside `no-preference`.
* **Under `@media (prefers-reduced-motion: reduce)`**: Remove all spatial travel and counting/rolling effects. Either render the final frame immediately, or use a brief, calm opacity-only fade (`150–250ms`). If JavaScript drives timing or digit updates, check `window.matchMedia('(prefers-reduced-motion: reduce)').matches` and jump straight to the final value (`$49` / `2027`).

---

### Minimal reference pattern

```css
.title-card {
  display: grid;
  gap: 0.5rem;
}

.line-mask {
  overflow: hidden;
  padding-block: 0.1em;
  margin-block: -0.1em;
}

.hero-word {
  font-family: "HeroDisplay", "HeroDisplay Fallback", system-ui, sans-serif;
  line-height: 1.05;
}

.release-figure {
  font-variant-numeric: tabular-nums lining-nums;
  line-height: 1.1;
}

@media (prefers-reduced-motion: no-preference) {
  .title-card .hero-word,
  .title-card .release-figure {
    opacity: 0;
  }

  .title-card.is-ready .hero-word {
    animation: rise-in 750ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  .title-card.is-ready .release-figure {
    animation: rise-in-subtle 900ms cubic-bezier(0.22, 1, 0.36, 1) 220ms forwards;
  }
}

@media (prefers-reduced-motion: reduce) {
  .title-card.is-ready .hero-word,
  .title-card.is-ready .release-figure {
    animation: fade-only 200ms ease-out forwards;
  }
}

@keyframes rise-in {
  from { opacity: 0; transform: translateY(0.22em); }
  to   { opacity: 1; transform: translateY(0); }
}

@keyframes rise-in-subtle {
  from { opacity: 0; transform: translateY(0.12em); }
  to   { opacity: 1; transform: translateY(0); }
}

@keyframes fade-only {
  from { opacity: 0; }
  to   { opacity: 1; }
}
```
