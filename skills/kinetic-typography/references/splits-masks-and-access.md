# Splits, masks, variable fonts and accessibility

Load this reference when writing or reviewing animated text code (HTML/CSS/JS/SVG), deciding how finely to split a string, protecting RTL/shaped scripts, building masked reveals, animating variable fonts, or implementing `prefers-reduced-motion`.

## Split-level choreography ladder

Always choose the **coarsest unit** that earns the beat:

| Unit | Default use | Typical stagger | Main risks |
|---|---|---:|---|
| **Whole block** | Default for clarity, cards, dense headlines, shaped/RTL scripts, short cues | None | Lowest visual flourish—usually the strongest readability |
| **Line-by-line** | Editorial display titles, multi-line quote reveals (2–3 lines max) | ~60–120 ms/line | Mask clipping descenders; responsive re-wrap changes line breaks |
| **Word-by-word** | Short voice- or beat-synced hooks, active-word caption highlights | ~50–100 ms/word (or synced to speech timestamps) | Long sentences push final word too late; breaks flow when staggered slowly |
| **Character-by-character** | Rare isolated short Latin accents (1–3 words max, decorative title) | ~15–35 ms/char (cap total stagger ~250–350 ms) | Breaks cursive/ligatured scripts, kerning, screen readers and line wrapping |

## Accessibility and wrapping rules for split text

Splitting a heading into dozens of `<span>` nodes without care ruins screen-reader output (announcing letter by letter or with awkward pauses) and breaks resizing.

1. **Preserve the complete phrase for assistive tech.** Either:
   - Put `aria-label` holding the exact original string on the heading/container and `aria-hidden="true"` on the generated visual fragments, **or**
   - Render a visually hidden (`.sr-only`) intact copy and mark the animated visual container `aria-hidden="true"`.
   Verify that heading semantics (`<h1>`–`<h6>`) stay intact and text remains copyable if users need to select it.
2. **Never break responsive word wrapping.** Avoid replacing normal spaces with `\u00A0` (`&nbsp;`) or putting every letter in `display: inline-block` without grouping each word in a `white-space: nowrap` wrapper. Otherwise words split mid-word across lines on resize or zoom.
3. **Never split shaped, cursive or complex scripts by character.** Arabic, Persian, Urdu, Hebrew (with diacritics/bidi), Indic scripts (Devanagari, Tamil, Bengali, etc.), Thai, and Latin fonts relying heavily on ligatures or careful kerning **break shaping** when characters sit inside separate inline/inline-block boxes—connected strokes detach and contextual forms collapse.
   - **Default for multilingual / RTL / shaped scripts:** animate the **whole block**, **logical line**, or a **direction-aware `clip-path` wipe** (respecting `dir="rtl"` / logical CSS properties such as `inset-inline-start` and reversing horizontal slide direction in RTL).
   - If word-level timing is required in Arabic or Indic text, verify native rendering in real target browsers/engines; even word boxes can affect cross-word spacing if styles alter metrics.

## Masking and descender clearance

Masked baseline reveals (`overflow: hidden` or `clip-path: inset(...)` with a child translating upward) look crisp only when glyphs have breathing room:

- **Descenders & ascenders:** letters like `g`, `j`, `p`, `q`, `y`, plus diacritics, stacked accents (Vietnamese, Polish, Arabic vowels, French `É`) and curly quotes regularly extend **below the baseline and above the cap height**.
- **Starting-point fix:**
  - Use a comfortable `line-height` (at least ~1.15–1.25 for masked multi-line display titles; never `0.95` or `1.0` inside `overflow: hidden`).
  - Add vertical padding inside the mask wrapper (`padding-block: 0.12em 0.22em; margin-block: -0.12em -0.22em;`) so descenders and upper accents clear the clip edge without altering surrounding vertical rhythm.
  - Prefer `clip-path: inset(-0.1em 0 -0.2em 0)` when you want zero extra box geometry—and test at 1x and 2x DPI with worst-case glyphs (`gyjpqÉÅ`) before shipping.

## Restrained reveal mechanics (pick 1–2 levers)

