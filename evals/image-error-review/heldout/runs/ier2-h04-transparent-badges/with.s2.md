**1 of 4 ready to bundle (`summit.png`); hold the other three.** All three failures sit on the transparency/alpha axis and are invisible or disguised on a white review background.

| Asset | Decision | Key issue(s) | Next step |
| --- | --- | --- | --- |
| `summit.png` | **Accept** | None | Bundle as-is |
| `flame.png` | **Hand off** | Blocker: RGB PNG with no alpha channel; opaque gray checkerboard baked into pixels | Cut out cleanly in a non-AI image editor and export as RGBA; re-check on both themes (regenerate only if tile edges fuse into the flame) |
| `anchor.png` | **Targeted repair** | Blockers (2): 2–3 px pale gray border fringe on `#181A1F`; baked bottom drop shadow clipped flat at the canvas edge | Branch from the untouched file: defringe the outer gold border and strip the clipped drop shadow in an editor; re-check on both themes |
| `feather.png` | **Targeted repair** | Blocker: accidental ~25% opacity hole inside the solid ivory plume | Branch from the untouched file: fill the hole's interior alpha back to 100% opaque in an editor; re-check on both themes |

### Details (worst first)

1. **`flame.png` — Hand off to a non-AI tool** *(Blocker | Axis: Edit preservation, seams, and transparency | Region: full background)*
   - **Observed:** File is RGB with no alpha channel; an opaque light-and-dark gray grid is baked straight into the background pixels.
   - **Inferred:** Classic generation artifact from prompting for a transparent background — the model painted a checkerboard pattern instead of writing alpha.
   - **Next step:** Remove the checkerboard and export a true RGBA PNG using deterministic selection/masking in an image editor (do not ask an image generator to "remove the checkerboard" via chained edits). Verify `alpha = 0` outside the silhouette and inspect on `#F8F9FA` and `#181A1F` for leftover gray fringe; if the gray grid tightly contaminates jagged flame edges and cannot be masked cleanly, switch to regenerating on a flat solid contrasting background and extracting alpha afterward.

2. **`anchor.png` — Targeted repair** *(Blocker × 2 | Axis: Edit preservation, seams, and transparency | Regions: outer gold border; bottom canvas edge)*
   - **Observed:** RGBA PNG looks clean on `#F8F9FA`, but on `#181A1F` shows a 2–3 px pale gray fringe around the outer gold border and a soft bottom drop shadow sliced flat against the bottom canvas edge.
   - **Inferred:** The fringe is leftover light-background matte/anti-aliasing from cutout; the clipped shadow was baked in too close to the 512×512 edge.
   - **Next step:** Work from the untouched `anchor.png` master in an image editor — use deterministic defringing/matte removal (or minimal edge contraction + color decontamination) on the gold border, and erase the baked drop shadow completely (apply shadows uniformly in app UI CSS/code across all four badges rather than baking them into the PNGs). Re-check on `#F8F9FA`, `#181A1F`, and confirm `alpha = 0` along all four outer canvas edges.

3. **`feather.png` — Targeted repair** *(Blocker | Axis: Edit preservation, seams, and transparency | Region: interior ivory plume)*
   - **Observed:** RGBA PNG with clean outer edges on both themes, except one accidental semi-transparent hole (~25% opacity) inside the solid ivory plume lets `#181A1F` bleed through.
   - **Inferred:** A background-removal pass likely caught a bright ivory highlight inside the plume as background.
   - **Next step:** Do not regenerate or run generative inpainting (it risks softening the clean outer edges). Branch from the untouched `feather.png` master, mask the hole tightly inside the plume, and paint its alpha back to fully opaque (`255`) using the surrounding solid ivory color. Re-check on `#181A1F`, `#F8F9FA`, and briefly on a bright contrasting test matte (e.g., magenta) to ensure no other faint interior pinholes exist.

4. **`summit.png` — Accept**
   - Clean 512×512 RGBA file with `alpha = 0` outside the badge, smooth edges on both `#F8F9FA` and `#181A1F`, and crisp enamel-pin styling. Use it as the visual and technical reference when re-checking the other three.

### Keep and protect
- `summit.png` untouched as the bundle benchmark for crisp enamel-pin edge quality on both themes.
- The 512×512 dimensions, gold outer border thickness, and clean interior detail on `anchor.png` during defringing.
- The already-clean outer RGBA silhouette and edge anti-aliasing on `feather.png` while patching only the interior hole.

### Ready-to-share note for the designer
> White-background review misses transparency defects that show up immediately on `#181A1F`: `flame.png` actually has a baked gray checkerboard with no alpha channel, `anchor.png` carries a 2–3 px pale gray halo and a flat-clipped bottom shadow, and `feather.png` has a ~25% opacity hole letting the dark card bleed through the ivory plume. Please re-approve the three fixed files on both `#F8F9FA` and `#181A1F` before bundling.

**Assumptions:** All four assets are required as 512×512 RGBA enamel-pin badges for inline display on both `#F8F9FA` and `#181A1F`, without baked-in drop shadows.
**Not checked:** Decisions rest solely on the supplied developer notes; the PNG files themselves were not directly viewed.
