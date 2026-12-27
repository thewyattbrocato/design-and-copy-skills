| Badge | Decision | Key Issue | Next Step |
| --- | --- | --- | --- |
| **summit.png** | **Approve & ship** | None — true RGBA, clean edges on both themes, matches style | Bundle as-is (use it as the visual and padding baseline for the other three) |
| **anchor.png** | **Hold & repair** (regenerate if edge cleanup degrades the border) | 2–3 px pale gray fringe on `#181A1F` plus a drop shadow clipped flat at the bottom edge | Strip the baked drop shadow, defringe/contract the outer alpha edge, recenter with bottom padding, and re-verify on `#181A1F` |
| **flame.png** | **Reject & regenerate** | RGB only (no alpha); light/dark gray checkerboard baked into pixels | Regenerate without a checkerboard or drop shadow and export a true RGBA PNG (`alpha = 0` outside); only manually mask the existing art if this exact silhouette must be kept |
| **feather.png** | **Hold & quick-fix** | Small ~25% opacity pinhole inside the solid ivory plume | Paint solid matching ivory at 100% opacity behind the hole without touching the outer edges, re-export as RGBA, and re-verify on `#181A1F` |

### Per-badge details

1. **summit.png — Approve & bundle**
   - Passes format, transparency, edge quality, and style checks on both `#F8F9FA` and `#181A1F`.
   - Use its framing, padding, and lack of a baked shadow as the reference standard when fixing the rest of the set.

2. **anchor.png — Hold & repair (or regenerate as fallback)**
   - **Why it passed on white:** Pale gray matte pixels blend into white, hiding the halo.
   - **Next steps:**
     1. Remove the baked bottom drop shadow completely so it cannot clip against the canvas edge (if cards need shadows, apply them consistently in app UI/CSS rather than baking them into one badge).
     2. Eliminate the 2–3 px fringe using edge decontamination/defringing, or contract the alpha mask slightly into the solid gold border while preserving smooth anti-aliasing.
     3. Check that the anchor now sits with comfortable margin from all four edges of the 512×512 canvas to match `summit.png`.
     - **Fallback:** If stripping the shadow leaves a flat/broken bottom rim or defringing chews into the gold border detail, regenerate it cleanly on a transparent (or flat solid) background with explicit padding and a "no drop shadow" constraint.

3. **flame.png — Reject & regenerate**
   - **Why it passed on white:** The designer likely mistook the baked-in checkerboard pixels for a viewer's live transparency grid.
   - **Next steps:**
     1. Do not ship or run quick magic-wand removal on the checkerboard — keying out a two-tone gray grid next to bright/glowing edges leaves jagged edges and gray halos on `#181A1F`.
     2. Regenerate the badge (explicitly forbidding a checkerboard grid, drop shadow, or edge cropping). If your generator tends to fake transparency with a checkerboard, generate on a flat, high-contrast solid background (e.g., solid chroma green or dark charcoal contrasting with the flame) and cleanly extract it to true RGBA (`alpha = 0` outside).
     3. If the existing flame illustration must be preserved, have the designer hand-mask/vector-cut it onto a true RGBA canvas instead.

4. **feather.png — Hold & quick-fix in place**
   - **Why it passed on white:** The white inspection background filled in behind the ~25% opacity hole inside the ivory plume.
   - **Next steps:**
     1. Place a layer underneath (or fill the interior selection directly) with matching solid ivory at 100% opacity, matching the local shading so there is no flat patch.
     2. Do not re-run background removal or alter the outer edge mask — the perimeter is already clean.
     3. Re-export as 512×512 RGBA PNG and check the whole plume on `#181A1F` to confirm no other tiny semi-transparent spots exist.

### Before bundling the updated set
- **Stop approving on white alone:** Require a quick preview sheet showing every badge over `#F8F9FA`, `#181A1F`, and a bright matte like `#FF00FF` (magenta catches both light halos and interior pinholes immediately).
- **Verify file & style parity:** Confirm all four exports are 512×512 **RGBA** PNGs with `alpha = 0` outside the badge, no baked drop shadows, and consistent visual scale/safe padding — then inspect them at actual rendered card size in the app.