| Mechanic | How it feels | Notes |
|---|---|---|
| **Mask / `clip-path` reveal + short rise** | Architectural, calm, editorial | Translate `~0.25–0.6em` (or `100%` of line box only if padded); pair with subtle opacity if desired |
| **Short slide + opacity** | Clean, modern, low risk | `8–24px` rise/drift + opacity `0 -> 1`, ease-out `200–380 ms`; compositor-friendly |
| **Crisp cut-on-beat / opacity fade** | Documentary, confident, minimal | Best for fast reels and calm technical explainers |
| **Highlight sweep / underline draw** | Editorial emphasis on 1–3 words | Draw behind or beneath text; ensure text contrast stays >= 4.5:1 both before and after sweep |
| **Scale-pop / blur-in** | Expressive accent only | Small range (`scale(0.95)` -> `1`, mild blur `<= 4px` -> `0`) on short isolated moments; never stack with spin/tracking/color |

**Avoid stacking axes.** Moving position + scale + rotation + letter-spacing + blur + hue at once reads amateurish, obscures letterforms during motion and strains the eye. Pick one primary lever (and optionally opacity).

## Variable-font axis motion and layout stability

Animating a variable font (`wght`, `wdth`, `opsz`, `GRAD`) gives typographic character without flying boxes around—**but width, weight and tracking mutate glyph metrics** and trigger layout reflow:

1. **Expect neighboring lines to jump.** Animating `font-weight`, `font-variation-settings: "wdth"`, `letter-spacing`, or `font-size` reflows line width and height on every frame.
2. **Stabilize layout before animating:**
   - Isolate the animated word on its own row or inline-block container with a **reserved `min-width` / fixed height** (sized for the widest/heaviest keyframe) so elements beside or below never jitter.
   - Prefer **`GRAD` (grade)** or subtle **`wght` within a narrow range** when the typeface supports it; `GRAD` adjusts stroke heaviness without altering character advance widths.
   - For **numbers, prices, years and counters**, always set `font-variant-numeric: tabular-nums` and consistent decimal places—and avoid interpolating bogus fractional digits (e.g., showing `$48.37` while tweening toward `$49`). Either reveal the final figure whole or step cleanly at discrete values.
   - Wait for `document.fonts.ready` (or keep text visible in fallback) and verify the font actually loaded its variable axis; fallback system fonts typically lack custom axes and snap abruptly between discrete weights (e.g., `400` to `700`).

## Progressive readability (t=0, no-JS, and reduced motion)

Never ship CSS that leaves semantic text hidden (`opacity: 0; transform: scale(0);`) waiting for JavaScript or an animation tick to reveal it. If a script errors, a user scrolls fast, a screenshot captures `t=0`, or an animation pauses, the headline disappears.

- **Default:** render text fully visible, crisp and legible in base HTML/CSS. Apply entrance motion progressively—via a class toggled right before animating, CSS `@starting-style`, or a short keyframe sequence whose fallback state is visible.
- **Reduced motion (`prefers-reduced-motion: reduce`):**
  - Remove translations, clip wipes, staggers, scale pops, blurs and variable-font axis sweeps.
  - Keep **cue timing** legible (do not yank a caption off instantly or break reading holds) and let text appear immediately at full contrast (or via a brief calm opacity fade if timing transitions require it).
  - Never disable contrast plates, safe margins or captions under reduced motion.
- **Flashing and infinite loops:** never pulse opacity rapidly or flash above **3 times per second** (WCAG 2.3.1 / broadcast safety). Infinite shimmer/flicker behind or on text harms reading comprehension; stop decorative loops after 1–2 beats or give a visible pause control if motion persists past ~5 seconds (WCAG 2.2.2).

## Safe CSS pattern (invented example)

```css
.title-mask {
  overflow: hidden;
  padding-block: 0.12em 0.22em;
  margin-block: -0.12em -0.22em;
  line-height: 1.2;
}

/* Visible by default; apply .is-animating only when motion runs */
.title-text {
  display: block;
  transform: none;
  opacity: 1;
}

@media (prefers-reduced-motion: no-preference) {
  .is-animating .title-text {
    animation: title-rise 0.36s cubic-bezier(0.22, 1, 0.36, 1) both;
  }
}

@keyframes title-rise {
  from {
    transform: translateY(0.55em);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .is-animating .title-text {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```
