Because exact typography, a 3/4 cylindrical wrap, matte paper texture, and a crisp vertical window reflection all intersect on the same surface, handle this as a **deterministic, non-destructive retouch in Photoshop (or Affinity Photo)** rather than generative fill/inpainting alone. Unguided AI edits tend to warp serif shapes, break the reflection edge, or subtly shift the surrounding amber glass.

### Key Baseline Facts Before Touching a Pixel
- **Width change:** `'BATCH 04 — CEDAR & BERGAMOT'` is **27 characters**; `'BATCH 09 — VETIVER & FIG'` is **24 characters** (3 shorter, and proportionally even narrower because `M`, `O`, `D`, `C`, `B`, `A` are wider than `I`, `I`, `F`). That changes where the right side of the line meets—or stops short of—the crisp window reflection.
- **Glyph reuse:** Only **4 unique glyphs** are absent from the original photo: **`9`, `V`, `I`, `F`**. Everything else (`B, A, T, C, H, 0, —, E, R, &, G`) exists on the label as exact visual reference (and, if left-aligned, `'BATCH 0'` can remain untouched original pixels).
- **Ground truth is in the old ink:** Inspect the original right-side letters (where they cross or approach the window reflection) *before* removing them—they reveal the exact charcoal black-point lift, cool color shift, and specular edge behavior for this lighting setup.

---

## Step-by-Step Edit Plan

### 1. Prep the Master & Capture Ground-Truth Measurements
1. Open the highest-resolution **16-bit RAW/TIFF studio master** (never a compressed catalog JPEG/WebP). Duplicate the untouched `Background` layer, lock it, and preserve the original ICC profile (retouch in wide gamut such as Adobe RGB/ProPhoto or Display P3; soft-proof later to sRGB/CMYK).
2. On a temporary measurement layer or using Color Samplers (`#1–#4`), record RGB values **before erasing anything** at four points:
   - Cream paper **outside** the reflection (left/center diffuse tone).
   - Cream paper **inside** the window reflection (bright specular band).
   - Darkest charcoal ink **outside** the reflection (measure true ink black-point lift—matte ink is rarely pure `0,0,0`).
   - Charcoal ink **inside** or touching the reflection (measure contrast loss, edge softness, and color temperature shift).
3. Drop vertical and curved **reference guides** (non-destructive vector shape layer at low opacity):
   - Vertical bottle **axis of symmetry** (aligned through dropper stem, neck/shoulder ellipse centers, and base).
   - Left and right **label tangent edges**, plus the **top and bottom label border arcs**.
   - Exact **sharp left edge** and width of the vertical window reflection across glass → upper label → text line → lower label → glass.
4. Determine the original layout rule: **left-aligned** vs. **centered** on the label arc.

### 2. Build a Clean Cream Label Plate (Preserving the Reflection)
1. Confine edits with a clean **label-interior vector mask** so no pixel on the amber glass, dropper, or label edges can change.
2. Apply **Frequency Separation** to the label region inside a grouped plate:
   - **Low-Frequency layer (color & illumination):** smooth tonal wrap across the cylinder—warm/darker toward the shadowed curve, neutral/brighter toward the window.
   - **High-Frequency layer (paper tooth & sensor noise):** fine matte paper grain and micro-texture.
