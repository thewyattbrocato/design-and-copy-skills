Here is a deterministic, non-destructive retouching and QA plan (Photoshop terminology, transferable to Affinity Photo or GIMP) built around the physics of matte paper on a curved bottle in window light.

> **Why deterministic instead of blind generative inpainting?** Generative fill routinely distorts serif geometry, shifts cream paper color, introduces wavy baselines, and breaks reflection alignment across the label-to-glass edge. Build the typography, curvature, lighting, and reflection manually so the file stays accurate and reusable for future SKUs (`BATCH 10`, etc.).

---

## 1. Pre-Flight & Asset Audit

1. **Source master:** Open the highest-resolution archival master (RAW export or 16-bit TIFF/PSD) in its original working color space. Lock a duplicate of the untouched image at the bottom of the stack as the QA reference.
2. **Typography & copy lock:**
   - Old: `BATCH 04 — CEDAR & BERGAMOT` (**27 chars total / 22 non-space**; scent name is 16 chars).
   - New: `BATCH 09 — VETIVER & FIG` (**24 chars total / 19 non-space**; scent name is 13 chars).
   - Preserve uppercase, true em dash (`—`, not `-` or `–`), single spaces around the dash, ampersand design, and figure style (lining vs. oldstyle `09`).
   - Request the **exact brand serif font file** (plus weight/optical size/tracking). Four glyphs (`9`, `V`, `I`, `F`) do not appear in the original line, so harvesting pixels alone cannot complete the edit.
   - **Alignment decision:** Because the new string is 3 characters shorter (and loses wide glyphs like `M`, `O`, `D`), keep `BATCH 0` untouched **only if the line is left-aligned**. If it is centered, replace and re-wrap the entire 24-character line so optical balance stays true.
3. **Scene mapping (before editing a single pixel):**
   - Locate the **apparent vertical centerline**, top/bottom curved label edges, and **cylinder pitch** (camera slightly above or below label level determines how strongly the baseline arcs).
   - Map the **focus plane** across the three-quarter curve (near curve sharpest; receding left/right curves progressively softer).
   - Trace the exact path of the **crisp vertical window reflection**—noting where it crosses the matte paper, which new glyphs (`FIG` or trailing chars) intersect it, and where it continues onto the bare amber glass.
   - Identify any unchanged label lines or borders to serve as ground-truth anchors for baseline curvature, ink density, edge softness, and optical centering.

---

## 2. Target Layer Stack (Non-Destructive)

```text
08  Global Matched Grain (monochromatic, Soft Light/Overlay, masked to edited area)
07  Isolated Window Reflection Overlay (locked crisp edge, above ink & clean plate)
06  Ink-in-Reflection Adjustments (clipped Curves/Levels raising black point inside reflection)
05  Directional Lighting Gradient (clipped Curves matching left-to-right cylinder falloff)
04  Replacement Text — Smart Object (flat text → cylinder warp → displace → DOF blur + Blend If)
03  Clean Plate — High Frequency (matte paper fiber/tooth cloned from adjacent rows)
02  Clean Plate — Low Frequency (smooth cream luminance/color gradient along light falloff)
01  Original Reference (locked 16-bit base image)
```

---

## 3. Step-by-Step Edit Plan

### Phase 1: Isolate Boundaries & Protect the Reflection
1. Draw crisp **vector masks** for:
   - The matte cream label perimeter (protecting the paper-to-amber-glass seam so glass speculars and shadows are never touched).
   - The **crisp vertical window reflection corridor** down the right curve (record exact edge sharpness before erasing anything).
2. Duplicate/extract the reflection pass onto **Layer 07** above the future text zone. Keep it temporarily hidden while cleaning, or blend it cleanly once old glyphs are gone so you never smear its crisp vertical edge.
3. Lay down non-printing **cylinder guides**: vertical tangents on the bottle's left/right silhouettes, top and bottom elliptical arcs of the label, and a vertical guide marking the cylinder's optical midline (note: on a 3/4 view, foreshortening compresses the far side, shifting the true printed midpoint relative to the 2D screen-space midpoint).

### Phase 2: Clean Removal of `'BATCH 04 — CEDAR & BERGAMOT'`
1. Apply **Frequency Separation** restricted strictly to a copy of the text band (exclude the reflection border edge so the blur pass does not create a soft halo along the crisp vertical highlight):
   - Choose a Gaussian blur radius just large enough to erase paper tooth/grain into a smooth cream gradient while keeping broad tonal transitions intact.
