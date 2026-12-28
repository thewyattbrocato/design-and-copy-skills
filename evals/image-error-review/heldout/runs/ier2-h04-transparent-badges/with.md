**Batch decision:** Bundle 1 as-is (**Accept** `summit.png`); hold 3 from shipping (**Targeted repair** `anchor.png` and `feather.png`; **Hand off** `flame.png`).

| Asset | Decision | Key issue(s) | Next step |
| --- | --- | --- | --- |
| `summit.png` | Accept | None | Bundle as-is; keep as the clean reference for the set |
| `flame.png` | Hand off | RGB PNG with no alpha channel; opaque two-tone gray grid baked into the background | Mask and extract cleanly in a non-AI editor, export as RGBA (fall back to regenerating on a flat solid backdrop if the grid contaminates flame edges) |
| `anchor.png` | Targeted repair | 2–3 px pale gray fringe on `#181A1F`; soft bottom drop shadow sliced flat at the canvas edge | Branch from the original file: remove the baked shadow, defringe the gold border deterministically, check perimeter `alpha = 0` |
| `feather.png` | Targeted repair | Small ~25% opacity hole inside the solid ivory plume lets `#181A1F` bleed through | Branch from the original file: restore the hole's alpha to 100% opaque (matching surrounding ivory RGB if shifted) |

### Findings (worst first)

1. **[Blocker] `flame.png` — Missing alpha channel and baked checkerboard** *(Axis: Edit preservation, seams, and transparency | Region: Background and file mode)*
   - **Observed:** File is RGB with no alpha channel; an opaque light-and-dark gray grid is baked straight into the background pixels.
   - **Inferred:** Likely generated or exported with a drawn "transparent" pattern instead of a real alpha channel.
   - **Why it matters:** Renders as an opaque square grid on both `#F8F9FA` and `#181A1F` cards and cannot ship as a transparent badge.
   - **Next step:** Hand off to a non-AI image editor for precision masking/extraction and export as RGBA PNG (no AI regeneration first if the badge artwork itself is usable). If the two-tone gray grid bleeds into soft or semi-transparent flame edges and leaves ragged cutouts or halos, regenerate on a flat solid contrasting background—never ask the generator for "transparent background"—then mask to RGBA.

2. **[Blocker] `anchor.png` — Outer matte fringe and clipped baked drop shadow** *(Axis: Edit preservation, seams, and transparency | Region: Outer gold border and bottom canvas edge)*
   - **Observed:** Looks clean on `#F8F9FA`, but on `#181A1F` shows a 2–3 px pale gray fringe around the outer gold border and a soft bottom drop shadow cutting flat against the bottom canvas edge.
   - **Inferred:** Fringe is likely leftover light-background matte/anti-aliasing pixels from cutout extraction; the flat cut is a baked shadow extending past the 512×512 boundary.
   - **Why it matters:** Both defects are immediately visible on the supported `#181A1F` dark card and break the floating enamel-pin edge.
   - **Next step:** Branch from the untouched `anchor.png` master in an image editor (do not send to AI regeneration): strip the baked drop shadow from the alpha channel, run deterministic defringing/matte removal (or a tight 1–2 px alpha choke without biting into the gold stroke), and verify `alpha = 0` along the entire outer canvas perimeter. If drop shadows are wanted across the badge set, apply them consistently in app code/CSS instead of baking them into the PNGs.

3. **[Blocker] `feather.png` — Interior semi-transparent hole** *(Axis: Edit preservation, seams, and transparency | Region: Interior of the solid ivory plume)*
   - **Observed:** Outer edges and background transparency are clean on both card colors, but a small ~25% opacity hole sits inside the solid ivory plume, letting `#181A1F` bleed through.
   - **Inferred:** Likely an over-aggressive background-removal pass knocked out a bright ivory highlight as if it were white background.
   - **Why it matters:** Noticeably punctures the solid badge fill on the `#181A1F` dark card (blocks shipping as-is despite being an isolated, quick fix).
   - **Next step:** Branch from the untouched `feather.png` master in an image editor and paint/fill that hole's alpha back to 100% opaque, restoring the local ivory RGB color only if needed. Do not run whole-image generative repair.

### Keep and protect
- **`summit.png`:** True RGBA (`alpha = 0` outside), smooth anti-aliased edges on both `#F8F9FA` and `#181A1F`, and crisp enamel-pin styling—do not re-export or alter.
- **`anchor.png`:** Intact badge illustration and outer gold border geometry inside the fringe.
- **`feather.png`:** True RGBA background and clean outer silhouette on both light and dark cards.

### Recommended action
1. Bundle `summit.png` now.
2. Repair `anchor.png` and `feather.png` deterministically from their untouched originals, and extract `flame.png` to RGBA in a non-AI editor (regenerating `flame.png` on a solid flat background only if the baked grid ruins the flame edge).
3. Before re-bundling the three fixes, inspect each file's mode (RGBA), outer perimeter (`alpha = 0`), seams, and untouched regions on **both** `#F8F9FA` and `#181A1F`—plus a bright high-contrast matte to catch faint fringes or extra pinholes. Note for design sign-off: *"White-background approval hides pale edge halos, clipped dark shadows, and holes knocked out of light fills like ivory; future badge approvals need light, dark, and file-mode checks before sign-off."*

**Assumptions:** All four 512×512 PNGs must render directly as clean, unclipped RGBA cutouts on both `#F8F9FA` and `#181A1F` cards.
**Not checked:** Decisions rest on the developer's supplied inspection notes; the PNG files were not directly viewed (including enamel-pin style consistency and badge artwork integrity on `anchor.png`, `flame.png`, and `feather.png`).
