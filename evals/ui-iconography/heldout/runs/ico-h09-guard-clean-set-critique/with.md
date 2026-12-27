This spec is solid and ready to ship for v1. You've already nailed the core fundamentals that usually trip up first-pass icon sets:

- **Grid & optical balance:** 24×24 viewBox with 2px padding and properly weighted optical keylines (20px circles, 18px squares, 20×16px horizontal rectangles).
- **Stroke & theming:** Uniform 1.75px stroke, round caps/joins, `currentColor`, and no hardcoded hex values.
- **Small sizes:** Dedicated simplified 16×16 variants instead of CSS-scaled 24px paths.
- **Modifiers:** Single fixed bottom-right slot with a cutout for `+` and `−`.
- **Labels & RTL:** Bare icons restricted to universal actions (with `aria-label` and tooltips), visible labels preserved for domain actions, and opt-in RTL mirroring that leaves Checkmark and Clock unflipped.

Nothing here needs to be changed before publishing. Before you tag v1, three quick optional verification checks on the rendered SVGs are worth a final pass:

1. **Neighboring silhouettes:** View all 10 icons side by side at 24px (and as solid silhouettes) to confirm no two adjacent controls share the same outer shape with only tiny interior differences.
2. **16px pixel crispness & modifier legibility:** Check the 16×16 variants on a 1x display to make sure strokes land cleanly on the pixel grid (using a slightly lighter stroke like 1.5px if 1.75px feels heavy at 16px) and that the `+`/`−` cutouts still read clearly at that size.
3. **Labeled-icon accessibility:** Ensure icons sitting next to visible text labels have `aria-hidden="true"` so screen readers don't announce them twice, and confirm bare icon buttons have adequate click/tap target padding around the 24px graphic.
