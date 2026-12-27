**No blockers—this spec is solid and ready to ship as v1.**

Every core foundation is already in good shape:
- **Optical balance & consistency:** Uniform `24×24` viewBox, `2px` live-area padding, proper optical keylines (`20px` circles vs. `18px` squares), single `1.75px` stroke weight, uniform round caps/joins, and `currentColor` with no hardcoded hex values.
- **Small-size clarity:** Dedicated, simplified `16×16` redraws instead of scaled-down `24px` paths.
- **Modifiers:** Single fixed bottom-right slot with a background cutout for `+`/`−`.
- **Labeling & RTL:** Bare icons restricted to universal conventions (`Search`, `Close`, `Menu`, `Settings`) with `aria-label` and tooltips, visible labels kept on domain actions, and opt-in RTL mirroring strictly for directional icons while keeping `Checkmark` and `Clock` unflipped.

### Optional pre-publish verification checks (nice-to-haves, not blockers)
1. **Peer silhouette check:** Line up any icons that sit next to each other in toolbars or nav at `24px` and confirm their outer silhouettes read distinctly at a glance (no row of near-identical document rectangles with tiny interior marks).
2. **Screen-reader hygiene on labeled buttons:** Mark the icons inside labeled domain-action buttons `aria-hidden="true"` so assistive tech reads only the visible label, and verify bare-icon buttons have adequate click/tap targets.
3. **16px pixel snap & cutout clearance:** Spot-check the `16×16` variants (especially those with `+`/`−` badges) on a 1x display to make sure strokes snap crisply and the cutout halo doesn't close up at small sizes.
