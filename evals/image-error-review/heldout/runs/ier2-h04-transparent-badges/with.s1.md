**Ship 1 (`summit.png`), hold 3 from bundling until fixed (`flame.png`, `anchor.png`, `feather.png`).** None require starting over purely on the defects reported.

| Badge | Decision | Severity | Key issue(s) | Next step |
| --- | --- | --- | --- | --- |
| `summit.png` | **Accept** | None | None | Bundle as-is; use as the edge/style reference for the set. |
| `anchor.png` | **Targeted repair** | Blocker | 2–3 px pale gray outer fringe on `#181A1F`; bottom drop shadow clipped flat at the canvas edge | Defringe the outer gold border and strip the baked shadow in an image editor; re-check both themes. |
| `flame.png` | **Hand off to a non-AI tool** | Blocker | RGB file with no alpha channel; opaque gray checkerboard baked into background pixels | Convert to RGBA and precision-mask out the baked grid in an image editor (do not AI-edit it out). |
| `feather.png` | **Targeted repair** | Repairable *(hold for `#181A1F`)* | Small ~25% opacity hole inside the solid ivory plume letting the dark card bleed through | Mask tightly inside the plume and restore alpha (and matching ivory RGB if needed) to 100% opaque. |

### Findings (worst first)

1. **`flame.png` — [Blocker] Missing alpha channel with baked checkerboard** *(Axis: Edit preservation, seams, and transparency | Region: Entire background)*
   - **Seen:** RGB PNG with no alpha channel; opaque light-and-dark gray grid fills the background pixels.
   - **Why it matters:** Hard delivery failure for a transparent cutout—renders as a solid checkerboard box on both `#F8F9FA` and `#181A1F`.
   - **Inferred cause:** Generator rendered a literal visual "transparency grid" instead of exporting real alpha.
   - **Next step:** **Hand off to a non-AI tool.** Convert the untouched file to RGBA and extract the badge with a precision mask (e.g., pen/path mask plus edge defringe). Only fall back to regenerating—on a **solid, flat contrasting background** (never prompting for "transparent")—if the grid bleeds into soft/translucent flame edges, takes longer to mask cleanly than regenerating, or fails style parity with `summit.png`.

2. **`anchor.png` — [Blocker] Pale edge halo and clipped baked drop shadow** *(Axis: Edit preservation, seams, and transparency | Region: Outer gold border and bottom canvas edge)*
   - **Seen:** Clean on `#F8F9FA`, but on `#181A1F` shows a 2–3 px pale gray fringe around the outer gold border and a soft bottom drop shadow sliced flat against the bottom canvas edge.
   - **Why it matters:** Both flaws are conspicuous on the supported dark card theme and break clean floating-badge integration.
   - **Inferred cause:** Leftover light-background matte/anti-aliasing pixels and a rasterized shadow extending past the 512×512 bounds.
   - **Next step:** **Targeted repair** (deterministic editor pass, not AI regeneration) on the untouched master: run a defringe/matte-removal pass carefully around the gold border without eroding the stroke, and delete the baked drop shadow so the bottom perimeter is clean (`alpha = 0`). If the UI wants elevation, apply the drop shadow in app code rather than baking it into the PNG.

3. **`feather.png` — [Repairable] Accidental interior alpha hole** *(Axis: Edit preservation, seams, and transparency | Region: Inside the solid ivory plume)*
   - **Seen:** Background alpha and outer edges are clean on both themes, except a small ~25% opacity hole sits inside the solid ivory plume, letting `#181A1F` show through.
   - **Why it matters:** Noticeable bleed-through on dark cards; easy local fix, so hold from bundling until patched.
   - **Inferred cause:** A cutout pass likely misclassified a bright ivory patch as white background and partially knocked out its alpha.
   - **Next step:** **Targeted repair** (deterministic editor pass, not AI regeneration) on the untouched master: place a tight selection inside the plume and paint the hole's alpha back to 100% opaque (matching the adjacent ivory RGB if its color shifted).

### Keep and protect
- **`summit.png`:** Leave untouched—do not re-export, defringe, or regenerate it. Its crisp enamel-pin edges and `alpha = 0` background are the bar for the other three.
- **Outer silhouettes on `anchor.png` and `feather.png`:** Protect the gold border thickness on `anchor.png` and the already-clean outer edges and background transparency on `feather.png`.

### Ready-to-share note for the designer
- All three held badges looked clean only because white hides pale edge halos, clipped bottom shadows, white-backed ivory holes, and opaque gray grids. The underlying artwork can stay as-is while we do deterministic alpha cleanup (`anchor.png`, `feather.png`) and precision masking (`flame.png`); approval for release requires checking every final RGBA export on both `#F8F9FA` and `#181A1F`.

### Post-fix verification
- Re-inspect `anchor.png`, `flame.png`, and `feather.png` after editing as 512×512 RGBA PNGs on `#F8F9FA`, `#181A1F`, and a bright contrasting matte (e.g., magenta) to catch any remaining halos or interior holes, and confirm all four outer canvas edges have `alpha = 0`.

**Assumptions:** 512×512 meets the app's badge display resolution with room to spare, and badges should ship without baked-in drop shadows.
**Not checked:** Decisions rest solely on your supplied file specs and inspection notes; the PNG files themselves were not directly viewed (including interior artwork/style fidelity on `anchor.png`, `flame.png`, and `feather.png`, and final rendered card size).
