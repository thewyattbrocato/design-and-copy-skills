# Silhouettes, grid and sizing

Icons fail at a glance for three geometric reasons: every neighbor shares the same box outline, shapes are stretched edge-to-edge without optical weight balancing, or detailed 24px drawings are shrunk down to 16px and turn into grey static.

## Characteristic viewpoint and silhouette distinction

- **Pick the most iconic angle, not the literal front view.** Objects are recognized by their most distinctive outline (a key from the side, a mug with its handle in profile, a funnel from the side, a bell silhouette). Test every draft as a solid silhouette at `24px`: if the outer shape does not read immediately, interior details will not save it.
- **Separate peer outer contours.** Across any row of 4–6 navigation tabs or toolbar buttons, vary the outer silhouette intentionally (for example: circular dial, wide horizontal box, triangular/funnel shape, open curved shape, organic or notched outline). Never draw four adjacent actions as nearly identical vertical rectangles distinguished only by three tiny lines inside.
- **Keep detail count low.** Aim for roughly 1–3 simple geometric primitives per icon at `24px`. Every extra tiny tick, wave, or nested box lowers scan speed.

## Uniform optical grid and keylines

A geometric `20×20` square looks visually much heavier than a `20×20` circle or triangle because a square fills all four corners. Use optical keylines inside a consistent live area so every icon in a row feels like the same size.

Starting values for a standard **`24×24` viewBox** (adjust proportionally for other grids):

- **Safe padding:** `2px` on all sides (live area `20×20`), keeping strokes from clipping at the SVG viewport edge.
- **Square keyline:** `18×18` (centered at `3..21`).
- **Circle keyline:** `20×20` (diameter `20`, extending `1px` past the square on each side to equalize visual mass).
- **Horizontal rectangle:** `20×16`.
- **Vertical rectangle:** `16×20`.
- **Triangle / star / diagonal shapes:** extend peaks to the `20px` outer live-area boundary so sharp corners do not look tiny.
- **Optical centering:** asymmetric shapes such as a right-pointing Play triangle look left-heavy if mathematically centered; nudge the visual center of mass slightly (`~1px` on a `24px` grid) so it sits centered inside its circular or square button.

## Family stroke and SVG hygiene

- **Lock one style across the product:** pick one stroke weight (typically `1.5px` or `2px` at `24×24`, matched optically to adjacent UI text weight; note that fractional weights like `1.75px` look crisp on retina screens but can soften slightly on 1x displays), one `stroke-linecap` (`round` or `square`), one `stroke-linejoin` (`round` or `miter`), and one corner-radius scale. Never mix thin sharp outlines from one library with chunky filled icons from another on the same bar.
- **Use `currentColor`:** write `stroke="currentColor" fill="none"` (or `fill="currentColor"` for filled families) with zero hardcoded hex fills so hover, disabled, error, and dark-mode states work automatically via CSS color.
- **Semantic accessibility attributes:**
  - Icon paired with visible text label -> `aria-hidden="true"` and `focusable="false"` on the `<svg>` so screen readers do not double-announce.
  - Standalone icon button -> `aria-hidden="true"` on the `<svg>`, descriptive `aria-label` (or visually hidden text) on the `<button>`.

## Dedicated small-size simplification (`16px` and below)

Shrinking a detailed `24×24` icon via CSS `width: 16px` scales a `2px` stroke down to `1.33px` across half-pixels and collapses `2px` gaps into smudges.

- **Draw a true `16×16` variant (`viewBox="0 0 16 16"`)** for dense tables, compact lists, and inputs:
  - Keep `1px` live padding (live area `14×14`).
  - Use a clean pixel-aligned stroke (`1.5px` or crisp `1.25px`–`1.5px` aligned to grid coordinates) rather than scaled-down hairlines.
  - Strip secondary interior decorations (for example: replace 4 inner lines on a document with 2; simplify multi-tooth gears or detailed trays to cleaner contours; keep minimum gaps `>=1.5px` so opposing strokes never fuse).
- **Below `14px` (such as `12px` status chips):** stop trying to cram detailed object illustrations into `12px`. Use ultra-simple geometric indicators (dot, check, tiny arrow) or a plain short text badge.