3. Erase **`04`** and **`CEDAR & BERGAMOT`** (or the entire line if centered and shifting horizontally—keep `'BATCH 0'` untouched if left-aligned and unmoved):
   - **Outside the reflection:** clone/heal along the *horizontal* lighting bands cautiously, or sample vertically from clean cream paper directly above and below the text line to preserve the cylinder's horizontal gradient.
   - **Across the crisp vertical window reflection:** **never clone horizontally across the highlight edge** or apply soft healing brushes over it—that smears the razor edge. Copy clean **vertical** strips from empty cream paper immediately above and below the text line (matching the reflection's exact horizontal x-coordinate and subtle top-to-bottom falloff), alternating micro-sections so no vertical banding or tiling appears.
   - Patch high-frequency paper tooth separately from clean neighboring fiber areas; avoid repeating recognizable specks.
4. Verify the blank label reads as continuous, untouched matte cream stock with an unbroken vertical specular edge before placing any new type.

### 3. Source & Set the Replacement Typography
1. **Best path:** Obtain Solstice Apothecary's original print/packaging vector artwork or exact font name/file.
2. **Fallback:** Identify the serif typeface by overlaying candidate fonts directly on the untouched original glyphs (`B A T C H 0 — E R & G T`). Check bracketed vs. hairline serifs, stroke contrast, `R` leg, `G` spur, ampersand `&` construction, lining figure proportions (`0`/`9`), and exact em-dash `—` length, stroke weight, and vertical optical center.
3. Typeset exact copy in **all caps**:
   `BATCH 09 — VETIVER & FIG`
   - Verify it uses a true **em-dash (`—`)** with original spacing—not a hyphen or en-dash.
   - Hand-kern tricky diagonal/narrow pairs (`VE`, `TI`, `FI`, `ET`, `09`) to match the rhythm of the original line.
   - Convert/nest inside a **Smart Object** (retaining editable live text inside) so all warps, blurs, and adjustments remain non-destructive.
4. **Alignment rule:**
   - **Left-aligned original:** leave `'BATCH 0'` (and `—` if unchanged in position) as original photographed pixels, and replace only `9` and `VETIVER & FIG` (matching baseline and optical gap).
   - **Centered original:** re-typeset and warp the **entire line** as one unified Smart Object centered on the label's **optical cylindrical midpoint** (not the 2D flat bounding-box midpoint—see Step 4), so the font metrics, spacing, and warp stay completely consistent.

### 4. Wrap to the 3D Cylinder (3/4 Perspective)
1. **Best 3D accuracy:** Texture a matching proxy cylinder in **Blender** or **Adobe Dimension** (aligned to camera angle/focal length using the bottle's ellipses and vertical tangents) and export the warped text pass with alpha. *(Avoid legacy Photoshop 3D features if on modern CC.)*
2. **2D studio equivalent (Photoshop Smart Object):**
   - Apply **Warp → Cylinder** (or a custom Warp Grid pinned to vertical guides at equal arc intervals).
   - Match the **top and bottom label border arcs** so baseline and cap-height curves sit concentrically between them (note: if the camera looks slightly down at the bottle, the bottom arc bows slightly more than the top—never apply a generic flat arc).
   - Enforce **cylindrical horizontal foreshortening (`cos θ`)**: characters wrapping away toward the turned-away edge narrow progressively in horizontal width while keeping vertical stems aligned with the bottle's vertical taper/axis.
   - Account for the **3/4 optical center**: if the label is centered, the arc midpoint shifts slightly toward the side foreshortening away from the camera relative to the flat 2D edges.

### 5. Integrate Ink, Paper Tooth, Optical Blur & Sensor Noise
1. **Ink color & black-point lift:** Set text fill to the sampled ambient dark charcoal RGB (not `#000000`). Apply via **`Multiply`** (often with a subtle clipped Curves/Levels layer rather than lowering fill blindly) or **`Normal`** with a clipped color/tone adjustment mapped to the cylinder's low-frequency ambient gradient so ink darkens slightly in the shadow side and lifts slightly on the lit side.
2. **Paper-tooth bleed / ink absorption:**
   - Build a grayscale **Displacement Map** (`.psd`) from a slightly blurred/high-passed copy of the cream label's paper fiber texture.
   - Apply **Filter → Distort → Displace** as a Smart Filter on the text Smart Object at a tiny strength (typically `~0.5–1 px` scale depending on image resolution—just enough to break mathematical vector straightness into organic matte paper micro-edges).
   - Optional: use **`Blend If` (Underlying Layer)**—splitting the white highlight slider gently with Alt/Option—so the faintest peaks of cream paper grain subtly break through the charcoal ink.
3. **Depth-of-field / optical softness (variable, never uniform):**
   - Never apply one uniform Gaussian blur. Add a **Field Blur / Lens Blur** (or masked Gaussian Blur Smart Filter, typically `~0.25–0.75 px` calibrated to the image resolution) driven by a horizontal mask: **sharpest** along the cylinder column nearest the camera's focal plane, **progressively softer** toward the curving right/left flanks receding out of DoF. Match the exact edge acuity of adjacent untouched printed elements (borders, logo, or lower label copy).
4. **Lens fringing & noise match:**
   - If 200–400% inspection shows faint chromatic aberration on untouched label text toward the bottle edge, replicate that subtle lateral color fringe inside the same directional mask.
   - Clip a **monochrome + faint chroma noise** layer over the text Smart Object matching the exact variance and size of the camera's sensor noise on neighboring cream paper.

### 6. Restore the Crisp Vertical Window Reflection Over the New Ink
1. Build a **Highlight Pass** isolated strictly from the clean reconstructed cream label plate (use a **Luminosity / Blend-If** extraction or a clipped Curve/High-Range `Screen`/`Lighten`/`Color Dodge` difference plate isolating *only* the crisp vertical reflection band above the ambient cream tone).
2. Stack this Highlight Pass **above** the warped text Smart Object (masked tightly to the label interior and active only where new glyphs overlap the reflection band).
3. Dial **opacity, tint, and Blend-If** so the overlapping charcoal strokes match the **exact pre-edit RGB readings** recorded from the original `'BERGAMOT'` letters inside the reflection:
   - Keep the vertical reflection **edge crisp** where it crosses letter strokes—no soft halo or gap.
   - Give the washed-out ink inside the reflection the subtle **cool/neutral sky tint** of the window light (not flat white) while keeping ink clearly darker than the cream paper.
   - Ensure the reflection **continues seamlessly** from untouched glass above → label → new ink → untouched glass below.
   - *(Note: If `'FIG'` now stops cleanly short of the highlight edge because the line is shorter, still keep the highlight extraction cleanly aligned over the blank cream zone—the payoff is a pristine, uninterrupted specular line with zero ghosting from the old `'BERGAMOT'`.)*

### 7. Recommended Non-Destructive Layer Stack (Bottom → Top)

| Layer / Group | Purpose | Blend Mode / Mask |
| :--- | :--- | :--- |
| `01_ORIGINAL_LOCKED` | Untouched 16-bit master | Normal (locked, no edits) |
| `02_CLEAN_LABEL_LOW` | Frequency-separated cylinder tone & gradient | Normal, masked strictly to label interior |
| `03_CLEAN_LABEL_HIGH` | Reconstructed paper tooth & vertical reflection texture | Linear Light (at 50% gray), masked to text-removal zone |
| `04_TEXT_BATCH09_SO` | Smart Object (vector typography + Cylinder Warp + Displace + variable DoF blur) | Normal or Multiply, clipped/masked to label |
| `05_INK_LIGHTING_MATCH` | Clipped Curves/Hue-Sat matching ambient cylinder light & charcoal black-point lift | Normal (clipped to `04`) |
| `06_GRAIN_MATCH` | Sensor noise matching camera ISO floor | Overlay/Soft Light (clipped to `04`, low opacity) |
| `07_SPECULAR_REFLECTION` | Isolated crisp window highlight passing over paper & overlapping ink | Screen / Lighten / Blend-If, masked to reflection band |
| `08_QC_GROUP` (hidden on export) | Reference ellipses, high-contrast Curves "slam", Difference check | Hidden before export |

### 8. Versioning, Color Management & Export
- Save the editable **16-bit layered master** (`..._BATCH09_MASTER.psd` / `.psb`) alongside—never overwriting—the original Batch 04 file.
- Export catalog deliverables with **embedded ICC profiles**: sRGB 8-bit PNG/JPEG/WebP for web (applying output sharpening *only* at final output pixel dimensions), and target CMYK profile TIFF/PDF if printing.
- Update linked **catalog metadata** (filename, SKU, caption, alt text, product copy) in sync so Batch 09 photography never ships under Batch 04 text.

---

## Concrete Verification Plan (Pass/Fail Gates)

Run all six checks before approving final export; toggle `08_QC_GROUP` overlays off before saving deliverables.

| Check | How to Run It | Pass Criterion |
| :--- | :--- | :--- |
| **1. Copy & Typographic Proof** | Read character-by-character against the brief at 100% zoom and overlay against untouched glyphs (`BATCH 0`, `E`, `R`, `&`, `G`, `T`). | Exact string **`BATCH 09 — VETIVER & FIG`**; true em-dash `—` with matching spacing, leading `0`, matching cap height, serif stroke contrast, and baseline rhythm. |
| **2. Geometry & Cylindrical Wrap** | Show guide ellipses (top/bottom label borders) and bottle centerline; toggle before/after at 50% opacity. Flip canvas **horizontally** to defeat familiarity bias. | Baseline and cap-height track border curvature smoothly; horizontal glyph widths compress plausibly along the 3/4 curve; vertical stems match bottle axis; optical center looks balanced. |
| **3. Reflection & Telemetry** | Place a horizontal Color Sampler line across the reflection band on (a) blank upper cream paper, (b) text zone, and (c) blank lower cream paper. Compare R/G/B and contrast ratios against pre-edit values. | Reflection edge x-position and crispness are unbroken glass → label → glass; any overlapping glyph shows the same black-point lift, cool highlight shift, and contrast drop measured in original `'BERGAMOT'`. |
| **4. Technical QC Stress-Tests** | (a) Put an untouched copy on top set to **`Difference`** blend mode. (b) Add a temporary **extreme Curves "gamma slam"** (crushing/boosting midtones & highlights). (c) Inspect **R, G, B channels individually** and **Grayscale luminosity**. | (a) **Pure black (`0,0,0`)** everywhere outside the label mask. (b) Zero ghost halos of `04` or `CEDAR & BERGAMOT`, zero repeating clone stamps or vertical streaks. (c) Noise grain, fringing, and luminance match adjacent untouched print in every channel. |
| **5. Multi-Scale & Device Viewing** | Inspect at **catalog thumbnail size** (e.g., ~300–500 px), **fit-to-screen**, **100%**, **200%**, and **400%**, plus **squint/blur check**, on both a calibrated desktop monitor and a mobile OLED screen. | Text neither pops out as crisp digital black at thumbnail size nor reveals smooth vector stair-stepping, floating drop edges, or flat patches at 200–400%. |
| **6. Blind Fresh-Eye Sign-Off** | Show the finished image (without pointing out the edit region) alongside another untouched Solstice Apothecary bottle to a reviewer who did not edit it, then show the side-by-side before/after. | Reviewer sees no mismatch in sharpness, ink darkness, curve, or reflection; written sign-off on copy, color proof (sRGB/CMYK), and synced SKU/alt text. |

### Escalation Triggers (When to Reshoot Instead)
Stop and request the **vector print file or a quick reshoot** if:
- The serif typeface cannot be matched convincingly against the live glyphs at 200–400% zoom and Solstice Apothecary lacks the source font/PDF.
- The original file is a low-resolution compressed web asset where 16-bit highlight recovery and paper tooth reconstruction break down under inspection.
- Severe localized embossing, foil glare, or lens distortion on the bottle cannot be reproduced cleanly without visible warping.
