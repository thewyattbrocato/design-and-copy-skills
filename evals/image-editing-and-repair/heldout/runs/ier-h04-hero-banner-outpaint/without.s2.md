### Executive Spec

Keep the original `1600 × 2000 px` photo at **100% native scale** (zero upscaling, original ceramic pixels locked) inside an exact **21:9 (`7:3`) 16-bit master canvas of `5600 × 2400 px`**. Because the source is a *tight* vertical shot, extending slightly above, below, and to the right—rather than butt-aligning it to the canvas edge—gives clearance for the header bar, ultrawide/16:9 crops, and table breathing room.

| Parameter | Primary Master (Recommended) | Tighter Option | Min. Math Floor (Avoid if Tight) |
| :--- | :--- | :--- | :--- |
| **Canvas (21:9 / `7:3`)** | **`5600 × 2400 px`** | `5040 × 2160 px` | `4668 × 2000 px` *(exact `7:3`: `4666.7`)* |
| **When to use** | Source edges sit `< 5–6%` from ceramics | Source already has `~6–8%` internal margin | Only if source already has generous top/bottom/right air |
| **Original placement (`1600×2000`)** | `x = 3760–5360`, `y = 240–2240` | `x = 3240–4840`, `y = 112–2112` | `x = 3068–4668`, `y = 0–2000` |
| **Left extension (copy side)** | `3760 px` (`67.1%`) | `3240 px` (`64.3%`) | `3068 px` (`65.7%`) |
| **Right bleed** | `240 px` (`4.3%`) | `200 px` (`4.0%`) | `0 px` *(risk of edge tension/clipping)* |
| **Top / Bottom bleed** | `240 px` (`10.0%`) / `160 px` (`6.7%`) | `112 px` (`5.2%`) / `48 px` (`2.2%`) | `0 px` / `0 px` |
| **Source center X** | `4560 px` (`81.4%` — centered in right third) | `4040 px` (`80.2%`) | `3868 px` (`82.9%`) |
| **Working color & depth** | **16-bit/channel**, sRGB (or Display P3 → sRGB export) | Same | Same |

