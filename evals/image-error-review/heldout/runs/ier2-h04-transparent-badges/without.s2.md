Do not bundle the batch yet. Ship **1** badge as-is, **repair 1** in place, and **regenerate 2** (with an optional fallback repair for `anchor.png`).

| Badge | Decision | Primary Action |
|---|---|---|
| `summit.png` | **Approve & bundle** | Use as the reference baseline |
| `anchor.png` | **Reject / Hold** | Regenerate cleanly without a baked-in shadow (or repair shadow + defringe) |
| `flame.png` | **Reject / Block** | Regenerate with true RGBA alpha (never a checkerboard) |
| `feather.png` | **Hold & repair** | Patch the ~25% opacity hole inside the ivory plume to 100% opaque |

---

### 1. `summit.png` — Approve & bundle
* **Why:** Passes every requirement — true RGBA transparency, clean anti-aliased edges on both `#F8F9FA` and `#181A1F`, and matches the enamel-pin style.
* **Next step:** Lock this file into the asset bundle and hand it to whoever fixes the other three as the style, edge-quality, and padding reference. (Optional: confirm it looks sharp at its smallest in-app display size before release.)

### 2. `anchor.png` — Reject / Hold (Regenerate preferred)
* **Why:** Has two separate defects that are hidden on white:
  1. **2–3 px pale gray fringe** on `#181A1F`, caused by edge anti-aliasing contaminated with a light background matte.
  2. **Baked-in drop shadow sliced flat** at the bottom canvas edge (`y = 511`), which creates a hard cutoff and won't adapt properly across light and dark cards.
* **Next step:**
  * **Preferred — Regenerate:** Re-run with true transparent output, clean outer gold border, and **no baked-in drop shadow** (render elevation shadows in app code so light and dark cards each get appropriate shadows, consistent with `summit.png`). If a baked shadow is intentionally required, give the artwork enough bottom transparent margin that the shadow fades completely to `alpha = 0` well before the bottom edge.
  * **Fallback — Repair existing PNG:** If you must preserve this exact illustration, remove the bottom drop shadow completely (cleaner than cropping/shrinking the badge to fit it) and run **defringing / color decontamination** on the outer 2–3 px of the gold border (un-premultiply light matte pixels or contract the alpha mask slightly and re-color semi-transparent edge pixels to gold). Re-verify on `#181A1F`.

### 3. `flame.png` — Reject / Block (Regenerate)
* **Why:** It is an **RGB** file with no alpha channel and a fake transparency checkerboard baked straight into the pixels. Attempting a quick flood-fill/magic-wand removal will likely leave alternating light/dark edge artifacts, jagged curves, and trapped gray pixels inside flame gaps.
* **Next step:**
  * Regenerate using a pipeline that exports true **RGBA PNG** (`alpha = 0` outside the badge). Do not include words like "checkerboard" or rely on a model rendering visual transparency.
  * If your generator can only output opaque RGB, generate the badge on a **single flat, solid color** absent from the artwork (e.g., pure green or magenta), run clean background removal with edge despill/decontamination, and export as 512×512 RGBA PNG.
  * *(Only if the exact art cannot be regenerated)*: Manually mask/pen-trace the flame silhouette (including any enclosed negative-space gaps) in an editor like Figma, Photoshop, or Illustrator, remove all checkerboard pixels, decontaminate the edges on `#181A1F`, and export as RGBA.

### 4. `feather.png` — Hold & repair in place
* **Why:** Outer alpha, edges on both themes, and style are already clean. Regenerating risks introducing new edge halos, shadows, or style drift to fix one tiny interior alpha defect.
* **Next step:**
  * Open in an image editor (Photoshop, Photopea, Affinity, GIMP) and fill the accidental ~25% opacity gap inside the solid ivory plume back to **100% opacity (`alpha = 255`)**, matching the surrounding ivory tone/shading. Double-check that you don't fill any intentional cutouts along the plume barbs.
  * Re-export as 512×512 RGBA PNG without altering the outer alpha mask.

---

### Prevent this before the next review
The designer missed all three issues because white hides gray fringes, light shadows, and opaque light squares. Add two quick gates before bundling:

1. **Three-surface visual check:** Inspect every badge on `#F8F9FA`, `#181A1F`, **and** a bright diagnostic background like `#FF00FF` (catches pale fringes, faint clipped shadows, and tiny interior pinholes that blend into light or dark UI cards).
2. **Automated pre-bundle check:** Assert in CI or a quick script that every badge is `512×512`, mode `RGBA` (has an alpha channel), and has `alpha = 0` along all four 1-px outer edges (immediately catches both `flame.png` and clipped shadows like `anchor.png`). Also standardize whether drop shadows come from the UI layer (recommended) or the PNGs.
