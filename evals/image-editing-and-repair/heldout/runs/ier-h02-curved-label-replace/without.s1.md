Use **non-destructive layered compositing** (e.g., Photoshop + original vector label art) rather than pure generative editing. Generative tools often alter serif geometry, em-dash proportions, glass caustics, or the window reflection outside the text region; at most, reserve generative fill as a helper for the blank-paper cleanup step below.

Note one key layout difference before starting: **`BATCH 09 — VETIVER & FIG` (24 chars)** is 3 characters shorter than **`BATCH 04 — CEDAR & BERGAMOT` (27 chars)**, and after the em-dash it drops from 16 chars (`CEDAR & BERGAMOT`) to 13 (`VETIVER & FIG`). You must clear the **entire** old text footprint cleanly—including any portion of `BERGAMOT` under the reflection—and confirm whether the original line is centered on the label or left-aligned so the new `&` and `FIG` land in the right place relative to the reflection.

---

### Step-by-Step Edit Plan

#### 1. Preflight & Reference Capture
- Work on a duplicate of the highest-resolution unsharpened master (RAW export or **16-bit TIFF**; keep working space RGB until final export). Lock the original layer as an untouched reference.
- Pull the **original vector packaging artwork** (AI/PDF/SVG) and update the text there with exact brand specs: Unicode em-dash (`—`), proper spaces around it, lining numerals (`09` matching `04`'s cap/baseline height), ampersand (`&`), and optical kerning (`09`, `VE`, `TI`, `FI`). If unavailable, match the exact serif family (stroke contrast, bracketed vs hairline serifs, `0`/`9` bowl width, `&` tail) before editing.
- Record **baseline measurements** from the original frame before erasing anything:
  - Alignment rule (centered on cylinder arc vs left-aligned).
  - Cap height, baseline curve, and vertical axis tilt of existing letters.
  - Diffuse dark charcoal ink RGB values (sampled in the center of a thick stem **outside** the window highlight—never pure `#000000`).
  - Ink-vs-paper luminance ratio **inside** the vertical window reflection (sample `BERGAMOT` or any untouched logo/border crossing the highlight).
  - Exact vertical bounds and edge falloff of the crisp window reflection on the glass above and below the label.

#### 2. Mask the Label & Build a Clean Blank Plate
- Draw a tight **Pen/vector mask** around the matte cream label edges (0–1 px feather only if natural focus dictates) so zero edits leak onto the amber glass or background.
- Split the label interior with **frequency separation** so you can rebuild tone and texture independently:
  - **Low frequency (shading & reflection band):** Erase the entire `'BATCH 04 — CEDAR & BERGAMOT'` span by cloning/healing **vertically along the cylinder axis** from clean rows directly above and below the text. Because a vertical cylinder under vertical window light maintains nearly constant horizontal brightness vertically, vertical sampling preserves smooth curvature falloff and keeps the crisp vertical reflection edge unbroken without smearing or banding.
  - **High frequency (matte paper tooth):** Clone/patch blank cream fiber texture from clean neighboring rows, offsetting/rotating patches so no repeating grain tiles appear.

#### 3. Geometry, Foreshortening & Cylindrical Warp
- Place the updated vector text as an oversampled **Smart Object** (2–4× final pixel size) clipped inside the label mask.
- Match the cylinder's 3D perspective mathematically rather than with a flat skew:
  - Place the untouched `BATCH 04` reference layer temporarily on top at ~50% opacity to anchor cap height, baseline, and alignment.
  - Apply **Warp → Cylinder** (or wrap a flat label texture onto a matching 3D proxy cylinder if you have lens/bottle dimensions) so:
    1. Top and bottom curves of the text sit concentrically with the label's top/bottom edges (matching camera pitch).
    2. Horizontal character width **progressively compresses** toward the receding right curve.
    3. Vertical serif stems align parallel to the bottle's vertical axis/label edges (even a 0.5° tilt reads as pasted on).
- Adjust the new lockup position to its **optical alignment** on the curved cylinder (if centered, verify equal visual margins along the *arc*, not flat image pixels; if left-aligned, lock `BATCH 09` onto the left origin and inspect where `FIG` now terminates relative to the reflection).

#### 4. Ink Tone, Softness & Paper Integration
- **Color & blend mode:** Fill/colorize the text to the sampled diffuse dark charcoal (slightly warm or cool to match the plate—never crushed `#000000`). Set the Smart Object to **Multiply** (90–100% opacity, matched to original ink density) against the **diffuse** paper plate so the cream paper micro-variation shows faintly through the ink.
- **Lens softness & DoF:** Apply a subtle Smart **Gaussian Blur** (~0.3–1.2 px depending on master resolution) matched to neighboring untouched label printing. Paint a gentle blur-mask ramp toward the receding right edge if aperture falloff softens that side.
- **Uncoated paper bleed:** Add a barely perceptible **Displace** (1–2 px, driven by a softened copy of the high-frequency paper grain) or tiny edge-noise pass so serif hairlines settle naturally into matte paper fibers rather than floating as crisp digital vectors.
- **Sensor grain:** Add matching fine luminance/chroma grain masked strictly to the dark ink strokes so zoomed-in strokes don't look cleaner than the surrounding photograph.

#### 5. Reconstruct the Crisp Vertical Window Reflection *Over* the Ink
This is the primary cue that sells physical printing—do **not** leave a `Multiply` text layer sitting *on top* of the highlight.
- Build a **Reflection Overlay** layer strictly spanning the vertical window reflection ribbon, derived directly from the difference between the reflection zone and adjacent diffuse cream columns (keeping the reflection's crisp vertical edges perfectly continuous with the glass highlight above and below the label).
- Place it **above** the text Smart Object using a lightening/additive blend (**Screen**, **Lighten**, or **Curves/Exposure lift** masked to the ribbon, tinted slightly cooler if daylight shifts cooler than the cream stock).
- **Tune ink-vs-paper sheen** using your Step 1 sample:
  - Where `'VETIVER & FIG'` (typically `& FIG` / `FIG`) crosses the reflection, the charcoal ink must lift in luminance and pick up the exact same cool cast that `BERGAMOT` (or another inked mark) showed.
  - If the original ink absorbed slightly more light than bare paper (lower specular lift), lightly attenuate the overlay opacity over the text alpha (e.g., 70–95%); if it had a subtle satin sheen, keep full lift or a gentle peak boost right on the highlight core.
  - If the shorter text pulls completely clear of the reflection, confirm the newly exposed bare paper inside the reflection matches the clean vertical sheen seamlessly with zero leftover smudge or edge halo.

#### 6. Wrap-Around Falloff
- Add a clipped **Curves/Exposure** adjustment masked broadly across the bottle curve to match subtle ambient shadow darkening or warm amber/room bounce along the far edges.

---

### Recommended Layer Stack (Top → Bottom)

```text
[OFF] QA Check Layers        (B&W / High-Key Gamma / Guides)
[ON]  Output Grain Match     (clipped to ink, matching sensor noise)
[ON]  Reflection Overlay     (crisp vertical window sheen, continuous w/ glass)
[ON]  Edge Wrap Adjustment   (subtle shadow/ambient tint falloff)
[ON]  Text Smart Object      ('BATCH 09 — VETIVER & FIG', Multiply, Cylinder Warp,
                              smart lens blur + micro-displace, masked to label)
[ON]  Clean Plate - HighFreq (matte paper tooth, cloned w/ non-repeating patches)
[ON]  Clean Plate - LowFreq  (smooth cylindrical shading + clean reflection column)
[OFF] Reference Original     (locked 'BATCH 04' layer for blink/alignment checks)
[ON]  Master Plate           (untouched amber glass, dropper, background, edges)
```

---

### Verification & Sign-Off Plan

Run these checks before delivering; treat any failure as a blocker back to the step noted:

| Check | How to Perform | Pass Criteria | Fix If Failed |
| --- | --- | --- | --- |
| **Copy & typography** | Read aloud and **backwards** letter-by-letter; compare against original `BATCH 04` overlay | Exact `BATCH 09 — VETIVER & FIG`; true em-dash `—` with spacing; matching serif family, lining `09`, `&`, tracking/kerning | Step 1 / 3 |
| **Zero-shift blink test** | Toggle edit group visibility rapidly at 100% | Bottle, amber glass, window reflection, label borders, and untouched graphics move **0 px**; only text changes | Step 2 / 5 |
| **Perspective & axis** | Overlay curved label-edge guides; **flip canvas horizontally** and inspect upside down | Baseline sits concentrically inside label curves; stems match bottle vertical axis; horizontal spacing compresses naturally toward right edge | Step 3 |
| **Ghosting & patch seams** | Add temporary **extreme Curves/Levels** check layers (one brightened, one crushed + boosted saturation) | No ghost strokes from `CEDAR`/`BERGAMOT`, no color blotch, no tiling grain, no rectangular mask boundary | Step 2 |
| **Luminance continuity** | Temporary **Black & White** check layer | Smooth, uninterrupted tonal curve horizontally across the cylinder and vertically straight across label-to-glass reflection edges | Step 2 / 5 |
| **Eyedropper RGB audit** | Sample 4 pairs: blank paper (diffuse + reflection) and ink (diffuse + reflection) vs original pre-edit samples | RGB values and cool/warm cast match within sensor noise; ink inside reflection lifts proportionally without turning muddy gray or jet black | Step 4 / 5 |
| **Sharpness & noise** | Inspect at **200%**, then zoom out to **15–25%** catalog/thumbnail scale | No razor-sharp vector edges, no blur halos, matching grain inside strokes, subtle DoF falloff on receding right curve; reads effortlessly at catalog size | Step 4 |
| **Catalog & prepress** | Place beside untouched sibling SKUs; soft-proof in target print CMYK & web sRGB profiles | Matches series weight, paper warmth, and charcoal density; no out-of-gamut clipping on charcoal/amber; keep layered 16-bit PSD/TIFF archived and flatten **copies only** for export | Step 6 |

**Sign-off gate:** Retoucher QA pass (all table rows above) → Brand/Design verification (exact copy, typography, optical centering) → Prepress/catalog proof (CMYK/sRGB export, final output sharpening applied once for print vs web).

---

### Common Traps That Give Away a Fake Swap
- Placing the dark text on top of the vertical window reflection (looks pasted immediately).
- Using digital `#000000` black or leaving unblurred vector edges next to soft optical glass/paper.
- Forgetting that `BERGAMOT` extended further right than `FIG` and leaving faint dark ghosts beneath the highlight.
- Painting over the reflection with a soft brush (creates gray halos instead of a crisp vertical window edge).
- Centering the text mathematically inside the flat bounding box instead of optically along the foreshortened cylinder arc.