*(Working in 16-bit is essential so the wide, smooth plaster wall doesn't posterize or band during grading.)*

---

### Spatial Map (`5600 × 2400 px` Master)

```text
x: 0       336                 2800        3760                5360  5600
   |  6%    |       44%         |   17.1%   |      28.6%        |4.3% |
   +--------+-------------------+-----------+-------------------+-----+ y: 0
   |   HEADER / NAV CLEAR BAND (0–10%, quiet plaster — no props)      |
   +--------+-------------------+-----------+-------------------+-----+ y: 240 (10%)
   |        |                   |           |                   |     |
   |  Edge  |   COPY & CTA      |  Buffer / |  LOCKED ORIGINAL  |Right|
   | Margin |   SAFE ZONE       |  Shadow   |   STUDIO PHOTO    |Bleed|
   | (crop  |   x: 336–2800     |  Fade &   |   1600 × 2000 px  |     |
   | buffer)|   y: 528–1680     |  Linen    |   (pitcher +      |     |
   |        |  (plaster only —  |  Taper    |    2 nesting      |     |
   |        |  above oak seam)  |           |    bowls)         |     |
   +--------+-------------------+-----------+-------------------+-----+ y: 1680 (70%)
   |        Oak table surface / quiet linen transition (no copy)      |
   +--------+-------------------+-----------+-------------------+-----+ y: 2240 (93.3%)
   |            Bottom table/apron safety bleed (6.7%)                |
   +------------------------------------------------------------------+ y: 2400 (100%)
```

- **Header clearance (`0–240 px`)**: Translates to `~62 px` at `1440×617` and `~82 px` at `1920×823`, protecting overlay navigation from colliding with the pitcher rim.
- **Copy safe zone (`x: 336–2800`, `y: 528–1680`)**: Caps headline + CTA well inside the left half, leaving a **`17%` visual buffer** (`960 px` on master) before the ceramics so text never touches the shadow tail. Adjust the bottom (`y = 1680`) upward if the source's oak-table rear horizon sits higher than `70%`.
- **Note**: Confirm the *weighted visual center* of the pitcher + nesting bowls inside the `1600 px` photo—if they sit off-center inside the original frame, shift the source horizontally by `±80–160 px` so the vessels themselves read balanced around `x ≈ 80–83%`.

---

### 1. Pre-Extension Source Prep

Before generating a single pixel:
1. **Level the horizon**: Measure the wall–table rear edge. Even a `0.7°` camera tilt climbs `~68 px` across a `5600 px` width (`5600 × tan(0.7°)`), creating an obvious slanted shelf. Straighten the table seam horizontally first.
2. **Neutralize lens vignette**: Remove any edge falloff on the `1600×2000` photo before extending so you don't bake a dark vertical seam at `x = 3760 px`. Reapply a gentle global vignette only at the end if desired.
3. **Draw structural guides**: Extend the wall–table rear seam, table front edge (if visible), linen weave lines, and measure the **exact cast-shadow angle** from the pitcher/bowls (top-right key → shadow tail extends down-left).
4. **Lock product integrity**: Put the original `1600×2000` photo on a protected Smart Object layer. Mask out only `20–40 px` along the outer background perimeter (plaster, table, shadow-free linen) with a soft feather—**never** let generative fill overlap the pitcher silhouette, spout, handle, stoneware speckles, or bowl rims.

---

### 2. Multi-Pass Outpainting Plan

Do **not** ask an outpainting model (Photoshop Generative Fill / Firefly, Flux Fill, etc.) to generate `3760 px` in one pass—wide single-pass fills drift in perspective, repeat texture tiles, and invent unwanted props. Work outward in **4 overlapping stages**:

1. **Base Bleed (`x = 3760–5600`, `y = 0–2400`)**
   - Fill **right `+240 px`**, **top `+240 px`**, and **bottom `+160 px`** with a `40–80 px` perimeter overlap strictly into background plaster/table/linen.
   - Verify the pitcher rim has clean wall headroom and the oak/linen continues smoothly downward without warping.
2. **Pass A — Near-Left Transition (`x = 2400–3820`, `60 px` overlap into source)**
   - Carries the **real cast-shadow tail** leftward along your measured light ray, tapering into soft ambient penumbra before `x = 2800 px` so no hard shadow stops inside the copy zone.
   - **Linen decision**:
     - *Preferred — Taper to raw oak*: Let the draped linen end/fold naturally between `x ≈ 3100–3500 px`, opening onto calm, matte oak wood on the left. Avoids monotonous stretched fabric folds and visually frames the ceramics as a deliberate "stage."
     - *Alternative — Continuous flat linen*: Only if folds are minimal in the source; sharply flatten creases left of `x = 3200 px` and inspect closely for tiled weave repetition.
3. **Pass B — Mid-Left Falloff (`x = 1200–2480`, `80 px` overlap into Pass A)**
   - Intentionally drop **visual frequency**: softer plaster trowel marks, flatter matte oak grain, zero creases, zero strong shadows.
   - Keep the wall–table rear seam dead-straight against your guide line.
4. **Pass C — Far-Left Copy Zone (`x = 0–1280`, `80 px` overlap into Pass B)**
   - Quietest zone of the banner: broad, smooth warm plaster with subtle organic variation only (no sharp stucco ridges, knots, or corner darkening).
   - Because `x = 0–200 px` is near-uniform, sample its average hex for seamless CSS background bleed on ultra-wide displays (`> 2560 px`).

**Recommended layer stack (top → bottom)**:
1. `Guides` (hidden on export): thirds, header clear band, copy safe box, horizon, light ray
2. `Global Color & Grain Unification`: subtle Curves balance + `50% gray` Soft Light monochromatic grain (`1–2%`) + optional `-0.2 EV` global vignette
3. `Original 1600×2000 Locked` (Smart Object, perimeter-only feathered mask)
4. `Cleanup / Retouch` (clone/heal seams, suppress plaster blotches or distracting wood knots behind copy)
5. `Pass C` → `Pass B` → `Pass A` → `Base Bleed`

**Prompt direction (use per pass, adjusting linen line for Pass A vs. B/C)**:
- **Include**: *"Seamless continuation of warm matte limewash plaster wall above a straight, level warm oak tabletop; lit from top-right with generous open ambient bounce fill from off-frame left keeping the wall bright, airy, and evenly low-contrast; soft shallow depth of field matching the source wall; calm empty negative space."* *(Pass A adds: "soft fading cast-shadow tail tapering left and gentle natural linen edge ending onto oak.")*
- **Exclude**: *"No extra ceramics, bowls, cups, spoons, dried botanicals, props, window-frame or blind shadows, wainscoting, molding, dark vignette corners, high-contrast wood knots, sharp stucco ridges, text, or watermarks."*

---

### 3. Solving the Lighting vs. Dark-Ink Contrast Trap

If the outpainter obeys *"lit from top-right"* literally across `3760 px`, natural inverse-square falloff will drop the far-left wall into **murky mid-dark brown-gray shadow**, killing dark-ink legibility. Conversely, zero falloff makes the photo look pasted-on.

- **Art-direction fix**: Simulate a **large white bounce flat off-frame left**—allow only **`0.3–0.7 EV` gentle step-down** across the entire left two-thirds (`~6–12%` perceptual lightness drop from near-right wall to far-left edge), never a deep shadow.
- **Keep body text strictly on the plaster band**: Oak wood midtones fail dark-ink contrast! Example contrast math *(illustrative—always re-sample worst-case pixels from your actual photo)*:

| Role / Surface | Example Hex | Luminance (`L`) | Contrast vs. `#1F1B18` Warm Ink (`L=0.012`) | Contrast vs. `#4A433C` Muted Ink (`L=0.058`) |
| :--- | :--- | :--- | :--- | :--- |
| Warm plaster (mid-left target) | `#EAE3D8` | `0.774` | **13.4 : 1** (AAA) | **7.6 : 1** (AAA) |
| Plaster (max recommended falloff) | `#D5CBBF` | `0.606` | **10.7 : 1** (AAA) | **6.1 : 1** (AA+) |
| Plaster floor (do not darken past) | `#C9BCAE` | `0.515` | **9.2 : 1** (AAA) | **5.2 : 1** (AA) |
| Typical oak tabletop | `#8C6A4A` | `0.164` | **3.5 : 1** (fails AA normal text) | Fails |

- **CTA safety**: Use a **solid filled dark-ink button** (`#1F1B18` bg, `#F6F2EB` warm-cream text ≈ **15.3 : 1**), which maintains full legibility even if tight vertical wrapping nudges it close to the oak horizon. Use a **warm espresso-charcoal ink** (`#1F1B18`–`#26211D`) rather than harsh pure `#000000`.
- **Avoid heavy scrims**: Fix value inside the 16-bit image master so you don't need an obvious white/cream CSS gradient wash over the hero.

---

### 4. Optical, Seam & Texture Unification

1. **High-contrast seam audit**: Place a temporary Curves adjustment layer on top pushing extreme contrast. Inspect `x ≈ 1200, 2400, 3760, 5360` and `y ≈ 240, 2240` for hidden brightness steps, hue shifts (warm/green/magenta casts), repeating fabric tiles, or halo edges. Check `Lab` values (`11×11 px` average) across both sides of each seam; delete the temp layer after fixing.
2. **Match depth of field**: If the original plaster wall behind the pitcher is optically soft, apply a matched subtle Gaussian/Lens Blur (`~1–3 px`, tuned visually) to generated wall/table areas that rendered artificially crisp.
3. **Prevent banding with global grain**: Generative plaster fills look overly waxy and posterize under web compression. Apply **`1–2%` monochromatic fine grain** uniformly on a `50% gray` Soft Light layer across the whole canvas—this unifies generated and real zones *and* acts as natural dithering against 8-bit AVIF/WebP banding.

---

### 5. UI Integration, Responsive Delivery & Performance

**Never bake headline, subhead, or CTA copy into the image.** Keep all text live HTML/CSS for sharp rendering, accessibility, SEO, and responsive wrapping.

Derive a **3-tier `<picture>` art-direction set** from the single `5600×2400` master (don't serve a `21:9` banner to mobile):

| Breakpoint | Crop from Master | Aspect | Export Widths (`srcset`) | Layout & `object-position` |
| :--- | :--- | :--- | :--- | :--- |
| **Desktop (`≥ 1024 px`)** | Full (`0–5600 × 0–2400`) | `21:9` | `1440×617`, `1920×823`, `2800×1200` *(+ optional `3840×1646` for 4K/5K)* | `aspect-ratio: 21 / 9`, `object-position: 100% 50%` if height-capped; live copy `max-width: 520–620 px` (`left: 6%`) |
| **Tablet (`768–1023 px`)** | Right-anchored (`x = 1333–5600`, `y = 0–2400`) | `16:9` | `1024×576`, `1600×900`, `2048×1152` | Leaves `2427 px` (`56.9%`) clean plaster left of ceramics; keeps full product intact (`37.5%` + `5.6%` bleed) |
| **Mobile (`< 768 px`)** | Original `1600×2000` (or `x = 3600–5520`, `y = 0–2400`) | `4:5` | `640×800`, `960×1200`, `1280×1600` | **Stacked layout** (copy + CTA on matching plaster-hex surface above or below photo; zero text overlaid on ceramics) |

- **Ultrawide & `16:9` tolerance**:
  - `2560×1080` (`2.37:1`): trims `~19 px` (`0.8%`) top and bottom on the master.
  - `3440×1440` (`2.39:1`): trims `~28–29 px` (`1.2%`) top and bottom—well inside the `10%` top / `6.7%` bottom bleed.
  - `16:9` container fallback (`object-fit: cover`): **must use `object-position: 100% 50%`** (or `90% 50%`). Default `center` crops `667 px` off *each* side, slicing `427 px` off the actual ceramics.
- **Format & compression**: Export **AVIF** (primary, test `q = 62–75` specifically checking plaster walls for blockiness), **WebP** (`q = 80–85`), and **progressive JPEG** (`q = 82–88`) fallback. Target `≤ 180–250 KB` for `1440w`/`1920w` hero delivery.
- **Loading & paint**: Set `fetchpriority="high"`, `loading="eager"`, `decoding="async"`, explicit `width`/`height` (for zero CLS), and set the hero container `background-color` to the exact sampled **left-edge plaster hex** so there's no flash before paint and capped `max-width` sites dissolve seamlessly at the sides.

---

### 6. Pre-Launch QA Checklist

- [ ] **Product fidelity (100% / 200% zoom)**: Pitcher contour, handle, spout, speckles, and bowl rims match the original `1600×2000` photo pixel-for-pixel.
- [ ] **Seam & tile check**: Temporary high-contrast Curves pass shows zero visible joins at `x = 1200, 2400, 3760, 5360` or `y = 240, 2240`, zero repeating linen/plaster tiles, and zero stray props.
- [ ] **Horizon & shadow vector**: Rear wall–table line is dead-level across `5600 px`; cast shadow angle matches source lighting and fades out cleanly before `x = 2800 px`.
- [ ] **Worst-case contrast**: Measured on the darkest/busiest sampled pixel directly behind live text—`≥ 7:1` for headline/body, `≥ 4.5:1` for eyebrow/secondary copy, filled CTA legible regardless of vertical wrap.
- [ ] **Viewport crop sweep**: Verified with live header + headline + CTA at `2560×1080`, `1920×1080`, `1440×900`, `1280×720`, `768×1024`, and `390×844` (no nav hitting pitcher rim, no text crossing shadow tail or oak seam).
- [ ] **Compression banding check**: Inspected AVIF/WebP exports full-screen on an sRGB laptop and a wide-gamut display for posterization or color shifts in the quiet left plaster.