2. **Low-Frequency layer (`02`):** Sample and softly bridge the cream paper luminance vertically from clean strips directly *above* and *below* the old text—staying within the same vertical lighting column so you do not smear shadow tone into lit cream or vice versa.
3. **High-Frequency layer (`03`):** Clone/patch clean matte paper fibers from untouched areas immediately above and below using `Linear Light`, varying source offsets so no repeating fiber motifs or tiling appear. Avoid using a standard soft Clone Stamp over the whole strip—it wipes out paper tooth and reads instantly as retouched plastic.
4. Reveal the vertical reflection path across the cleaned band and inspect closely to remove any ghosted serif shadows or dark halos trapped inside the highlight edge.

### Phase 3: Typeset, Center & Cylindrically Warp `'BATCH 09 — VETIVER & FIG'`
1. Build `'BATCH 09 — VETIVER & FIG'` inside a **Smart Object (`04`)** at **2×–4× native canvas pixel density** so warp, blur, and future batch edits remain crisp and editable.
2. **Match type metrics before warping:** Set cap height, stroke weight, tracking, and em-dash vertical placement against the original line. Temporarily overlay a flat/unwarped reference copy at 50% opacity (or `Difference`) to verify serif bracketing, terminal cuts, and figure proportions.
3. **Center on unwrapped label coordinates first:** Position the 24-character string centered on the *flat* label canvas matching the original print width/margins.
4. **Apply cylindrical projection + 3D perspective:**
   - Use a true cylindrical mapping (e.g., *Warp → Cylinder* or a quick matched cylinder UV mesh matching the bottle diameter, 3/4 yaw, camera pitch, and focal length) rather than freehand puppet-warping—freehand pulls create wavy baselines and leaning stems.
   - Verify that horizontal letter spacing **progressively compresses** toward the curving edges and that every vertical glyph stem tracks parallel to the bottle's vertical edges and reflection line.
5. **Inherit paper-tooth micro-irregularity:** Apply a subtle **Displace** smart filter (roughly `0.5–1.5 px`, calibrated to resolution) driven by a desaturated, slightly softened copy of the matte paper texture layer. This breaks razor-clean digital vector curves so strokes follow subtle paper unevenness.

### Phase 4: Physical Integration (Ink, Lighting, Reflection & Optics)
1. **Base charcoal ink (never `#000000`):** Sample the neutral-warm or neutral-cool dark charcoal ink from clean midtone glyphs on the label. Set the Smart Object blend mode to **Multiply** (or Normal with luminance control) so underlying paper tone modulates the ink naturally.
2. **Matte ink-into-paper seating:** Open **Blending Options → Blend If (Underlying Layer)** on Layer `04` and split the white slider (`Alt/Option` drag) subtly so the brightest microscopic paper fibers poke slightly through the dark charcoal strokes. Keep it restrained—too aggressive looks faded or distressed instead of cleanly printed.
3. **Focus falloff & optical match:**
   - Measure the edge-transition softness of neighboring original text at 400%.
   - Apply a tiny lens/Gaussian blur as a smart filter on Layer `04`, then paint a **depth-of-field gradient** on the filter mask (sharpest on the closest curved zone, slightly softer along the receding left and right edges).
   - If the original bottle shows measurable lens **chromatic aberration** (tiny red/blue edge fringing at the curved perimeter), replicate a matching sub-pixel shift on the far edges only.
4. **Directional window lighting (`05`):** Clip a Curves adjustment to Layer `04` with a soft horizontal gradient mask matching the ambient light falloff across the bottle (slightly denser charcoal toward the shadow side, gently lifted on the window-facing side).
5. **Crisp vertical window reflection interaction (`06` & `07`) — critical step:**
   - Remember matte paper physics: the bare amber **glass** holds a sharp, high-contrast specular highlight; the **matte cream paper** catches a softer-contrast, diffuse-plus-grazing band along the same vertical axis. Preserve that exact material transition at the paper-to-glass border.
   - Inside the exact vector mask of the crisp vertical reflection where letters pass through it: clip a **Curves/Levels layer (`06`)** to raise the **output black level** and gently lower local ink contrast. Do *not* simply drop text opacity globally, and do *not* paint opaque white over the letters—the charcoal glyph silhouettes must stay legible underneath while reading as light bouncing off the printed ink surface.
   - Feather the **reflection mask** only enough to match the original reflection's measured edge crispness (often `0.5–2 px` at print resolution) so the vertical cutoff runs cleanly across paper and ink with zero blur halo or misalignment against the glass reflection below/above the label.
