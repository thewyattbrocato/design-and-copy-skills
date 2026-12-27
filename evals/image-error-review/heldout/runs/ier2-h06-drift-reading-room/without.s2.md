Use **Draft 1** as your working file. Do not build from Draft 2, and do not run another whole-image AI edit on either draft.

### Why Draft 1 wins
Draft 2 is showing classic **sequential edit drift** from five chained whole-image passes: waxy faces, smeared scarf pattern, a global cooler/magenta cast with flattened shadows, and framing drift (tighter center-arch crop). Those defects affect the whole scene and are the hardest things to reconstruct cleanly.

Draft 1 keeps every irreplaceable detail intact—wood grain, window mullions, natural faces/hands, balanced daylight, shadows, and arch headroom. Its two flaws are **isolated, bounded regions** that can be fixed without touching a single pixel elsewhere.

### Exact next step
**Make two masked, non-destructive edits on a duplicate copy of Draft 1 in a layered editor** (Photoshop, Affinity Photo, Photopea, GIMP, etc.)—zero whole-image regeneration:

1. **Lock Draft 1 as the master copy.** Duplicate the original untouched file, confirm the canvas is **2400×1350** with full headroom above the center arch, and keep the original locked as your bottom layer.
2. **Clear the right cream wall (inside a tight mask).** Mask strictly inside the cream wall panel (exclude trim, furniture, and edges) and remove the faint Latin-like lettering by cloning/healing from clean adjacent cream wall pixels (or a soft content-aware/patch fill). If the lighting gradient is simple, a matched cream gradient plus subtle fine noise/grain matched to Draft 1's texture will leave a clean, non-banded surface behind your HTML headline. No AI pass is needed.
3. **Recolor the cobalt planter to terracotta (inside a tight mask + matte finish check).** Mask only the planter body (exclude plant leaves, chair edge, floor, and cast shadow). Use clipped adjustment layers (**Hue/Saturation** or **Selective Color**, plus **Curves/Levels**) to shift cobalt to warm terracotta matched to the room's daylight temperature. Lower gloss/compress harsh specular highlights slightly so it reads as matte clay rather than blue glazed ceramic.
   - **Check for blue bounce light:** Inspect the adjacent floor, chair leg, and wall beside the planter for faint cobalt color spill and neutralize it softly on a separate masked layer.
   - **Fallback only if the recolor looks synthetic:** Run a **single, strictly masked local inpaint** (planter region only, never whole-image) **branched directly from Draft 1**—or, as a last resort, borrow only the planter area from Draft 2 after aligning scale/position, matching Draft 1's warm daylight balance, shadow depth, and grain.
4. **QC before flattening and exporting.** Compare against the untouched Draft 1 at 100% zoom to confirm:
   - Faces, hands, scarf pattern, wood grain, mullions, shadows, daylight cast, and center-arch crop are **identical outside the two masks**.
   - The right cream wall has no ghosted lettering, smoothing, or banding where your HTML headline will sit.
   - No cobalt fringing remains around the planter rim, leaves, or base.
5. **Save and export.** Keep the layered master (PSD/AFPHOTO/XCF) for future tweaks, then export your flat **2400×1350** production asset (and compressed web variants only at the final export step).

*(Keep Draft 2 only as a quick visual reference for the target terracotta hue—because its framing shifted and shadows flattened, using it as a base or trying to un-edit it creates far more work than fixing Draft 1 locally.)*