6. **Sensor grain match (`08`):** Add a subtle monochromatic (or per-channel amplitude-matched) noise/grain layer masked to the cleaned paper strip and replacement text so shadows and highlights match the camera sensor texture rather than reading sterile and smooth.

---

## 4. Verification Plan (Pass / Fail QA)

Run every check before signing off or exporting:

| # | Check | Method | Pass Criteria |
|---|---|---|---|
| **1** | **Copy & Typography Proof** | Character-by-character check at 100% and 200% zoom | Exact string `BATCH 09 — VETIVER & FIG`, true em dash (`—`), matching figure style (`09`), identical spaces and ampersand weight, zero stray `04` / `CEDAR & BERGAMOT` pixels. |
| **2** | **Unintended-Pixel Isolation** | Set edited composite to **Difference** blend mode over locked original (`01`) | Entire amber glass bottle, dropper, background, label perimeter, and untouched reflection outside the text corridor are **pure black (`0,0,0`)**. |
| **3** | **Geometry & Optical Balance** | Blink A/B toggle; view **horizontally flipped** and **upside down** (breaks familiarity bias) | Baseline forms a smooth, continuous elliptical arc with zero kinks; vertical stems stay parallel to bottle edges; 24-char line sits optically centered relative to the cylinder midline and other label lines. |
| **4** | **Retoucher's "X-Ray" Tone Check** | Add temporary **Desaturate + extreme Curves/Gamma** layer, and inspect **R / G / B channels** individually | No green/magenta tint shift in charcoal ink or cleaned cream strip; no rectangular patch borders; Blue-channel noise amplitude matches surrounding untouched paper. |
| **5** | **Reflection Continuity** | Inspect right-curve intersection at **200%–400%** zoom | Crisp vertical window reflection flows seamlessly over the ink with the **same raised black point and edge sharpness** as adjacent unprinted paper, and lines up cleanly across the paper-to-glass seam. |
| **6** | **Real-World Viewing Scales & Proofing** | Check at **15–25%** (catalog grid/mobile thumbnail), **100%** (web hero), and **300%** (print), plus soft-proof in target delivery space (sRGB / catalog CMYK) | Legible at thumbnail scale with no haloing or moiré; natural matte print appearance at 100–300%; neutral charcoal survives CMYK conversion without muddy color cast or out-of-gamut clipping. |
| **7** | **Cold-Eye Peer Review** | Show the final frame alongside 2–3 unedited bottles from the same shoot to someone who did not witness the edit | Reviewer cannot spot which bottle was altered without being told. |

---

## 5. Common Failure Modes & Quick Fixes

| Symptom | Root Cause | Fix |
|---|---|---|
| Right-hand letters look floating/pasted | Text sits *on top of* the window reflection or uses pure `#000000` | Sample true charcoal ink (`Multiply`), clip Curves inside the crisp reflection mask to lift output black point, restore reflection layer above text. |
| Soft blotchy smear behind `VETIVER & FIG` | Cloned without Frequency Separation or dragged horizontally across light falloff | Split Low/High frequency; bridge tone vertically from above/below and clone grain separately. |
| Halo or stepped line at the reflection edge | Gaussian blur from Frequency Separation bled across the crisp vertical highlight | Mask the reflection edge *out* of the blur step and composite the saved crisp edge cleanly on top. |
| Line feels shifted left or awkwardly cramped | Anchored to original `BATCH 0` or centered in 2D pixel box | Re-typeset the full 24-char string flat, center on unwrapped label width, *then* apply cylindrical warp. |
| Razor-sharp digital font inside a soft photo | Missing DOF falloff, displacement, ink-tooth breakup, or grain | Add paper-driven `0.5–1.5 px` Displace, subtle `Blend If` fiber breakup, near-to-far blur mask, and matched sensor grain. |

---

## 6. Deliverables & Sign-Off

- **Archival master:** 16-bit layered PSD/TIFF with intact Smart Object (`04`) and named masks so future seasonal updates only require swapping the text string inside Layer `04` and re-checking the reflection mask.
- **Catalog exports:** Flattened files in required web (`sRGB`) and print (`CMYK`/TIFF/PDF-X) specs with embedded profiles.
- **Sign-off gate:** Copy/brand check (`BATCH 09 — VETIVER & FIG`), art director visual approval (with cold-eye check), and prepress neutral-charcoal/soft-proof pass.
